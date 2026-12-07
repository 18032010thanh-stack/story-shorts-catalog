# Reference-first production contract
Status: source audit completed; rebuilding not started. Freeze the existing Truthmoney v2 preview as a failed artistic baseline. Do not promote it to HD simply because GATES passed.

## Evidence from the original author ZIP
- SKILL.md: story -> voice/words -> director's shotlist -> builder -> hard gates -> judge -> human review. The template is an authorized starting scaffold, not a finished-film quality benchmark.
- agents/director-shot-lists-both-films.md: exact word times, subjects/props, individual acting and reaction timing, camera arrival word, transition, caption placement, SFX, build list, sound-off test.
- references/STYLE-BIBLE.md and references/rick-study/: existing measured style guidance. Reuse it rather than conduct redundant research.
- code/src/videos/glassdrop/stage.ts: independent faces, beats, gaze, seed, laughStyle, propFrom/Until, sayRange, staggered reactions; use absolute vs local frame correctly.
- code/src/videos/lightning/takes.ts: pv manual camera coordinates, w(word,{after:...}), creep, timed move durations; why for each take. The exact set geometry and action dictate camera choice, not a quota.
- code/src/videos/glassdrop/look.ts: MOODS, scene lights, FX, TRANSITIONS and caption settings. code/src/engine/render/Video.tsx actually imports Post, MoodLights, Shafts, Dust, Practicals, ContactShadows. The older CODE_README premium-not-included description conflicts with actual source; prefer implementation and LOOK-API.md.
- code/src/engine/chars/rig.tsx: seq already provides anticipation/snap and expression transitions; facesAt converts local to absolute frames; gaze is world-coordinate; props belong in drawn hand; reach is world-point IK; sayRange needs after for repeated words.
- examples/JUDGE-example.md: 4 fps full contact sheet, 6–30 fps detail strips, full resolution crops, explicit timestamped defects, compare actual renders not claimed fixes; v46 still scored 7.9, so examples are references not perfection.
- code/tools_mix.py: cue under levels, music ducking, -14 LUFS target.

## Mandatory next production sequence
1. Rework story for existing, visually legible actions and available sets/props. Audit causal consistency and sound-off comprehensibility. Retain old voice only if script remains identical. Build coverage table BEFORE writing code. No arbitrary asset/shot/action caps; missing assets only when story requires them.
2. Director plan from real word boundaries. Each take: why, exact visual evidence, lead and listener actions, gaze/face/beats, prop continuity, camera start/arrival/end, scene mood, transition, captions, SFX. Use manual camera pv for geometry/prop inserts and native solver where it fits. No numeric take quota.
3. Rebuild story-only stage/takes/set/look using verified reference examples. Reuse original rig and assets first; custom poses or props require isolated visual proof. Keep engine changes minimal and justified. Avoid generic static sidewalk performance. Existing look defaults are not absence of all post processing; supply story-specific overrides. Shared prop anchors where needed.
4. Test a compact representative sequence (hook + one real action + consequence + reaction), not a whole film. Batch meaningful alternatives in a single cloud render where useful. Native gates with no unjustified waivers; inspect rendered action before scaling. Do not claim a fix until rendered proof.
5. Full preview only after representative sequence clears visual/causal QA. Mix voice + justified SFX + quiet bed using original mix tools. Full film 2–4 fps overview, 6–30 fps event strips, mute/no-caption pass, full-size crops. Compare to both reference films and baseline. Fix actual defects; only then HD and blackdetect.
6. Keep versions and timestamped evidence. Render on GitHub per owner choice (author README assumes local computer; cloud is a deliberate adaptation). Never overwrite accepted baselines.

## Explicit failure modes in prior implementation
- GATES zero used as proxy for artistic quality.
- Very sparse independent face/gaze/beat control; camera was largely general framing rather than visual evidence.
- Default look without story-specific mood direction. Empty things/cars/meters arrays.
- Voice-only audio mix. Hand-authored word-index ranges brittle under script changes.
- Too much iterative technical fixing on a full story before a representative scene achieved the reference quality.
- Prior latest v3 patch and v2 are not approved for final delivery. No final render until the quality gate above.
