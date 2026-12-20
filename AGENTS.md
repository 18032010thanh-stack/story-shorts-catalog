# Map Panic Club production

For work in series/ or on the Map Panic Club preview, start with [the production guide](kit/QUY-TRINH-MAP-PANIC.md). Read earlier episode work only when diagnosing a related failure.

Use `bash series/check-preview.sh` before dispatch. Run synthesis, rendering and media checks on public GitHub-hosted Actions. Preserve the episode and cue IDs in series/takes.csv and keep its displayed dialogue as the source for Kokoro WAVs. Diagnose from the source, scene configuration, and failing Actions step. Review video only when these do not explain the issue or the user asks for visual review.

Deliver one complete preview. Wait for approval before FINAL.
