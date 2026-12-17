---
name: countryballs-github
description: Produce and verify a long-form English Countryballs cartoon on GitHub Actions.
---
Use the latest studio branch of 18032010thanh-stack/story-shorts-catalog when the workspace is empty. Copy its .agents/skills/countryballs-github to /workspace/.agents/skills. Read references/lessons.md, assets/studio/library.json and the last story. Keep each new script outside the skill. Never include credentials or user files. Verify current events with dated primary sources and separate fictional dialogue from evidence in the .md sidecar.

Write /workspace/slug.txt with twelve 40-second chapters. Header "# North | Chapter name | UX" then 12 to 16 shots like "3 U! pair phone Who ordered that?" or "2 .~ item phone". Weight proportional to time. Moods + - ? ! ~. Views pair, solo, duo (large prop), item (silent). Write /workspace/slug.md with # English title, description, sources, Natural Earth credit. No voice, subtitles or Shorts. Add only reused or story-specific assets. All rendering including images, music and encoding runs on GitHub hosted runners.

From this folder run python scripts/studio.py plan /workspace/slug.txt. Fix rapid lines. With production authorization use submit instead of plan plus --approved-plan HASH. Run python scripts/studio.py wait slug once. Draft the next film during the run. Check downloaded Preview.jpg, dialogue, SHA and results. Record a short lesson in references/lessons.md before the next release. Provide direct GitHub Releases links to the film and Editor.zip. No YouTube upload.
