"""
Simple MIDI to Audio Converter (Pure Python)
Uses basic waveform synthesis - no external audio libraries needed
"""

import numpy as np
from scipy.io import wavfile
import mido
import os


def note_to_freq(midi_note):
    """Convert MIDI note number to frequency in Hz"""
    return 440.0 * (2.0 ** ((midi_note - 69) / 12.0))


def generate_sine_wave(frequency, duration, sample_rate=44100, amplitude=0.3):
    """Generate a sine wave"""
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    wave = amplitude * np.sin(2 * np.pi * frequency * t)
    return wave


def generate_note(midi_note, duration, sample_rate=44100):
    """Generate a simple synthesized note with ADSR envelope"""
    frequency = note_to_freq(midi_note)
    
    # Generate sine wave
    wave = generate_sine_wave(frequency, duration, sample_rate)
    
    # Add simple ADSR envelope
    attack = int(0.01 * sample_rate)  # 10ms attack
    decay = int(0.1 * sample_rate)     # 100ms decay
    sustain_level = 0.7
    release = int(0.1 * sample_rate)    # 100ms release
    
    envelope = np.ones_like(wave)
    
    # Attack
    if len(wave) > attack:
        envelope[:attack] = np.linspace(0, 1, attack)
    
    # Decay
    if len(wave) > attack + decay:
        envelope[attack:attack+decay] = np.linspace(1, sustain_level, decay)
    
    # Sustain
    if len(wave) > attack + decay:
        envelope[attack+decay:-release] = sustain_level
    
    # Release
    if len(wave) > release:
        envelope[-release:] = np.linspace(sustain_level, 0, release)
    
    return wave * envelope


def midi_to_audio_simple(midi_path, output_path=None, sample_rate=44100):
    """
    Convert MIDI to audio using simple synthesis
    
    Args:
        midi_path: Path to MIDI file
        output_path: Output WAV file path
        sample_rate: Sample rate in Hz
    
    Returns:
        Path to output file
    """
    if output_path is None:
        output_path = midi_path.replace('.mid', '.wav').replace('.midi', '.wav')
    
    print(f"🎵 Converting MIDI to audio (simple synthesis)...")
    print(f"   Input: {midi_path}")
    
    try:
        # Load MIDI file
        mid = mido.MidiFile(midi_path)
        
        # Get tempo (default 120 BPM if not specified)
        tempo = 500000  # microseconds per beat (120 BPM)
        for track in mid.tracks:
            for msg in track:
                if msg.type == 'set_tempo':
                    tempo = msg.tempo
                    break
        
        # Calculate seconds per tick
        ticks_per_beat = mid.ticks_per_beat
        seconds_per_tick = (tempo / 1000000) / ticks_per_beat
        
        # Track active notes
        active_notes = {}
        note_events = []
        current_time = 0
        
        # Parse all note events
        for track in mid.tracks:
            time = 0
            for msg in track:
                time += msg.time * seconds_per_tick
                
                if msg.type == 'note_on' and msg.velocity > 0:
                    active_notes[msg.note] = time
                elif msg.type == 'note_off' or (msg.type == 'note_on' and msg.velocity == 0):
                    if msg.note in active_notes:
                        start_time = active_notes[msg.note]
                        duration = time - start_time
                        note_events.append((msg.note, start_time, duration, msg.velocity if hasattr(msg, 'velocity') else 64))
                        del active_notes[msg.note]
        
        if not note_events:
            print("   ⚠️  No notes found in MIDI file")
            return None
        
        # Calculate total duration
        total_duration = max(start + dur for _, start, dur, _ in note_events)
        total_samples = int(total_duration * sample_rate)
        
        print(f"   Duration: {total_duration:.2f} seconds")
        print(f"   Notes: {len(note_events)}")
        print(f"   Synthesizing...")
        
        # Create audio buffer
        audio = np.zeros(total_samples)
        
        # Render each note
        for note_num, start_time, duration, velocity in note_events:
            # Generate note
            note_wave = generate_note(note_num, duration, sample_rate)
            
            # Scale by velocity
            note_wave = note_wave * (velocity / 127.0)
            
            # Add to buffer
            start_sample = int(start_time * sample_rate)
            end_sample = start_sample + len(note_wave)
            
            if end_sample <= total_samples:
                audio[start_sample:end_sample] += note_wave
            else:
                # Trim if necessary
                audio[start_sample:] += note_wave[:total_samples-start_sample]
        
        # Normalize
        max_val = np.max(np.abs(audio))
        if max_val > 0:
            audio = audio / max_val * 0.8  # Leave some headroom
        
        # Convert to 16-bit PCM
        audio_int = (audio * 32767).astype(np.int16)
        
        # Save
        wavfile.write(output_path, sample_rate, audio_int)
        
        file_size = os.path.getsize(output_path)
        print(f"   ✓ Audio saved: {output_path}")
        print(f"   ✓ File size: {file_size / 1024:.1f} KB")
        
        return output_path
        
    except Exception as e:
        print(f"   ❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return None


if __name__ == '__main__':
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python simple_midi_to_audio.py <input.mid> [output.wav]")
    else:
        input_file = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else None
        midi_to_audio_simple(input_file, output_file)