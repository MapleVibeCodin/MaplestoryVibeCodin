"""Read native-size ETC crops using separate sprite and count masks."""

import base64
import json
from collections import Counter
from pathlib import Path

import cv2
import numpy as np


ITEMS = {
    "04000020": "Charm of the Undead",
    "04000029": "Jr. Boogie Horn",
    "04000037": "Tortie Shell",
    "04000040": "Clang Claw",
    "04000054": "Aqumander Tail",
    "04000055": "Echopus Leg",
    "04000056": "Rafflesia Petal",
    "04000057": "Duskmander Tail",
    "04000154": "Skeledog's Bone",
    "04000155": "Dirty Bandage",
    "04010001": "Iron Ore",
    "04010006": "Gold Ore",
    "04020003": "Emerald Ore",
    "04031147": "Pumpkin Piece",
    "04031148": "Pie Flour",
    "04031149": "Milk Jug",
}
STACK_COLORS = np.array([(255, 255, 255)] * 4 + [
    (255, 255, 238), (255, 238, 221), (255, 221, 187),
    (255, 204, 170), (255, 204, 153)
], dtype=np.uint8)[:, None, :]
SLOTS = [(11 + 36 * x, 53 + 34 * y) for y in range(6) for x in range(5)]


class EtcInventory:
    def __init__(self):
        raw = json.loads(Path(__file__).with_name("etc_visual_signatures.json").read_text(encoding="utf-8"))
        if raw["schema"] != 1:
            raise ValueError("unsupported ETC signatures")
        self.digits = {digit: np.unpackbits(np.array(rows, dtype=np.uint8)[:, None], axis=1)
                       for digit, rows in raw["digits"].items()}
        points = np.stack([
            np.frombuffer(base64.b64decode(raw["sprites"][item]), np.uint8).reshape(-1, 5)
            for item in ITEMS
        ]).astype(np.int16)
        self.x, self.y, self.color = points[:, :, 0], points[:, :, 1], points[:, :, 2:]

    def quantity(self, slot):
        digits = []
        mask = np.all(slot[21:30] == STACK_COLORS, axis=2)
        offset = 0
        for i in range(4):
            hits = []
            for digit, glyph in self.digits.items():
                width = 5 if digit == "1" else 8
                if offset + width > mask.shape[1]:
                    continue
                cell = mask[:, offset:offset+width]
                stroke = glyph[:, :width].astype(bool)
                # All stroke pixels must be present. Off-stroke sprite details
                # can share a palette color but must not hide a competing digit.
                if cell[stroke].all():
                    extras = np.count_nonzero(cell & ~stroke)
                    if extras <= 4:
                        hits.append((extras, digit, width))
            hits.sort()
            if not hits:
                # Reject a damaged digit after a valid prefix. Sprite highlights by
                # themselves rarely have pixels in several gradient rows.
                if i == 0 or np.count_nonzero(mask[4:, offset:offset+8].any(axis=1)) >= 2:
                    return None
                break
            if len(hits) > 1 and hits[0][0] + 1 >= hits[1][0]:
                return None
            _, digit, width = hits[0]
            digits.append(digit)
            offset += width
        if not digits or digits[0] == "0":
            return None
        return int("".join(digits))

    def read(self, data):
        if len(data) < 16:
            return None
        image = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR)
        if image is None or image.shape != (298, 213, 3):
            return None
        tab = image[26:45, 109:137].astype(np.int16)
        if ((tab[:, :, 2] - tab[:, :, 1]) > 45).mean() < .28:
            return None
        # Require native slot geometry. A clipped panel or another DPI is unknown.
        rail = image[53:253, 9]
        if (rail == (247, 246, 245)).all(axis=1).mean() < .65:
            return None
        thumb = image[65:242, 198].astype(np.int16)
        moving = np.flatnonzero(thumb[:, 0] - thumb[:, 2] > 35)
        if not len(moving) or moving[-1] - moving[0] > 26:
            return None
        scroll = int(np.median(moving))
        slots = [image[y:y+32, x:x+32] for x, y in SLOTS]
        blank = [np.all(slot[2:19, 2:31] == (213, 223, 225)) for slot in slots]
        selected = []
        names = list(ITEMS)
        for i, slot in enumerate(slots):
            if blank[i]:
                continue
            error = np.abs(slot[self.y, self.x].astype(np.int16) - self.color).max(axis=2)
            hits = np.flatnonzero((error <= 3).mean(axis=1) >= .92)
            if len(hits) == 1:
                selected.append((i, names[hits[0]], self.quantity(slot)))
        seen = Counter(item for _, item, _ in selected)
        out = {}
        for i, item, count in selected:
            if seen[item] != 1 or count is None:
                continue
            # Same scroll plus neighboring icon pixels protects against reordering.
            # The trailing-row identity survives scrolling at the bottom of the list.
            first_empty = next((j for j in range(i+1, len(slots)) if blank[j]), len(slots))
            neighbors = tuple((j-i, slots[j][6:17:4, 8:26:4].tobytes())
                              for j in (i-1, i+1) if 0 <= j < len(slots))
            keys = [("page", scroll, i, neighbors)]
            if first_empty <= len(slots)-5 and all(blank[first_empty:first_empty+5]):
                trailing = tuple(slots[j][6:17:4, 8:26:4].tobytes()
                                 for j in range(i+1, first_empty))
                keys.append(("tail", trailing))
            out[ITEMS[item]] = (count, keys)
        return out
