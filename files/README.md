# 🎵 AI Music Composer

A sophisticated music composition system powered by Claude AI that can analyze existing MIDI files, learn musical patterns, and generate new compositions with harmonies and variations.

## ✨ Features

### 🔍 Music Analysis
- **MIDI File Analysis**: Extract musical patterns, key signatures, tempo, and time signatures
- **Pattern Recognition**: Analyze note distributions, intervals, and rhythmic patterns
- **Statistical Insights**: View comprehensive statistics about your music

### 🎼 Music Generation
- **Melody Generation**: Create new melodies based on learned patterns
- **Harmonic Support**: Add triads or seventh chord progressions
- **Style Transfer**: Generate music in the style of analyzed pieces
- **Multiple Variations**: Create rhythmic, melodic, ornamental, or inverted variations

### 💾 Export Options
- **MIDI Export**: Compatible with all DAWs (Ableton, FL Studio, Logic Pro, etc.)
- **MusicXML Export**: Open in notation software (MuseScore, Finale, Sibelius)
- **JSON Analysis**: Save and share analytical data

### 🖥️ Multiple Interfaces
- **CLI**: Command-line interface for quick tasks
- **Web UI**: Beautiful Streamlit interface with visualizations
- **Python API**: Use as a library in your own projects

## 🚀 Quick Start

### Installation

1. **Install Dependencies**:
```bash
pip install music21 mido pretty_midi numpy scipy matplotlib streamlit plotly --break-system-packages
```

2. **Navigate to Project**:
```bash
cd /home/claude/music-composer
```

### Usage Options

#### Option 1: Web Interface (Recommended)
```bash
streamlit run app.py
```

Then open your browser to the displayed URL (usually `http://localhost:8501`)

#### Option 2: Command Line Interface
```bash
python music_composer_cli.py
```

#### Option 3: Python API
```python
from music_composer import MusicComposer

# Create composer
composer = MusicComposer()

# Analyze a MIDI file
patterns = composer.analyze_midi('your_song.mid')

# Generate new melody based on patterns
melody = composer.generate_melody(num_notes=32)

# Add harmony
harmony = composer.create_harmony(melody, style='triads')

# Export
composer.export_midi(melody, harmony, 'output.mid')
```

## 📖 Detailed Usage Guide

### 1. Analyzing Music

**Web Interface:**
1. Go to "Analyze MIDI" mode
2. Upload a MIDI file
3. Click "Analyze"
4. View musical properties and visualizations

**CLI:**
```bash
python music_composer_cli.py
# Select option [1] Analyze MIDI file
```

**Python:**
```python
composer = MusicComposer()
patterns = composer.analyze_midi('song.mid')

print(f"Key: {patterns['key']}")
print(f"Tempo: {patterns['tempo']} BPM")
print(f"Note range: {patterns['note_range']}")
```

### 2. Generating Music

**Generate a Simple Melody:**
```python
# Without prior analysis (uses defaults)
melody = composer.generate_melody(num_notes=16)

# With prior analysis (learns from analyzed music)
composer.analyze_midi('training_song.mid')
melody = composer.generate_melody(num_notes=32)
```

**Add Harmony:**
```python
# Triads (3-note chords)
harmony = composer.create_harmony(melody, style='triads')

# Seventh chords (4-note chords)
harmony = composer.create_harmony(melody, style='seventh')
```

**Export:**
```python
# Export to MIDI
composer.export_midi(melody, harmony, 'my_composition.mid')

# Export to MusicXML (for notation software)
composer.export_musicxml(melody, harmony, 'my_composition.musicxml')
```

### 3. Creating Variations

**Rhythmic Variation** (keep notes, change timing):
```python
variation = composer.generate_variation(melody, variation_type='rhythmic')
```

**Melodic Variation** (change notes, keep rhythm):
```python
variation = composer.generate_variation(melody, variation_type='melodic')
```

**Ornamental Variation** (add decorations):
```python
variation = composer.generate_variation(melody, variation_type='ornamental')
```

**Inversion** (flip the melody):
```python
variation = composer.generate_variation(melody, variation_type='inversion')
```

## 🎹 Example Workflow

### Workflow 1: Learn from Existing Music
```python
from music_composer import MusicComposer

composer = MusicComposer()

# Step 1: Analyze your favorite song
composer.analyze_midi('favorite_song.mid')

# Step 2: Generate similar melody
melody = composer.generate_melody(num_notes=32)

# Step 3: Add harmony
harmony = composer.create_harmony(melody, style='triads')

# Step 4: Create variations
var1 = composer.generate_variation(melody, 'rhythmic')
var2 = composer.generate_variation(melody, 'melodic')

# Step 5: Export all versions
composer.export_midi(melody, harmony, 'original.mid')
composer.export_midi(var1, harmony, 'variation1.mid')
composer.export_midi(var2, harmony, 'variation2.mid')
```

### Workflow 2: Generate from Scratch
```python
from music_composer import MusicComposer

composer = MusicComposer()

# Generate without analysis (uses defaults)
melody = composer.generate_melody(num_notes=24)
harmony = composer.create_harmony(melody, style='seventh')

# Export
composer.export_midi(melody, harmony, 'new_composition.mid')
```

### Workflow 3: Analyze Multiple Songs
```python
from music_composer import MusicComposer

composer = MusicComposer()

# Analyze multiple songs to learn broader patterns
songs = ['song1.mid', 'song2.mid', 'song3.mid']

all_patterns = []
for song in songs:
    patterns = composer.analyze_midi(song)
    all_patterns.append(patterns)

# Generate based on learned patterns
melody = composer.generate_melody(num_notes=48)
harmony = composer.create_harmony(melody)

composer.export_midi(melody, harmony, 'fusion.mid')
```

## 🎨 Advanced Features

### Custom Melody Generation
```python
# Generate with specific seed pattern
seed = [60, 62, 64, 65, 67]  # C major scale start
melody = composer.generate_melody(num_notes=32, seed_pattern=seed)
```

### Analysis Export
```python
# Save analysis for later use
composer.analyze_midi('song.mid')
composer.save_analysis('song_analysis.json')

# Load and use later
import json
with open('song_analysis.json', 'r') as f:
    patterns = json.load(f)
```

### Creating Training Data
```python
# Create a sample MIDI for testing
from music_composer import create_simple_midi
create_simple_midi('sample.mid')
```

## 📊 Understanding the Analysis

### Key Metrics

**Note Distribution**: Shows which notes appear most frequently
- Useful for understanding the tonal center
- Helps identify common melodic patterns

**Interval Distribution**: Shows common melodic movements
- Positive = upward movement
- Negative = downward movement
- Zero = repeated note

**Rhythm Distribution**: Shows note durations
- Values are in quarter notes
- 1.0 = quarter note
- 2.0 = half note
- 0.5 = eighth note

### Musical Properties

**Key Signature**: The tonal center of the piece
- Example: "C major", "A minor", "F# major"

**Time Signature**: The rhythmic meter
- Example: "4/4", "3/4", "6/8"

**Tempo**: Speed in beats per minute
- Example: 120 BPM (moderate), 180 BPM (fast)

## 🎯 Tips for Best Results

### For Analysis
1. **Use quality MIDI files**: Clean, well-quantized MIDI gives better results
2. **Similar styles**: Analyze music similar to what you want to generate
3. **Multiple files**: Analyze several pieces to learn broader patterns

### For Generation
1. **Start with analysis**: Generated music is better when based on analyzed patterns
2. **Adjust length**: Start with 16-32 notes, adjust as needed
3. **Experiment with harmony**: Try both triads and seventh chords

### For Variations
1. **Chain variations**: Create variations of variations for evolution
2. **Mix types**: Combine different variation types
3. **Export iterations**: Save each version to compare

## 🔧 Technical Details

### Supported File Formats

**Input:**
- MIDI (.mid, .midi)
- MusicXML (.musicxml, .xml)

**Output:**
- MIDI (.mid)
- MusicXML (.musicxml)
- JSON (.json) - for analysis data

### Core Libraries
- **music21**: Music analysis and generation
- **mido**: MIDI file handling
- **pretty_midi**: MIDI manipulation
- **numpy/scipy**: Mathematical operations
- **streamlit**: Web interface
- **plotly**: Visualizations

## 🎓 Use Cases

### For Musicians
- Generate practice melodies
- Create backing tracks
- Develop song ideas
- Study music theory patterns

### For Composers
- Overcome writer's block
- Generate variations of themes
- Explore harmonic possibilities
- Create reference tracks

### For Producers
- Generate MIDI patterns for production
- Create musical sketches
- Develop melodic ideas
- Experiment with harmonies

### For Educators
- Demonstrate musical concepts
- Generate examples for lessons
- Analyze student compositions
- Create practice materials

## 🚧 Limitations

- Generated music is algorithmic, not emotionally composed
- Works best with Western tonal music
- Rhythm generation is pattern-based, not groove-aware
- No lyrics or vocal melody specialization
- Limited to MIDI capabilities (no audio generation)

## 🔮 Future Enhancements

Potential additions:
- More advanced AI models for generation
- Audio file analysis (MP3, WAV)
- Drum pattern generation
- Bass line creation
- Genre-specific generators
- Chord progression analysis
- Audio synthesis output

## 📝 Examples Directory Structure

```
music-composer/
├── music_composer.py       # Core library
├── music_composer_cli.py   # CLI interface
├── app.py                  # Streamlit web interface
├── README.md              # This file
├── examples/              # Example MIDI files (create as needed)
│   ├── sample.mid
│   └── demo_composition.mid
└── output/                # Generated compositions
    ├── composition.mid
    └── variation.mid
```

## 💡 Quick Tips

**Best Practices:**
- Always analyze before generating for better results
- Export both MIDI and MusicXML for flexibility
- Save analysis JSON for reference
- Experiment with different variation types
- Use the web interface for visual feedback

**Common Issues:**
- If generation sounds random: Analyze a MIDI file first
- If harmony sounds odd: Try different styles (triads vs seventh)
- If export fails: Check file permissions and path

## 🎵 Let's Make Music!

Now you're ready to compose with AI! Start by:
1. Creating a sample MIDI or uploading your own
2. Analyzing the patterns
3. Generating new melodies
4. Adding harmonies
5. Exporting your creation

Happy composing! 🎶
