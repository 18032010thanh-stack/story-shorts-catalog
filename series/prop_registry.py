"""Ownership and model identity for recurring foreground props."""

# Shape and trim are part of the variant, not a tint-only substitution.
PALLETTES = {
    'U': (42, '087ac2', 'f14c49'), 'C': (13, 'c5464f', 'f7d6b9'),
    'M': (22, '118868', 'ffd05c'), 'B': (31, '644f8d', 'efd4aa'),
    'P': (7, 'bb5874', 'e6f3f8'), 'F': (48, '344bb4', 'ffcc6a'),
    'G': (4, '394756', 'f4c845'), 'J': (17, '904f36', 'fff0d3'),
}
# Shared stage locations for the same object across changes of speaker/crop.
ANCHORS = {
    'EP03': {'jar': ('P', -3.5, 1.2)},
    'EP04': {'wet-paint-sign': ('P', -3.5, .6)},
}


def asset(episode, row, kind):
    owner = row['cast'][0]
    if kind in {'phone', 'clock', 'sign'}:
        return dict(id=f'{episode}/{owner}/{kind}', owner=owner, model=f'{kind}/{owner}')
    if kind in {'jar', 'jar_open'}:
        return dict(id='jar', owner='P', model='jar/fog')
    if kind in {'warning', 'warning_pulled'}:
        return dict(id='wet-paint-sign', owner='F', model='sign/wet-paint')
    if kind == 'queue_sign':
        return dict(id='request-sign', owner='U', model='sign/queue')
    if kind in {'tv', 'tv_off'}:
        return dict(id='japan-tv', owner='J', model='tv/japan')
    if kind in {'ruler', 'splitrule'}:
        return dict(id='border-ruler', owner='G', model='ruler/germany')
    if kind in {'truck', 'truck_fleet'}:
        return dict(id='canada-crew', owner='C', model='truck/canada')
    return None


def stage_anchor(episode, row):
    cue = row.get('cue', '')
    if episode=='EP03' and cue in {'C06L009','C06L010','C06L011'}:
        return ('GP', ANCHORS[episode]['jar'])
    if episode=='EP04' and cue in {'C08L008','C08L009','C08L010','C08L011','C08L012','C08L013'}:
        return ('GP', ANCHORS[episode]['wet-paint-sign'])
    return None


def validate_assets(episode, rows):
    private_models = {}
    for row in rows:
        if row['prop'] not in {'clock','phone','sign'}:
            continue
        record = asset(episode,row,row['prop'])
        previous = private_models.setdefault(record['model'],record['owner'])
        assert previous==record['owner']
        assert record['owner'] in PALLETTES
    assert len({variant[0] for variant in PALLETTES.values()})==len(PALLETTES)
