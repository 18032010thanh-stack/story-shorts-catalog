"""Use the portable preview stages with the same approved audio for both passes."""
from pathlib import Path
import sys
run=int(sys.argv[1])
template=Path('kit/preview.yml').read_text()
jobs=template[template.index('  smoke:'):template.index('  speech-check:')]
jobs=jobs.replace("    needs: mix\n",'').replace("    if: \"!contains(github.event.head_commit.message, '[listen]')\"\n",'')
jobs=jobs.replace('          persist-credentials: false','''          persist-credentials: false
      - uses: actions/download-artifact@v4
        with:
          github-token: ${{ github.token }}
          run-id: RUN
          name: Countryballs-Studio-3.4.0
          path: unpacked
      - run: |
          mv unpacked/NightDesk .
          mkdir -p .agents/skills
          cp -r unpacked/.agents/skills/countryballs-github .agents/skills/
          cp bench/7.json NightDesk/scenes/7.json''')
jobs=jobs.replace('          name: EP01-Mix-v4-PREVIEW','''          github-token: ${{ github.token }}
          run-id: RUN
          name: EP01-locked-340''')
jobs=jobs.replace('run-id: RUN','run-id: '+str(run)).replace('.github/workflows/desk.yml','.github/workflows/benchmark340.yml')
jobs=jobs.replace('          cache: pip\n          cache-dependency-path: .agents/skills/countryballs-github/assets/studio/requirements.txt\n','')
Path('.github/workflows/benchmark340.yml').write_text('''name: Studio 3.4.0 • EP01 preview measurement
on:
  push:
    branches: [library/studio-3.4.0]
    paths: ['bench/7.json', '.github/workflows/benchmark340.yml']
permissions:
  actions: read
  contents: read
env:
  PYTHONDONTWRITEBYTECODE: '1'
jobs:
'''+jobs)
