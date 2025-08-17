#!/usr/bin/env python3
"""
Simple script to create test audio files for the tempo analyzer
"""

import numpy as np
import soundfile as sf

def create_metronome():
    """Create a simple metronome at 120 BPM"""
    sr = 44100
    duration = 4
    bpm = 120
    beat_interval = 60 / bpm
    samples_per_beat = int(sr * beat_interval)
    
    audio = np.zeros(sr * duration)
    
    # Add clicks on each beat
    for i in range(0, len(audio), samples_per_beat):
        if i < len(audio):
            # Create a click sound
            click_duration = min(1000, len(audio) - i)
            click = np.sin(2 * np.pi * 1000 * np.linspace(0, 0.1, click_duration)) * 0.5
            audio[i:i+click_duration] = click
    
    sf.write('metronome_120bpm.wav', audio, sr)
    print("Created metronome_120bpm.wav - 4-second metronome at 120 BPM")

def create_melody():
    """Create a simple melody in C major"""
    sr = 44100
    duration = 6
    
    # C major scale frequencies (C, D, E, F, G, A, B, C)
    frequencies = [261.63, 293.66, 329.63, 349.23, 392.00, 440.00, 493.88, 523.25]
    
    audio = np.array([])
    note_duration = duration / len(frequencies)
    samples_per_note = int(sr * note_duration)
    
    for freq in frequencies:
        t = np.linspace(0, note_duration, samples_per_note)
        note = np.sin(2 * np.pi * freq * t) * 0.3
        # Add fade in/out to avoid clicks
        fade_samples = int(0.1 * sr)
        note[:fade_samples] *= np.linspace(0, 1, fade_samples)
        note[-fade_samples:] *= np.linspace(1, 0, fade_samples)
        audio = np.concatenate([audio, note])
    
    sf.write('c_major_scale.wav', audio, sr)
    print("Created c_major_scale.wav - C major scale melody")

if __name__ == "__main__":
    create_metronome()
    create_melody()
    print("\nTest files created! You can now run:")
    print("python tempo_key_detector.py metronome_120bpm.wav")
    print("python tempo_key_detector.py c_major_scale.wav")
