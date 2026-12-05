---
name: nx
description: NX / Cash Shop economics: crates, Black Friday rewards, frozen forecasts, Pink Angel. Use for any NX, crate or cosmetic price question.
---

- Find prior work: `git grep -n "<item or topic>" checkpoints/ nx-economics/`. Newest checkpoint files first.
- Frozen forecasts: `nx-economics/frozen-forecasts/*.json`. Never edit them.
- Grade: `python tools/grade_frozen_forecasts.py FROZEN.json PRICES.csv` (known limit: hits cover only the priced items).
- Pricing policy: representative price = mean(lowest ask, 24h average sold, quantity-weighted median); coupon normalization NX = mesos*5000/coupon.
- Live prices need network access to henefm.com; if blocked, say so and do not invent prices.
