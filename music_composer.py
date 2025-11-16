"""
AI Music Composer - Analyze and generate music using Claude
"""

import music21
from music21 import stream, note, chord, tempo, meter, key
import mido
from mido import MidiFile, MidiTrack, Message
import pretty_midi
import numpy as np
from collections import defaultdict, Counter
import random
from typing import List, Dict, Tuple, Optional
import json
import os
import subprocess


class MusicComposer:
    """Analyze music files and generate new compositions"""
    
    def __init__(self):
        self.analyzed_patterns = {}
        self.key_signature = None
        self.time_signature = None
        self.tempo_bpm = 120
        
    def analyze_midi(self, filepath: str) -> Dict:
        """
        Analyze a MIDI file and extract musical patterns
        """
        print(f"Analyzing {filepath}...")
        
        # Parse with music21
        score = music21.converter.parse(filepath)
        
        # Extract key signature
        keys = score.flatten().getElementsByClass(key.Key)
        self.key_signature = keys[0] if keys else key.Key('C')
        
        # Extract time signature
        time_sigs = score.flatten().getElementsByClass(meter.TimeSignature)
        self.time_signature = time_sigs[0] if time_sigs else meter.TimeSignature('4/4')
        
        # Extract tempo
        tempos = score.flatten().getElementsByClass(tempo.MetronomeMark)
        self.tempo_bpm = tempos[0].number if tempos else 120
        
        # Analyze melodic patterns
        notes_list = []
        intervals = []
        rhythms = []
        
        for element in score.flatten().notesAndRests:
            if isinstance(element, note.Note):
                notes_list.append(element.pitch.midi)
                rhythms.append(element.quarterLength)
            elif isinstance(element, chord.Chord):
                # Take the highest note of chord
                notes_list.append(element.pitches[-1].midi)
                rhythms.append(element.quarterLength)
        
        # Calculate intervals
        for i in range(len(notes_list) - 1):
            intervals.append(notes_list[i + 1] - notes_list[i])
        
        # Analyze patterns
        self.analyzed_patterns = {
            'notes': notes_list,
            'intervals': intervals,
            'rhythms': rhythms,
            'note_distribution': Counter(notes_list),
            'interval_distribution': Counter(intervals),
            'rhythm_distribution': Counter(rhythms),
            'key': str(self.key_signature),
            'time_signature': str(self.time_signature),
            'tempo': self.tempo_bpm,
            'note_range': (min(notes_list), max(notes_list)) if notes_list else (60, 72)
        }
        
        print(f"✓ Analyzed {len(notes_list)} notes")
        print(f"✓ Key: {self.key_signature}")
        print(f"✓ Time Signature: {self.time_signature}")
        print(f"✓ Tempo: {self.tempo_bpm} BPM")
        print(f"✓ Note range: {self.analyzed_patterns['note_range']}")
        
        return self.analyzed_patterns
    
    def generate_melody(self, num_notes: int = 32, seed_pattern: Optional[List[int]] = None) -> List[Tuple[int, float]]:
        """
        Generate a new melody based on analyzed patterns
        Returns list of (midi_note, duration) tuples
        """
        if not self.analyzed_patterns:
            # Use default patterns if no analysis
            intervals = [-2, -1, 0, 1, 2, 3, 4, 5]
            rhythms = [0.5, 1.0, 1.5, 2.0]
            start_note = 60
        else:
            intervals = list(self.analyzed_patterns['interval_distribution'].keys())
            rhythms = list(self.analyzed_patterns['rhythm_distribution'].keys())
            note_range = self.analyzed_patterns['note_range']
            start_note = random.randint(note_range[0], note_range[1])
        
        melody = []
        
        # Use seed pattern if provided
        if seed_pattern:
            current_note = seed_pattern[0]
            for midi_note in seed_pattern:
                rhythm = random.choice(rhythms)
                melody.append((midi_note, rhythm))
                current_note = midi_note
        else:
            current_note = start_note
        
        # Generate remaining notes
        while len(melody) < num_notes:
            # Choose interval based on learned distribution
            if self.analyzed_patterns:
                interval = random.choices(
                    intervals,
                    weights=[self.analyzed_patterns['interval_distribution'][i] for i in intervals]
                )[0]
            else:
                interval = random.choice(intervals)
            
            # Apply interval
            next_note = current_note + interval
            
            # Keep within reasonable range
            if self.analyzed_patterns:
                note_range = self.analyzed_patterns['note_range']
                next_note = max(note_range[0], min(note_range[1], next_note))
            else:
                next_note = max(48, min(84, next_note))
            
            # Choose rhythm
            if self.analyzed_patterns:
                rhythm = random.choices(
                    rhythms,
                    weights=[self.analyzed_patterns['rhythm_distribution'][r] for r in rhythms]
                )[0]
            else:
                rhythm = random.choice(rhythms)
            
            melody.append((next_note, rhythm))
            current_note = next_note
        
        return melody
    
    def create_harmony(self, melody: List[Tuple[int, float]], style: str = 'triads') -> List[List[int]]:
        """
        Generate harmony for a melody
        """
        harmony = []
        
        # Get scale notes based on key
        if self.key_signature:
            scale_notes = [p.midi for p in self.key_signature.pitches]
        else:
            # Default C major scale
            scale_notes = [60, 62, 64, 65, 67, 69, 71, 72]
        
        for midi_note, duration in melody:
            # Find closest scale degree
            scale_degree = min(range(len(scale_notes)), 
                             key=lambda i: abs(scale_notes[i] - (midi_note % 12 + 60)))
            
            if style == 'triads':
                # Build triad (root, third, fifth)
                root = scale_notes[scale_degree % len(scale_notes)]
                third = scale_notes[(scale_degree + 2) % len(scale_notes)]
                fifth = scale_notes[(scale_degree + 4) % len(scale_notes)]
                
                # Transpose to appropriate octave
                chord_notes = [root - 12, third - 12, fifth - 12]
            elif style == 'seventh':
                # Build seventh chord
                root = scale_notes[scale_degree % len(scale_notes)]
                third = scale_notes[(scale_degree + 2) % len(scale_notes)]
                fifth = scale_notes[(scale_degree + 4) % len(scale_notes)]
                seventh = scale_notes[(scale_degree + 6) % len(scale_notes)]
                
                chord_notes = [root - 12, third - 12, fifth - 12, seventh - 12]
            else:
                chord_notes = [midi_note - 12]
            
            harmony.append(chord_notes)
        
        return harmony
    
    def to_music21_stream(self, melody: List[Tuple[int, float]], 
                         harmony: Optional[List[List[int]]] = None) -> stream.Score:
        """
        Convert melody and harmony to music21 stream
        """
        score = stream.Score()
        
        # Add metadata
        if self.key_signature:
            score.insert(0, self.key_signature)
        if self.time_signature:
            score.insert(0, self.time_signature)
        if self.tempo_bpm:
            score.insert(0, tempo.MetronomeMark(number=self.tempo_bpm))
        
        # Create melody part
        melody_part = stream.Part()
        melody_part.id = 'Melody'
        
        for midi_note, duration in melody:
            n = note.Note(midi_note)
            n.quarterLength = duration
            melody_part.append(n)
        
        score.append(melody_part)
        
        # Create harmony part if provided
        if harmony:
            harmony_part = stream.Part()
            harmony_part.id = 'Harmony'
            
            for i, chord_notes in enumerate(harmony):
                duration = melody[i][1]
                c = chord.Chord(chord_notes)
                c.quarterLength = duration
                harmony_part.append(c)
            
            score.append(harmony_part)
        
        return score
    
    def export_midi(self, melody: List[Tuple[int, float]], 
                   harmony: Optional[List[List[int]]] = None,
                   output_path: str = 'output.mid'):
        """
        Export melody and harmony to MIDI file
        """
        score = self.to_music21_stream(melody, harmony)
        score.write('midi', fp=output_path)
        print(f"✓ Saved MIDI to {output_path}")
        return output_path
    
    def export_musicxml(self, melody: List[Tuple[int, float]], 
                       harmony: Optional[List[List[int]]] = None,
                       output_path: str = 'output.musicxml'):
        """
        Export to MusicXML for notation software
        """
        score = self.to_music21_stream(melody, harmony)
        score.write('musicxml', fp=output_path)
        print(f"✓ Saved MusicXML to {output_path}")
        return output_path
    
    def generate_variation(self, melody: List[Tuple[int, float]], 
                          variation_type: str = 'rhythmic') -> List[Tuple[int, float]]:
        """
        Generate a variation of an existing melody
        """
        variation = []
        
        if variation_type == 'rhythmic':
            # Keep notes, vary rhythm
            rhythms = list(self.analyzed_patterns.get('rhythm_distribution', {0.5: 1, 1.0: 2, 2.0: 1}).keys())
            for midi_note, _ in melody:
                new_rhythm = random.choice(rhythms)
                variation.append((midi_note, new_rhythm))
        
        elif variation_type == 'melodic':
            # Vary notes, keep rhythm
            for midi_note, duration in melody:
                # Transpose or modify note
                modification = random.choice([-2, -1, 0, 0, 0, 1, 2])  # Bias toward keeping same
                new_note = midi_note + modification
                variation.append((new_note, duration))
        
        elif variation_type == 'ornamental':
            # Add ornaments and passing tones
            for i, (midi_note, duration) in enumerate(melody):
                if duration >= 2.0 and random.random() > 0.5:
                    # Split long notes into ornamental figures
                    variation.append((midi_note, duration / 2))
                    variation.append((midi_note + 2, duration / 4))
                    variation.append((midi_note, duration / 4))
                else:
                    variation.append((midi_note, duration))
        
        elif variation_type == 'inversion':
            # Melodic inversion
            if melody:
                pivot = melody[0][0]
                for midi_note, duration in melody:
                    interval = midi_note - pivot
                    inverted_note = pivot - interval
                    variation.append((inverted_note, duration))
        
        return variation
    
    def save_analysis(self, filepath: str = 'analysis.json'):
        """Save analysis to JSON file"""
        # Convert Counter objects to dict for JSON serialization
        analysis_copy = self.analyzed_patterns.copy()
        for key in ['note_distribution', 'interval_distribution', 'rhythm_distribution']:
            if key in analysis_copy:
                analysis_copy[key] = dict(analysis_copy[key])
        
        with open(filepath, 'w') as f:
            json.dump(analysis_copy, f, indent=2)
        print(f"✓ Analysis saved to {filepath}")
    
    def export_audio(self, melody: List[Tuple[int, float]], 
                     harmony: Optional[List[List[int]]] = None,
                     output_path: str = 'output.wav'):
        """
        Export melody and harmony to audio file (WAV format)
        Uses simple synthesis - works without external audio tools
        
        Args:
            melody: List of (midi_note, duration) tuples
            harmony: Optional list of chord notes
            output_path: Output file path (.wav extension recommended)
        
        Returns:
            Path to created audio file
        """
        # First export to MIDI
        midi_path = output_path.replace('.wav', '.mid').replace('.mp3', '.mid')
        self.export_midi(melody, harmony, midi_path)
        
        try:
            # Import the simple converter
            from simple_midi_to_audio import midi_to_audio_simple
            
            # Convert MIDI to audio
            result = midi_to_audio_simple(midi_path, output_path)
            
            if result:
                print(f"✓ Audio file ready: {output_path}")
                return result
            else:
                print(f"⚠️ Audio conversion failed. MIDI file available: {midi_path}")
                return midi_path
                
        except ImportError:
            print(f"⚠️ Audio converter not found. MIDI file saved: {midi_path}")
            print(f"💡 To convert: python simple_midi_to_audio.py {midi_path}")
            return midi_path
        except Exception as e:
            print(f"❌ Error creating audio: {e}")
            print(f"💡 MIDI file saved: {midi_path}")
            return midi_path


def create_simple_midi(output_path: str = 'simple_melody.mid'):
    """Create a simple example MIDI file"""
    mid = MidiFile()
    track = MidiTrack()
    mid.tracks.append(track)
    
    # C major scale up and down
    notes = [60, 62, 64, 65, 67, 69, 71, 72, 71, 69, 67, 65, 64, 62, 60]
    
    track.append(Message('program_change', program=0, time=0))
    
    for i, note_num in enumerate(notes):
        track.append(Message('note_on', note=note_num, velocity=64, time=0 if i == 0 else 480))
        track.append(Message('note_off', note=note_num, velocity=64, time=480))
    
    mid.save(output_path)
    print(f"✓ Created sample MIDI: {output_path}")
    return output_path


if __name__ == '__main__':
    # Demo: Create a simple melody
    composer = MusicComposer()
    
    # Generate a melody
    melody = composer.generate_melody(num_notes=16)
    
    # Create harmony
    harmony = composer.create_harmony(melody, style='triads')
    
    # Export to MIDI
    composer.export_midi(melody, harmony, 'demo_composition.mid')
    
    print("\n✓ Music composition complete!")