"""Encode a native-resolution Studio picture and perform delivery checks."""
import argparse
import json
import os
from pathlib import Path
import subprocess
from fractions import Fraction


def probe(path):
    result = subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', path])
    return json.loads(result)['streams']


def ffmpeg(*args):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-xerror', *args], check=True)


def export_preview(source, output, width, frames, audio, captions):
    if os.environ.get('RUNNER_ENVIRONMENT') != 'github-hosted':
        raise RuntimeError('Run media export on GitHub-hosted Actions')
    if width not in (960, 1920) or frames <= 0:
        raise ValueError('Use 960 or 1920 pixel native picture and a positive frame count')

    def validate(path, has_audio):
        streams = probe(path)
        video = [stream for stream in streams if stream['codec_type'] == 'video']
        sounds = [stream for stream in streams if stream['codec_type'] == 'audio']
        if len(video) != 1 or len(sounds) != int(has_audio):
            raise ValueError(f'{path}: unexpected stream layout')
        track = video[0]
        if (track['width'], track['height']) != (width, width * 9 // 16):
            raise ValueError(f'{path}: expected native {width} width')
        if Fraction(track['avg_frame_rate']) != 30 or int(track['nb_frames']) != frames:
            raise ValueError(f'{path}: frame count or rate mismatch')
        for stream in (track, *sounds):
            if abs(float(stream['start_time'])) >= .04 or abs(float(stream['duration']) - frames / 30) >= .04:
                raise ValueError(f'{path}: stream timing mismatch')

    validate(source, audio)
    mapping = ['-map', '0:a:0', '-c:a', 'copy'] if audio else ['-an']
    ffmpeg('-i', source, '-map', '0:v:0', *mapping, '-vf', captions,
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p',
           '-movflags', '+faststart', output)
    validate(output, audio)
    ffmpeg('-i', output, '-f', 'null', '-')
    print(f'{width}x{width * 9 // 16}, 30 fps, {frames} frames, {frames / 30:.3f}s, audio={audio}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--width', type=int, choices=(960, 1920), required=True)
    parser.add_argument('--frames', type=int, required=True)
    parser.add_argument('--audio', action='store_true')
    parser.add_argument('--captions', required=True)
    args = parser.parse_args()
    export_preview(args.source, args.output, args.width, args.frames, args.audio, args.captions)
