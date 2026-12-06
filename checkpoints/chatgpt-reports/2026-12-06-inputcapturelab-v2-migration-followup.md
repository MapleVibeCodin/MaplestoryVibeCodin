# InputCaptureLab V2 migration follow-up — 2026-12-06 UTC

Append-only supplement to 2026-12-06-inputcapturelab-local-baseline-and-archive.md (blob d294a755c712a099942774c10e698b1ed694127f). Source: user-supplied partial Claude completion transcript, Dec 5 at 11:28 PM Pacific. Reported elapsed work 8m14s.

## Reported migration result

- V2 GUI opened and closed with exit code 0 in a no-argument launcher test.
- Claude reports preserving interrupted historical runs as-is and documenting them in the history record.
- Future development is confined to V2; original and archive are not to be written to.
- Local V2 launch and Claude working-directory commands were provided in the original private transcript; personal filesystem paths omitted here.

## Additional historical evidence

- runs/20261205_225357_numbered_states: nominal reference run verified 20/20 states. Two subsequent controls stopped with focus_lost.
- runs/20261205_230534_input_workflow: phases 1 and 2 succeeded, then the suite stopped during its first control.
- Neither interrupted suite reportedly recorded an unverified result as success. Do not count either as a complete suite pass.
- Claude attributed these runs to sessions outside its own; operator identity is not established.

## Outstanding verification

The provided excerpt starts at the end of a test table. It does not include the complete archive manifest, file counts, byte counts, hash comparisons, environment isolation evidence, full V2 test table or verbatim history inventory. Do not claim these independently verified. Preserve the full local archive and request evidence only when needed; no public raw private logs or executable input code.

This is a documentation update only, not a new worker assignment or authorization for live integration. Existing controlled reference-app results and scope limits remain in effect. No changes to original checkpoint, main, permissions, deployments or runtime. Pre-write branch head: d33f3cf3e38907ed87266eee5af997a948599702.
