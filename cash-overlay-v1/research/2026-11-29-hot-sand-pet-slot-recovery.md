# Hot Sand pet slot recovery

User verbatim: it should logged pet inv usage right?

Correction: original automated potion count fields are empty and journal has zero potion_read and potion_counts records, but archive contains five inventory_pet crops from Equipment Inventory Deco (four at 64.73–68.78s and one at 1472.75s), plus 30 inventory_use crops. Manual visual read of the earliest and final pet crop: upper yellow stack 1251 to 1185, net -66. Lower orange stack 379 to 229, net -150. About 169 and 384 units/hr over 1408.02s, separately from the wallet denominator. Net depletion, no proof of gross use if replenished, item names and prices not verified. Potential cost/hr (66 times upper unit cost plus 150 times lower unit cost) times 3600 / 1408.02. Source cash_overlay.py at v2.5 has _pots and confirms raw reads/deltas are supported if usable slot readings are supplied. Why numeric logging failed in this run is unverified. Raw inventory images private. No runtime changes.
