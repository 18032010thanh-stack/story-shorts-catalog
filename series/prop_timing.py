"""Editorial prop cues. Times come from the same WAV clock as captions."""
import re


# cue: (trigger, before, after). An empty trigger holds a known state for the shot.
CUES = {
    'EP02': {
        'C04L012': ('fish', 'tea', 'fish'),
        'C05L003': ('sign', None, 'queue_sign'),
        'C05L004': ('twelve', 'queue', 'queue'),
        'C05L009': ('hours', 'queue', 'queue'),
        'C07L008': ('hour', 'queue', 'queue'),
        'C07L013': ('hours', 'queue', 'queue'),
        'C08L011': ('off', 'tv', 'tv_off'),
        'C08L001': ('batteries', 'remote', 'battery'),
        'C08L012': ('battery', 'fish', 'fish_battery'),
    },
    'EP03': {
        'C05L008': ('', None, None),
        'C06L002': ('trophy', None, 'hat'),
        'C06L009': ('jar', None, 'jar'),
        'C06L010': ('open', 'jar', 'jar_open'),
        'C06L011': ('', 'jar_open', 'jar_open'),
        'C07L007': ('truck', None, 'truck_fleet'),
        'C08L010': ('', 'jar_open', 'jar_open'),
    },
    'EP04': {
        'C02L002': ('ruler', None, 'ruler'),
        'C02L007': ('through', 'ruler', 'splitrule'),
        'C07L001': ('tree', 'pencil', 'tree_draft'),
        'C07L002': ('', 'tree_complete', 'tree_complete'),
        'C07L003': ('', 'tree_complete', 'tree_complete'),
        'C08L010': ('pull', 'warning', 'warning_pulled'),
        'C08L011': ('', 'warning_pulled', 'warning_pulled'),
        'C08L012': ('', 'warning_pulled', 'warning_pulled'),
        'C08L013': ('unzipping', 'warning_pulled', 'globe'),
    },
}


def token(word):
    return re.sub(r"[^\w']", '', word.lower())


def validate_rows(episode, rows):
    by_cue = {row['cue']: row for row in rows}
    for cue, (word, _, _) in CUES.get(episode, {}).items():
        row = by_cue[cue]
        words = [token(w) for w in row['text'].split()]
        if word and words.count(word) != 1:
            raise ValueError(f'{episode} {cue}: expected unique word {word!r}')
        if cue == 'C07L001' and episode == 'EP04' and not all(words.count(w)==1 for w in ('bench','bakery')):
            raise ValueError('Bench draft requires bench and bakery cues')


def word_start(row, word):
    return next(at for text, at in row['words'] if token(text)==word)


def compile_cue(episode, row):
    row['episode'] = episode
    if episode=='EP02' and row['prop']=='queue':
        row['queue_display'] = {'C05L004':'812','C05L007':'812','C05L009':'6 HOURS',
                                'C07L008':'5 HOURS','C07L013':'1 HOUR'}.get(row['cue'],'')
    item = CUES.get(episode, {}).get(row['cue'])
    if item is None:
        if episode=='EP04' and row['chapter']==1 and row['prop']=='ruler':
            item = ('', None, None)
        else:
            return
    word, before, after = item
    at = word_start(row, word) if word else row['a']
    row['prop_timing'] = [at, before, after]
    if episode=='EP02' and row['prop']=='queue':
        row['queue_before'] = {'C05L009':'812','C07L008':'6 HOURS','C07L013':'5 HOURS'}.get(row['cue'],'')
    if episode=='EP04' and row['cue']=='C07L001':
        row['bench_at'] = word_start(row,'bench')
        row['bakery_at'] = word_start(row,'bakery')
    if (episode,row['cue']) in {('EP02','C04L012'),('EP03','C06L010')}:
        row['impact_at'] = at


def active_prop(row, time):
    plan = row.get('prop_timing')
    if plan is None:
        return row['prop']
    at, before, after = plan
    return after if time >= at else before


def zip_visible(row, time):
    """Only the authored reveal can open the map zipper."""
    timing = row.get('prop_timing')
    return row['fx'] == 'zip' and timing is not None and active_prop(row, time) == 'globe'
