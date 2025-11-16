"""
Simple MIDI to Audio Converter
Converts MIDI files to WAV using pretty_midi's built-in synthesis
"""

import pretty_midi
import numpy as np
from scipy.io import wavfile
import os


def midi_to_audio(midi_path: str, output_path: str = None, sample_rate: int = 44100):
    """
    Convert MIDI file to audio (WAV format)
    
    Args:
        midi_path: Path to input MIDI file
        output_path: Path for output audio file (default: same name with .wav extension)
        sample_rate: Audio sample rate in Hz (default: 44100)
    
    Returns:
        Path to the created audio file
    """
    if output_path is None:
        output_path = midi_path.replace('.mid', '.wav').replace('.midi', '.wav')
    
    try:
        print(f"🎵 Converting MIDI to audio...")
        print(f"   Input: {midi_path}")
        
        # Load MIDI file
        midi_data = pretty_midi.PrettyMIDI(midi_path)
        
        # Synthesize audio
        print(f"   Synthesizing audio...")
        audio_data = midi_data.fluidsynth(fs=sample_rate)
        
        # Normalize audio to prevent clipping
        audio_data = audio_data / np.max(np.abs(audio_data))
        
        # Convert to 16-bit PCM
        audio_data = (audio_data * 32767).astype(np.int16)
        
        # Save as WAV
        wavfile.write(output_path, sample_rate, audio_data)
        
        file_size = os.path.getsize(output_path)
        duration = len(audio_data) / sample_rate
        
        print(f"   ✓ Audio saved to: {output_path}")
        print(f"   ✓ Duration: {duration:.2f} seconds")
        print(f"   ✓ File size: {file_size / 1024:.1f} KB")
        
        return output_path
        
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return None


def batch_convert(directory: str = '.', output_dir: str = None):
    """
    Convert all MIDI files in a directory to audio
    
    Args:
        directory: Directory containing MIDI files
        output_dir: Directory for output files (default: same as input)
    """
    import glob
    
    if output_dir is None:
        output_dir = directory
    
    os.makedirs(output_dir, exist_ok=True)
    
    midi_files = glob.glob(os.path.join(directory, '*.mid')) + \
                 glob.glob(os.path.join(directory, '*.midi'))
    
    if not midi_files:
        print(f"No MIDI files found in {directory}")
        return
    
    print(f"\n🎼 Found {len(midi_files)} MIDI files")
    print(f"Converting to audio...\n")
    
    converted = 0
    for midi_file in midi_files:
        basename = os.path.basename(midi_file)
        output_name = basename.replace('.mid', '.wav').replace('.midi', '.wav')
        output_path = os.path.join(output_dir, output_name)
        
        print(f"[{converted + 1}/{len(midi_files)}] {basename}")
        
        result = midi_to_audio(midi_file, output_path)
        if result:
            converted += 1
        print()
    
    print(f"✓ Converted {converted}/{len(midi_files)} files successfully!")


if __name__ == '__main__':
    import sys
    
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python midi_to_audio.py <input.mid> [output.wav]")
        print("  python midi_to_audio.py --batch [directory]")
    elif sys.argv[1] == '--batch':
        directory = sys.argv[2] if len(sys.argv) > 2 else '.'
        batch_convert(directory)
    else:
        input_file = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else None
        midi_to_audio(input_file, output_file)