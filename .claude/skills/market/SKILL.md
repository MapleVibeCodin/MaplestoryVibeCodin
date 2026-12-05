---
name: market
description: HeneFM / free market data and channel or deal research. Use for market prices, listings, scanners of the FM feed.
---

- Prior research: `git grep -n "<words>" market-data/ checkpoints/`.
- HeneFM API limits: 30 requests/min, 2,400/day, 1,000 items/day; personal key covers /me, /market, /items/{id}/price only. Stop when a limit is reached.
- The key is configured only through the secure credential form; never ask for it in chat.
- If the host is blocked by the network proxy, report it and stop.
