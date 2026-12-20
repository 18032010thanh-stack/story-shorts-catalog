"""Authored shot framing for the Studio 3.5.0 camera timeline."""
SIZES = {
    'establish': .77,
    'medium': 1.,
    'close': 1.21,
    'two': .93,
    'insert': 1.40,
}
MOVES = {None, 'push', 'follow', 'shock'}


def apply_plan(rows, plan):
    assert set(plan) == {str(row['id']) for row in rows}
    for row in rows:
        mode, *moves = plan[str(row['id'])]
        move = moves[0] if moves else None
        assert mode in SIZES and len(moves) <= 1 and move in MOVES
        assert mode != 'two' or len(row['cast']) == 2
        assert move != 'follow' or mode == 'two'
        assert move != 'shock' or row['fx'] == 'gasp'
        row['camera'] = [mode, move]


def layout(row, center_x, center_y, object_x, object_y, side):
    mode, move = row['camera']
    if mode == 'establish':
        cx, cy = 0, -44
    elif mode == 'close':
        cx, cy = 0, -60
    elif mode == 'insert':
        cx, cy = object_x, object_y - 26
    else:
        cx, cy = center_x, center_y
    a, b = row['a'], row['b']
    z = SIZES[mode]
    track = [(a, cx, cy, z)]
    if move == 'push':
        track.append((min(b, a + 1.45), cx - side * 75, cy - 20, z + .105))
    elif move == 'follow':
        track.append((min(b, a + 1.3), cx + side * 175, cy - 32, z))
    return track
