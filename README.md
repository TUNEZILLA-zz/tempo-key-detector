# Tempo & Key Detector

A Python tool that analyzes audio files to detect tempo (BPM) and musical key.

## Features

- **Tempo Detection**: Estimates the beats per minute (BPM) of audio files
- **Key Detection**: Identifies the musical key (e.g., C major, A minor)
- **Multiple Formats**: Supports WAV, MP3, M4A, FLAC, OGG files
- **JSON Output**: Saves detailed analysis results to JSON files

## Setup

1. **Activate the virtual environment:**
   ```bash
   source tempo_env/bin/activate
   ```

2. **Install dependencies (if not already installed):**
   ```bash
   pip install librosa numpy
   ```

## Usage

### Basic Usage
```bash
python tempo_key_detector.py /path/to/your/audio/file.wav
```

### Examples
```bash
# Analyze a metronome file
python tempo_key_detector.py metronome_120bpm.wav

# Analyze a melody
python tempo_key_detector.py c_major_scale.wav

# Analyze any audio file
python tempo_key_detector.py your_music.mp3
```

## Output

The tool provides:
- **Console output** with key information
- **JSON file** with detailed analysis results

### Sample Output
```
=== Tempo & Key Detection ===
File:          metronome_120bpm.wav
Duration:      4.0 s  @ 44100 Hz
Tempo (BPM):   120.19
Key:           C# minor  (confidence: 3.798)
Beats found:   9

Saved JSON: metronome_120bpm_analysis.json
```

## Test Files

The `create_test_audio.py` script generates test files:
- `metronome_120bpm.wav` - A 120 BPM metronome
- `c_major_scale.wav` - A C major scale melody

To create test files:
```bash
python create_test_audio.py
```

## How It Works

1. **Tempo Detection**: Uses librosa's beat tracking algorithm to find rhythmic patterns
2. **Key Detection**: Analyzes chroma features and compares against major/minor key profiles
3. **Confidence Scoring**: Provides confidence levels for key detection accuracy

## Supported Audio Formats

- WAV
- MP3
- M4A
- FLAC
- OGG

## Troubleshooting

- **"File not found"**: Make sure the audio file path is correct
- **"Module not found"**: Activate the virtual environment and install dependencies
- **Low confidence scores**: The audio may not have a clear key or tempo

## Files in This Project

- `tempo_key_detector.py` - Main analysis script
- `create_test_audio.py` - Test file generator
- `tempo_env/` - Virtual environment with dependencies
- `README.md` - This documentation
