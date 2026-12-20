# Map Panic Club production

For work in series/ or on the Map Panic Club preview, start with [the production guide](kit/QUY-TRINH-MAP-PANIC.md). Read earlier episode work only when diagnosing a related failure.

Use `bash series/check-preview.sh` before dispatch. Run synthesis, rendering and media checks on public GitHub-hosted Actions. Preserve the episode and cue IDs in series/takes.csv and keep its displayed dialogue as the source for Kokoro WAVs. Diagnose from the source, scene configuration, and failing Actions step. Review video only when these do not explain the issue or the user asks for visual review.

Deliver one complete preview. Wait for approval before FINAL.

For a revealed or moving prop, define the keyword, the visible state on both sides of it, and what survives the next cut. Add a boundary check when fixing a recurring failure. Run sparse checks before an approved full render rather than using a full render to diagnose code. Packaging, rules and documentation updates must not trigger a film render.

Track GitHub Actions by exact commit and run ID. Use `bash series/github-run.sh RUN_ID` for a single status check or its `--wait` mode at 90-second intervals. Open the failed job log only if the run fails. Use the workflow summary and artifact links on success.

Private foreground props use distinct owner/model IDs. Shared props preserve one instance and state across cuts. Review the literal cue, object and effect together when changing dialogue. Prefer a small hosted smoke test before a film render and reuse verified two-chapter renders with matching content hashes.
