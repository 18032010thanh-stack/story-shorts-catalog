"""Create a three-minute picture and subtitle clock without any audio."""
import os
import json
from math import sin
import sys
from pathlib import Path

from story import parse
from camera_plan import assign_cue_ids, read_plan

DURATION = 180
FPS = 30


def prepare(source):
    story = parse(source, chapters_expected=4, minimum_lines=28)
    rows = story['rows']
    weights = [max(7, len(row['text'].split()) + 4) for row in rows]
    cursor = 0
    for index, (row, weight) in enumerate(zip(rows, weights)):
        length = weight / sum(weights) * DURATION
        row.update(a=cursor, b=cursor + length - .38,
                   first=(index == 0 or row['chapter'] != rows[index-1]['chapter']))
        cursor += length
    assign_cue_ids(rows)
    read_plan(Path(source).with_name("direction.csv"), rows)
    return story


if __name__ == '__main__':
    story = prepare(sys.argv[1])
    if '--check' not in sys.argv:
        assert os.environ['RUNNER_ENVIRONMENT'] == 'github-hosted'
        from dialogue import export_srt
        from story import CAST
        rows = story['rows']
        caps = [(row['a'], row['b'], row['cast'][0],
                 CAST[row['cast'][0]][0] + ': ' + row['text']) for row in rows]
        export_srt(caps, '../build/Map-Panic-Club-demo.en.srt')
        frames = DURATION * FPS
        score = dict(fps=FPS, project={'name':'EP05'}, shots=[dict(start=row['a']) for row in rows],
                     duration=DURATION, volume=[.12 + .38 * abs(sin(frame * .66)) for frame in range(frames)], frames=frames,
                     chapters=story['chapters'], rows=rows, captions=[])
        Path('score.json').write_text(json.dumps(score))
    print(len(story['rows']), 'lines,', DURATION, 'seconds')
