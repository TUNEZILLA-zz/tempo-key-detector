#!/usr/bin/env python3
"""
Tempo & Key Detector
--------------------
Usage:
    python tempo_key_detector.py /path/to/audio.(wav|mp3|m4a|flac|ogg)

Outputs:
    - Estimated tempo (BPM)
    - Estimated musical key (e.g., C# minor)
    - Console summary
"""

import sys
import os
import json
import math

def _safe_import_librosa():
    try:
        import librosa
        import numpy as np
        return librosa, np, None
    except Exception as e:
        return None, None, e

def _hz_to_pitch_class(hz):
    if hz <= 0:
        return None
    midi = 69 + 12 * math.log(hz / 440.0, 2)
    return int(round(midi)) % 12

def _key_name(pc, is_minor):
    names = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
    return f"{names[pc]}{' minor' if is_minor else ' major'}"

def _estimate_key_from_chroma(chroma, np):
    chroma = chroma / (np.max(chroma) + 1e-9)
    major_profile = np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88])
    minor_profile = np.array([6.33,2.68,3.52,5.38,2.60,3.53,2.54,4.75,3.98,2.69,3.34,3.17])
    scores = []
    for shift in range(12):
        rot_major = np.roll(major_profile, shift)
        rot_minor = np.roll(minor_profile, shift)
        s_major = float(np.dot(chroma, rot_major))
        s_minor = float(np.dot(chroma, rot_minor))
        scores.append((s_major, False, shift))
        scores.append((s_minor, True, shift))
    best = max(scores, key=lambda x: x[0])
    key_pc = best[2]
    is_minor = best[1]
    confidence = best[0] / (sum(chroma) + 1e-9)
    return key_pc, is_minor, float(confidence)

def analyze_audio(path):
    librosa, np, err = _safe_import_librosa()
    if librosa is None:
        raise RuntimeError(
            "This script requires 'librosa' and 'numpy'.\n"
            "Install with:  pip install librosa numpy\n"
            "Then run again: python tempo_key_detector.py your_audio_file.wav"
        )
    if not os.path.isfile(path):
        raise FileNotFoundError(f"File not found: {path}")

    y, sr = librosa.load(path, sr=None, mono=True)

    # Tempo
    tempo, beat_frames = librosa.beat.beat_track(y=y, sr=sr, trim=False)
    tempo = float(tempo)

    # Key via chroma profiles
    chroma = librosa.feature.chroma_cqt(y=y, sr=sr)
    chroma_mean = chroma.mean(axis=1)
    key_pc, is_minor, key_conf = _estimate_key_from_chroma(chroma_mean, np)

    result = {
        "file": os.path.basename(path),
        "tempo_bpm": round(tempo, 2),
        "key": _key_name(key_pc, is_minor),
        "key_pitch_class": int(key_pc),
        "mode": "minor" if is_minor else "major",
        "key_confidence": round(key_conf, 3),
        "duration_sec": round(librosa.get_duration(y=y, sr=sr), 2),
        "sr": int(sr),
        "num_beats": int(len(beat_frames))
    }
    return result

def main():
    if len(sys.argv) < 2:
        print("Usage: python tempo_key_detector.py /path/to/audio")
        sys.exit(1)

    path = sys.argv[1]
    try:
        result = analyze_audio(path)
    except Exception as e:
        print(f"[Error] {e}")
        sys.exit(2)

    print("=== Tempo & Key Detection ===")
    print(f"File:          {result['file']}")
    print(f"Duration:      {result['duration_sec']} s  @ {result['sr']} Hz")
    print(f"Tempo (BPM):   {result['tempo_bpm']}")
    print(f"Key:           {result['key']}  (confidence: {result['key_confidence']})")
    print(f"Beats found:   {result['num_beats']}")

    out_json = os.path.splitext(path)[0] + "_analysis.json"
    with open(out_json, "w") as f:
        json.dump(result, f, indent=2)
    print(f"\nSaved JSON: {out_json}")

if __name__ == "__main__":
    main()