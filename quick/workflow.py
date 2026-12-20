import sys
from pathlib import Path
run=int(sys.argv[1])
src=Path('kit/quick350.yml').read_text()
s="""name: Countryballs Studio 3.5.0 • Single chapter
on:
  push:
    branches: [library/studio-3.5.0]
    paths: ['quick/chapters/**']
"""+src[src.index('permissions:'):]
s=s.replace('      CHAPTER: ${{ inputs.chapter }}','      BEFORE: ${{ github.event.before }}')
s=s.replace('          persist-credentials: false','''          persist-credentials: false
          fetch-depth: 2
      - uses: actions/download-artifact@v4
        with:
          github-token: ${{ github.token }}
          run-id: RUN_ID
          name: Countryballs-Studio-3.5.0
          path: unpacked
      - run: |
          mv unpacked/NightDesk .
          mv unpacked/.agents .''')
s=s.replace('${{ inputs.mix_run }}','RUN_ID').replace('EP01-Mix-v4-PREVIEW','EP01-locked-350').replace('RUN_ID',str(run))
s=s.replace('bash NightDesk/fast350.sh','python quick/launch.py')
Path('.github/workflows/quick350.yml').write_text(s)
