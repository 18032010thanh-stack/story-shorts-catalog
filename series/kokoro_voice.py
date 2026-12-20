"""Render and validate WAVs indexed by the original cue IDs."""
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import wave

from story import parse

PARTS = ('EP02', 'EP03', 'EP04')
VOICE = 'am_puck'
LANGUAGE = 'en-us'
RATE = 24000
MODEL = 'kokoro-v1.0.int8.onnx'
CACHE = Path('kokoro-wav')
ROOT = Path(__file__).resolve().parent


def cues():
    with (ROOT / 'takes.csv').open(encoding='utf-8-sig', newline='') as source:
        table = list(csv.DictReader(source))
    expected = []
    for episode in PARTS:
        line_in_chapter = {}
        for row in parse(ROOT / f'{episode}.txt')['rows']:
            chapter = row['chapter']
            line_in_chapter[chapter] = line_in_chapter.get(chapter, 0) + 1
            expected.append((episode, f"C{chapter:02}L{line_in_chapter[chapter]:03}", row['text']))
    actual = [(r['Tập'], r['Câu'], r['Lời hiện chữ']) for r in table]
    assert len(actual) == len(expected) == 291
    for entry, script in zip(actual, expected, strict=True):
        if entry != script:
            raise ValueError(f'{entry[0]} {entry[1]}: align takes.csv with script and review its cues')
    assert all(text.strip() and not re.search(r'[\[\]]', text) for _, _, text in actual)
    return actual


def load_model():
    from pathlib import Path
    from urllib.request import urlretrieve
    import onnxruntime as ort
    from kokoro_onnx import Kokoro

    assets = Path('kokoro-model')
    assets.mkdir(exist_ok=True)
    base = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/'
    for name in (MODEL, 'voices-v1.0.bin'):
        target = assets / name
        if not target.exists():
            temporary = target.with_suffix('.download')
            urlretrieve(base + name, temporary)
            temporary.replace(target)
    options = ort.SessionOptions()
    options.intra_op_num_threads = min(4, os.cpu_count() or 1)
    options.inter_op_num_threads = 1
    session = ort.InferenceSession(str(assets / MODEL), sess_options=options, providers=['CPUExecutionProvider'])
    assert session.get_providers() == ['CPUExecutionProvider']
    return Kokoro.from_session(session, str(assets / 'voices-v1.0.bin'))


def render():
    import numpy as np
    import soundfile as sf

    assert os.environ['RUNNER_ENVIRONMENT'] == 'github-hosted'
    model = None
    manifest = []
    rendered = 0
    for episode, cue, text in cues():
        folder = CACHE / episode
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f'{cue}.wav'
        keyfile = path.with_suffix('.sha256')
        key = hashlib.sha256(text.encode('utf-8')).hexdigest()
        valid = False
        if path.exists() and keyfile.exists() and keyfile.read_text().strip() == key:
            try:
                with wave.open(str(path), 'rb') as audio:
                    valid = (audio.getframerate(), audio.getnchannels(), audio.getsampwidth()) == (RATE, 1, 2)
                    valid &= len(audio.readframes(audio.getnframes())) == audio.getnframes() * 2 > 0
            except (wave.Error, EOFError):
                pass
        if not valid:
            if model is None:
                model = load_model()
            samples, rate = model.create(text, voice=VOICE, speed=1.0, lang=LANGUAGE)
            assert rate == RATE and len(samples) > 0 and np.isfinite(samples).all()
            assert np.max(np.abs(samples)) > .01, cue
            temporary = path.with_suffix('.tmp')
            sf.write(temporary, samples, rate, format='WAV', subtype='PCM_16')
            temporary.replace(path)
            keyfile.write_text(key + '\n')
            rendered += 1
        with wave.open(str(path), 'rb') as audio:
            frames = audio.getnframes()
        manifest.append(dict(episode=episode, cue=cue, text=text, frames=frames, wav=str(path)))
    Path('kokoro-voices.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    print(f'Validated {len(manifest)} WAVs ({rendered} synthesized). {VOICE}, {LANGUAGE}, INT8 CPU.')


if __name__ == '__main__':
    if sys.argv[1:] == ['--check']:
        print(f'{len(cues())} cue IDs in script order')
    else:
        render()
