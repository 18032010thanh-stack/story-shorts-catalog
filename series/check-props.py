"""Check edited reveal/cut boundaries using the real episode scripts."""
import json
from pathlib import Path
import re
import sys

from camera_plan import assign_cue_ids, read_plan
from prop_timing import active_prop, compile_cue, validate_rows, word_start, zip_visible
from story import parse


# Expectations independent of the render cue table. Include cues with no special row.
BOUNDARIES = {
    'EP02': [
        ('C04L012', 'fish', 'tea', 'fish'),
        ('C05L003', 'sign', None, 'queue_sign'),
        ('C08L011', 'off', 'tv', 'tv_off'),
        ('C08L001', 'batteries', 'remote', 'battery'),
        ('C08L012', 'battery', 'fish', 'fish_battery'),
    ],
    'EP03': [
        ('C05L008', '', None, None),
        ('C06L002', 'trophy', None, 'hat'),
        ('C06L009', 'jar', None, 'jar'),
        ('C06L010', 'open', 'jar', 'jar_open'),
        ('C06L011', '', 'jar_open', 'jar_open'),
        ('C07L007', 'truck', None, 'truck_fleet'),
        ('C08L010', '', 'jar_open', 'jar_open'),
    ],
    'EP04': [
        ('C01L002', '', None, None),
        ('C02L002', 'ruler', None, 'ruler'),
        ('C02L007', 'through', 'ruler', 'splitrule'),
        ('C02L008', '', 'splitrule', 'splitrule'),
        ('C07L001', 'tree', 'pencil', 'tree_draft'),
        ('C07L002', '', 'tree_complete', 'tree_complete'),
        ('C07L003', '', 'tree_complete', 'tree_complete'),
        ('C08L010', 'pull', 'warning', 'warning_pulled'),
        ('C08L011', '', 'warning_pulled', 'warning_pulled'),
        ('C08L012', '', 'warning_pulled', 'warning_pulled'),
        ('C08L013', 'unzipping', 'warning_pulled', 'globe'),
    ],
}


def load_episode(root, episode):
    book = parse(root / f'{episode}.txt')
    rows = book['rows']
    assign_cue_ids(rows)
    read_plan(root / episode / 'direction.csv', rows)
    validate_rows(episode, rows)
    cursor = 0.0
    for row in rows:
        words = row['text'].split()
        row['a'] = cursor
        row['b'] = cursor + len(words) * .24
        row['words'] = [(word, cursor + i * .24) for i, word in enumerate(words)]
        row['first'] = row['cue'].endswith('L001')
        compile_cue(episode, row)
        cursor = row['b'] + .24
    return book


def check(episode, book):
    rows = {row['cue']: row for row in book['rows']}
    for cue, phrase, before, after in BOUNDARIES[episode]:
        row = rows[cue]
        at = next(time for token,time in row['words'] if re.sub(r"[^\w']", '', token.lower())==phrase) if phrase else row['a']
        assert active_prop(row, at - .001) == before, (episode, cue, 'before')
        assert active_prop(row, at + .001) == after, (episode, cue, 'after')
    if episode == 'EP04':
        bench = rows['C07L001']
        assert word_start(bench,'tree') < bench['bench_at'] < bench['bakery_at'] < bench['b']
        reveal = rows['C08L013']
        at = word_start(reveal, 'unzipping')
        assert not zip_visible(reveal, at - .001) and zip_visible(reveal, at + .001)
        assert all(not zip_visible(row, row['b']) for row in book['rows'] if row is not reveal)


if __name__ == '__main__':
    root = Path(__file__).resolve().parent
    episodes = sys.argv[1:2] or list(BOUNDARIES)
    for episode in episodes:
        book = load_episode(root, episode)
        check(episode, book)
        if len(sys.argv) == 3:
            rows = book['rows']
            frames = round(rows[-1]['b'] * 30) + 12
            score = dict(fps=30, project={'name':episode}, shots=[dict(start=row['a']) for row in rows],
                         volume=[0.] * frames, frames=frames, rows=rows, captions=[],
                         chapters=book['chapters'])
            Path(sys.argv[2]).write_text(json.dumps(score))
    print(sum(len(BOUNDARIES[episode]) for episode in episodes), 'prop expectations passed')
