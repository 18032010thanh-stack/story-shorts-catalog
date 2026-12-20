"""Load camera choices by stable cue ID and stage them on the Studio timeline."""
import csv

SIZES = {'establish': .77, 'medium': 1., 'close': 1.21, 'two': .93, 'insert': 1.40, 'reaction': 1.13}
ALIASES = {'Một vai': 'medium', 'Hai vai': 'two', 'Cận vật': 'insert'}
MOVES = {None, 'push', 'pull', 'follow', 'whip', 'shock', 'dip'}


def read_plan(path, rows):
    """Read a direction sheet with cue/camera or the existing Vietnamese headers."""
    with open(path, encoding='utf-8-sig', newline='') as source:
        table = csv.DictReader(source)
        fields = table.fieldnames or []
        cue_field = 'cue' if 'cue' in fields else 'Mã câu'
        camera_field = 'camera' if 'camera' in fields else 'Góc máy'
        if not {cue_field, camera_field} <= set(fields):
            raise ValueError(f'{path}: missing cue or camera column')
        plan = {}
        for item in table:
            cue = item[cue_field].strip()
            raw = item[camera_field].strip()
            if cue in plan:
                raise ValueError(f'{path}: duplicate cue {cue}')
            plan[cue] = raw.split('+') if raw else []
    expected = {row['cue'] for row in rows}
    if set(plan) != expected:
        raise ValueError(f'{path}: missing {sorted(expected-set(plan))}; extra {sorted(set(plan)-expected)}')
    for row in rows:
        parts = plan[row['cue']]
        if not parts:
            continue
        mode, *rest = (field.strip() for field in parts)
        mode = ALIASES.get(mode, mode)
        move = rest[0] if rest else None
        if mode not in SIZES or len(rest) > 1 or move not in MOVES:
            raise ValueError(f"{path}: {row['cue']}: invalid camera {'+'.join(parts)}")
        if (mode in ('two', 'reaction') or move == 'follow') and len(row['cast']) != 2:
            raise ValueError(f"{path}: {row['cue']}: camera needs two roles")
        if move == 'shock' and row['fx'] not in {'gasp', 'snap', 'splash', 'slam'}:
            raise ValueError(f"{path}: {row['cue']}: shock needs a matching impact cue")
        row['camera'] = [mode, move]


def assign_cue_ids(rows):
    counts = {}
    for row in rows:
        chapter = row['chapter']
        counts[chapter] = counts.get(chapter, 0) + 1
        row['cue'] = f'C{chapter:02}L{counts[chapter]:03}'


def layout(row, center_x, center_y, object_x, object_y, side, listener=None):
    mode, move = row['camera']
    if mode == 'establish':
        cx, cy = 0, -44
    elif mode == 'close':
        cx, cy = 0, -60
    elif mode == 'insert':
        cx, cy = object_x, object_y - 26
    elif mode == 'reaction':
        cx, cy = listener[0], listener[1] - 46
    else:
        cx, cy = center_x, center_y
    a, b = row['a'], row['b']
    z = SIZES[mode]
    track = [(a, cx, cy, z)]
    if move == 'push':
        track.append((min(b, a + 1.45), cx - side * 75, cy - 20, z + .105))
    elif move == 'pull':
        track[0] = (a, cx + side * 65, cy - 22, z + .15)
        track.append((min(b, a + 1.55), cx, cy, z))
    elif move in ('follow', 'whip'):
        speed, distance = (1.3, 175) if move == 'follow' else (.36, 395)
        track[0] = (a, cx - side * distance, cy - 25, z)
        track.append((min(b, a + speed), cx, cy, z))
    return track


def dip_opacity(time, start, next_cut, incoming, outgoing):
    fraction_in = 1 - min(1, max(0, (time - start) / .36)) if incoming else 0
    fraction_out = 1 - min(1, max(0, (next_cut - time) / .28)) if outgoing else 0
    return round(220 * max(fraction_in, fraction_out) ** 2)
