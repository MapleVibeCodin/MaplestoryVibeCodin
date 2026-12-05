---
name: ev
description: Expected value calculations: crates, scrolling, drops. Use when the user asks for an EV or ROI.
---

- Crates: put rewards in a CSV `reward_id,reward,pull_rate,price_nx` and run `python tools/crate_ev.py FILE --units percent [--cost-nx N]`. Exit 2 means partial: report it as partial.
- Scrolling: start from `git grep -n "EV" scrolling-ev/`.
- Compute with Python, not in your head. State missing prices instead of guessing.
