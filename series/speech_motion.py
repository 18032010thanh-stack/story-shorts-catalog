"""Grounded acting for dialogue and a separate trigger for large reactions."""
from math import cos, pi


def startled(cue, raw, speaker):
    return (
        cue in {'gasp', 'splash'}
        or speaker and cue == 'slam'
        or speaker and raw.startswith(('[excited]', '[shocked]', '[gasps]', '[startled]'))
    )


def speech_pose(time, start, end, side, speaker, line):
    phase = min(1, max(0, (time - start) / (end - start)))
    if not speaker:
        # A listener reacts after the speaker has started.
        phase = min(1, max(0, (phase - .28) / .72))
    envelope = .5 - .5 * cos(2 * pi * phase)
    tilt = (3.6 if speaker else 2.8) * side * envelope
    nod = .5 - .5 * cos(4 * pi * phase)
    if line % 3 == 0:
        tilt += 1.4 * side * nod
    lean = (.065 if speaker else .032) * side * envelope
    compression = -.026 * envelope + .012 * nod
    return lean, 0., compression, tilt, 0., 0.
