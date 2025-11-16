# 🎵 AI Music Composer - Cheat Sheet

## ⚡ Quick Commands

### Web Interface
```bash
streamlit run app.py
```

### CLI Interface
```bash
python music_composer_cli.py
```

### Run Demo
```bash
python demo.py
```

## 📝 Code Snippets

### Basic Setup
```python
from music_composer import MusicComposer

composer = MusicComposer()
```

### Generate Melody
```python
# Simple generation
melody = composer.generate_melody(num_notes=32)

# With seed pattern
seed = [60, 62, 64, 65]  # C, D, E, F
melody = composer.generate_melody(num_notes=32, seed_pattern=seed)
```

### Analyze MIDI
```python
patterns = composer.analyze_midi('song.mid')
composer.save_analysis('analysis.json')
```

### Create Harmony
```python
# Triads (3-note chords)
harmony = composer.create_harmony(melody, style='triads')

# Seventh chords (4-note chords)
harmony = composer.create_harmony(melody, style='seventh')
```

### Create Variations
```python
# Rhythmic variation
var1 = composer.generate_variation(melody, 'rhythmic')

# Melodic variation
var2 = composer.generate_variation(melody, 'melodic')

# Ornamental variation
var3 = composer.generate_variation(melody, 'ornamental')

# Inversion
var4 = composer.generate_variation(melody, 'inversion')
```

### Export Files
```python
# Export to MIDI
composer.export_midi(melody, harmony, 'song.mid')

# Export to MusicXML
composer.export_musicxml(melody, harmony, 'song.musicxml')

# Export both
composer.export_midi(melody, harmony, 'song.mid')
composer.export_musicxml(melody, harmony, 'song.musicxml')
```

### Create Sample MIDI
```python
from music_composer import create_simple_midi

create_simple_midi('sample.mid')
```

## 🎯 Common Workflows

### Workflow 1: Quick Composition
```python
from music_composer import MusicComposer

composer = MusicComposer()
melody = composer.generate_melody(24)
harmony = composer.create_harmony(melody)
composer.export_midi(melody, harmony, 'quick.mid')
```

### Workflow 2: Learn and Generate
```python
from music_composer import MusicComposer

composer = MusicComposer()
composer.analyze_midi('favorite.mid')
melody = composer.generate_melody(32)
harmony = composer.create_harmony(melody, 'seventh')
composer.export_midi(melody, harmony, 'inspired.mid')
```

### Workflow 3: Create Suite
```python
from music_composer import MusicComposer

composer = MusicComposer()
composer.analyze_midi('reference.mid')

# Main theme
main = composer.generate_melody(32)
composer.export_midi(main, None, '1_theme.mid')

# Variations
for i, style in enumerate(['rhythmic', 'melodic', 'ornamental'], 2):
    var = composer.generate_variation(main, style)
    composer.export_midi(var, None, f'{i}_{style}.mid')
```

## 🎹 Parameter Reference

### generate_melody()
- `num_notes`: Number of notes to generate (default: 32)
- `seed_pattern`: Optional list of MIDI notes to start with

### create_harmony()
- `melody`: List of (midi_note, duration) tuples
- `style`: 'triads' or 'seventh' (default: 'triads')

### generate_variation()
- `melody`: Original melody
- `variation_type`: 'rhythmic', 'melodic', 'ornamental', or 'inversion'

### export_midi()
- `melody`: List of (midi_note, duration) tuples
- `harmony`: Optional list of chord note lists
- `output_path`: Filename (e.g., 'song.mid')

### export_musicxml()
- Same as export_midi but outputs .musicxml

## 📊 Understanding Analysis

### Patterns Dictionary Keys
```python
patterns = {
    'notes': [60, 62, 64, ...],           # List of MIDI notes
    'intervals': [2, 2, -1, ...],         # Intervals between notes
    'rhythms': [1.0, 0.5, 2.0, ...],      # Note durations
    'note_distribution': Counter(...),    # Frequency of each note
    'interval_distribution': Counter(...),# Frequency of intervals
    'rhythm_distribution': Counter(...),  # Frequency of rhythms
    'key': 'C major',                     # Detected key
    'time_signature': '4/4',              # Time signature
    'tempo': 120,                         # BPM
    'note_range': (60, 72)               # (min, max) MIDI notes
}
```

## 🎼 MIDI Note Reference

```
C4 (Middle C) = 60
C#4/Db4 = 61
D4 = 62
D#4/Eb4 = 63
E4 = 64
F4 = 65
F#4/Gb4 = 66
G4 = 67
G#4/Ab4 = 68
A4 = 69
A#4/Bb4 = 70
B4 = 71
C5 = 72
```

## ⏱️ Rhythm Values

```
Whole note = 4.0
Half note = 2.0
Quarter note = 1.0
Eighth note = 0.5
Sixteenth note = 0.25
Dotted half = 3.0
Dotted quarter = 1.5
Triplet quarter = 0.667
```

## 🎨 Common Patterns

### C Major Scale
```python
c_major = [60, 62, 64, 65, 67, 69, 71, 72]
```

### A Minor Scale
```python
a_minor = [57, 59, 60, 62, 64, 65, 67, 69]
```

### C Major Chord
```python
c_chord = [60, 64, 67]  # C, E, G
```

### Common Progression (I-IV-V-I)
```python
# In C major
I = [60, 64, 67]    # C major
IV = [65, 69, 72]   # F major
V = [67, 71, 74]    # G major
```

## 🔧 Troubleshooting

### Issue: Random-sounding output
**Solution:** Analyze a MIDI file first
```python
composer.analyze_midi('reference.mid')
melody = composer.generate_melody(32)
```

### Issue: Can't find file
**Solution:** Use absolute path
```python
import os
filepath = os.path.abspath('song.mid')
composer.analyze_midi(filepath)
```

### Issue: Need longer composition
**Solution:** Increase num_notes
```python
melody = composer.generate_melody(num_notes=64)
```

### Issue: Want specific style
**Solution:** Analyze music in that style
```python
composer.analyze_midi('jazz_song.mid')
melody = composer.generate_melody(32)
```

## 💾 File Locations

```
Project root: /home/claude/music-composer/

Core files:
- music_composer.py
- music_composer_cli.py
- app.py
- demo.py

Documentation:
- README.md
- QUICK_START.md
- PROJECT_OVERVIEW.md
- CHEAT_SHEET.md

Output location: /mnt/user-data/outputs/
```

## 🚀 One-Liners

### Generate and export
```python
MusicComposer().export_midi(MusicComposer().generate_melody(32), None, 'out.mid')
```

### Analyze and generate
```python
c = MusicComposer(); c.analyze_midi('in.mid'); c.export_midi(c.generate_melody(32), None, 'out.mid')
```

### Create variations suite
```python
from music_composer import MusicComposer
c = MusicComposer()
m = c.generate_melody(24)
[c.export_midi(c.generate_variation(m, t), None, f'{t}.mid') for t in ['rhythmic','melodic','ornamental','inversion']]
```

## 📱 Interface Cheat Sheet

### Web UI Workflow
1. Upload or create sample
2. Analyze (optional but recommended)
3. Generate melody
4. Add harmony (optional)
5. Download MIDI/MusicXML

### CLI Workflow
1. Run: `python music_composer_cli.py`
2. Select option
3. Follow prompts
4. Files saved to current directory

## 🎵 Quick Examples

### Example 1: Simple Song
```python
from music_composer import MusicComposer
c = MusicComposer()
m = c.generate_melody(32)
h = c.create_harmony(m)
c.export_midi(m, h, 'simple_song.mid')
```

### Example 2: Learn and Create
```python
from music_composer import MusicComposer
c = MusicComposer()
c.analyze_midi('training.mid')
m = c.generate_melody(48)
h = c.create_harmony(m, 'seventh')
c.export_midi(m, h, 'learned_song.mid')
```

### Example 3: Variation Set
```python
from music_composer import MusicComposer
c = MusicComposer()
original = c.generate_melody(24)
c.export_midi(original, None, 'theme.mid')

for style in ['rhythmic', 'melodic', 'ornamental']:
    var = c.generate_variation(original, style)
    c.export_midi(var, None, f'{style}.mid')
```

---

**Keep this handy for quick reference!** 🎼
