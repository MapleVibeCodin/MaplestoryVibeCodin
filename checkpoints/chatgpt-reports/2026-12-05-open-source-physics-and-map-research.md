# Open-source physics and map research — 2026-12-05

Supporting research for W02, not a new dispatch or a completed implementation. Reuse existing input lab v2 and synthetic observation evidence. V3–V7 local artifacts and video inventory have been reported in conversation, but not independently revalidated or published in this operation. Keep manually playable reference recreation separate from synthetic automation.

## Reviewed public references
- https://github.com/ilia810/MapleUnity — legacy v83 Unity/C# client, documented movement, terrain, portal and clock regression tests.
- https://github.com/ilia810/MapleUnity/blob/master/PHYSICS_IMPLEMENTATION.md — legacy fixed-step physics discussion.
- https://github.com/Sheilem/maplewright — legacy v83 Rust/WASM engine, foothold physics; copyleft licensing caveat.
- https://github.com/ryantpayton/MapleStory-Client — HeavenClient, independently implemented C++ client.
- https://github.com/StoryOpen/OpenStory — HeavenClient-derived client.
- https://github.com/ppodds/UniStory — Unity emulator, map and physics abstractions.
- https://github.com/andrenogrib/gms_v83_wztoweb — legacy structured-data browser.
- https://github.com/lastbattle/Harepacker-resurrected and https://lastbattle.github.io/Harepacker-resurrected/ — map-editing and asset-data tools; use authorized offline assets only.
- https://docs.opencv.org/4.x/d4/dee/tutorial_optical_flow.html — apparent motion can include camera movement; offline footage QA.
- https://static.runelite.net/runelite-api/apidocs/net/runelite/api/CollisionData.html — conceptual contrast between tile collision and side-scrolling terrain.
- https://docs.godotengine.org/en/stable/tutorials/physics/physics_introduction.html — independent collision concepts.
- https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent — input event properties.
- https://developer.mozilla.org/en-US/docs/Web/API/Event/isTrusted — event provenance cannot establish physical origin.
- https://meowdb.com/msclassic/guides/speed-jump-and-movement — published 2026-11-13 community video measurements; Classic World base speed differs from old client. Baseline 100 Speed / 100 Jump. Source is not an independently reproduced experiment.

Public automation-project descriptions were also surveyed at a conceptual level: observation versus interpretation, state machines, structured geometry, replayable tests. No bot code, input adapters, memory-access techniques, production-route data or game-specific timings imported. No installation, license clearance or execution of third-party source. Search is not exhaustive, and one movement wiki page was inaccessible on open.

## Research decisions
Prioritize pure physics/regression architecture, authorized native map data for manually playable reference only, coordinate/rendering separation, recording provenance and uncertainty. The prior conversation reported 25 distinct accessible videos; use them only for permitted passive visual validation, not extraction of executable live routes or input timings. Native Classic World map geometry is still unverified. Legacy source is not proof of modern behavior. For future W02 work when eligible, review actual licenses before incorporation; write independent isolated fixtures and record test results. No new assignment, trigger, main writes, external code execution, new permission or cost. Existing program gates unchanged.
