#!/usr/bin/env python3
"""Ava's LOCKED voice: "F Sunny" (chosen 7 Dec 2026).
Recipe: Kokoro v1.0 (kokoro-onnx), voice blend af_heart 0.55 + af_bella 0.30 + af_sky 0.15,
spoken phrase by phrase with natural pauses, then pitch +1.5 %, warm EQ, light room echo,
gentle compression, faint outdoor noise floor, loudness -16 LUFS.

Setup (once per session):
  pip install --break-system-packages kokoro-onnx soundfile
  curl -sL -o kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
  curl -sL -o voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin

Usage:
  python3 ava_voice.py out.wav "Hi!|1.0|0.25" "Okay so...|0.95|0.35" "Stay sunny.|0.88|0.2"
  Each argument is  text|speed|pause_after_seconds  (speed 0.85-1.1; pause 0.1-0.5).
  Optional:  --fit SECONDS   time-stretch the result to exactly this length (for replacing
  Gemini's voice inside a clip while keeping lip timing as close as possible).
"""
import sys, subprocess, tempfile, os
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

MODEL, VOICES = 'kokoro-v1.0.onnx', 'voices-v1.0.bin'
BLEND = {'af_heart': 0.55, 'af_bella': 0.30, 'af_sky': 0.15}
POST = ("asetrate=24000*1.015,aresample=24000,equalizer=f=180:t=q:w=1:g=2,"
        "equalizer=f=3500:t=q:w=1.2:g=1.5,highshelf=f=9000:g=2,aecho=0.8:0.5:35:0.12,"
        "acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120")

def main():
    args = sys.argv[1:]
    fit = None
    if '--fit' in args:
        i = args.index('--fit'); fit = float(args[i + 1]); del args[i:i + 2]
    out, phrases = args[0], args[1:]
    k = Kokoro(MODEL, VOICES)
    voice = sum(k.get_voice_style(v) * w for v, w in BLEND.items())
    parts, sr = [], 24000
    for p in phrases:
        text, speed, pause = (p.split('|') + ['1.0', '0.25'])[:3]
        s, sr = k.create(text, voice=voice, speed=float(speed), lang='en-us')
        parts += [s, np.zeros(int(sr * float(pause)))]
    raw = os.path.join(tempfile.mkdtemp(), 'raw.wav'); sf.write(raw, np.concatenate(parts), sr)
    chain = POST
    if fit:
        cur = sum(len(x) for x in parts) / sr / 1.015
        tempo = max(0.5, min(2.0, cur / fit))
        chain += f",atempo={tempo:.4f}"
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-f', 'lavfi', '-i', 'anoisesrc=color=pink:amplitude=0.004:r=24000',
                    '-filter_complex', f'[0:a]{chain}[v];[v][1:a]amix=inputs=2:duration=first:weights=1 0.6,loudnorm=I=-16[o]',
                    '-map', '[o]', out], check=True)
    print('OK', out)

if __name__ == '__main__':
    main()
