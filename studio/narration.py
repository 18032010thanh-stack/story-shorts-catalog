"""Add an optional timed voice stem. Reuse the encoded video with stream copy."""
import json
from pathlib import Path
import subprocess
import sys

def stamp(frame):
    sec, ms = divmod(round(1000 * frame / 30), 1000)
    minute, sec = divmod(sec, 60)
    return f'{minute//60:02}:{minute%60:02}:{sec:02},{ms:03}'

def captions(doc):
    cursor=0
    lines=[]
    for i,shot in enumerate(doc['shots'],1):
        end=cursor+shot['frames']
        lines.append(f"{i}\n{stamp(cursor)} --> {stamp(end)}\n{shot['line'].strip()}\n\n")
        cursor=end
    Path('out/shop.en.srt').write_text(''.join(lines))
    return cursor/30

def voice_length(path):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries',
        'format=duration','-of','csv=p=0',str(path)]))

def mix(path,duration):
    target=Path('out/shop.mp4')
    final=Path('out/voiced.mp4')
    graph=(
        '[1:a]highpass=f=80,acompressor=threshold=0.1:ratio=3:attack=5:release=80,'
        'loudnorm=I=-16:TP=-2:LRA=9,aresample=48000,apad,asplit=2[vo][key];'
        '[0:a]aresample=48000,volume=-3dB[effects];'
        '[effects][key]sidechaincompress=threshold=0.04:ratio=3:attack=15:release=240[bed];'
        '[vo][bed]amix=inputs=2:duration=shortest:normalize=0,'
        'loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[master]'
    )
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(target),'-i',str(path),
        '-filter_complex', graph,'-map','0:v','-map','[master]','-c:v','copy',
        '-c:a','aac','-b:a','192k','-t',str(duration),'-movflags','+faststart',str(final)],check=True)
    final.replace(target)

if __name__=='__main__':
    doc=json.loads(Path('src/studio/episode.json').read_text())
    seconds=captions(doc)
    voice=Path('../../../voice.wav')
    if voice.exists():
        if abs(voice_length(voice)-seconds)>0.08:
            raise SystemExit('Use a voice track aligned to the episode, including end silence')
        if sys.argv[1]=='mix':
            mix(voice,seconds)
