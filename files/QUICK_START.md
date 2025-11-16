# 🎵 AI Music Composer - Quick Start Guide

## 🚀 Getting Started in 3 Steps

### Step 1: Choose Your Interface

**Option A: Web Interface (Best for Beginners)**
```bash
cd /home/claude/music-composer
streamlit run app.py
```
Then open your browser to `http://localhost:8501`

**Option B: Command Line**
```bash
cd /home/claude/music-composer
python music_composer_cli.py
```

**Option C: Python Code**
```python
from music_composer import MusicComposer

composer = MusicComposer()
melody = composer.generate_melody(num_notes=32)
composer.export_midi(melody, None, 'my_song.mid')
```

### Step 2: Create Your First Composition

**Simple Workflow:**
1. Generate a melody (16-32 notes is good to start)
2. Add harmony (triads for simple, seventh for jazz)
3. Export to MIDI
4. Open in your favorite DAW!

**Example:**
```python
from music_composer import MusicComposer

# Create composer
composer = MusicComposer()

# Generate melody
melody = composer.generate_melody(num_notes=24)

# Add harmony
harmony = composer.create_harmony(melody, style='triads')

# Export
composer.export_midi(melody, harmony, 'my_composition.mid')
```

### Step 3: Make It Better

**Learn from existing music:**
```python
# Analyze a MIDI file
composer.analyze_midi('your_favorite_song.mid')

# Generate in similar style
melody = composer.generate_melody(num_notes=32)

# Export
composer.export_midi(melody, None, 'inspired_by_favorite.mid')
```

## 🎯 Common Use Cases

### Use Case 1: Practice Melodies
```python
composer = MusicComposer()

# Generate 10 practice melodies
for i in range(10):
    melody = composer.generate_melody(num_notes=16)
    composer.export_midi(melody, None, f'practice_{i+1}.mid')
```

### Use Case 2: Song Sketches
```python
composer = MusicComposer()

# Generate verse
verse = composer.generate_melody(num_notes=32)
verse_harmony = composer.create_harmony(verse, 'triads')

# Generate chorus variation
chorus = composer.generate_variation(verse, 'melodic')
chorus_harmony = composer.create_harmony(chorus, 'seventh')

# Export both
composer.export_midi(verse, verse_harmony, 'verse.mid')
composer.export_midi(chorus, chorus_harmony, 'chorus.mid')
```

### Use Case 3: Learn from Masters
```python
composer = MusicComposer()

# Analyze Bach
composer.analyze_midi('bach_piece.mid')
bach_style = composer.generate_melody(num_notes=48)
composer.export_midi(bach_style, None, 'bach_inspired.mid')

# Analyze Jazz
composer.analyze_midi('jazz_piece.mid')
jazz_style = composer.generate_melody(num_notes=32)
harmony = composer.create_harmony(jazz_style, 'seventh')
composer.export_midi(jazz_style, harmony, 'jazz_inspired.mid')
```

## 📚 Files Included

```
music-composer/
├── music_composer.py       - Core library (the brain)
├── music_composer_cli.py   - Command line interface
├── app.py                  - Web interface (Streamlit)
├── demo.py                 - Demonstration script
├── README.md              - Full documentation
└── QUICK_START.md         - This file
```

## 💡 Tips

1. **Start Simple**: Generate 16 notes first, then expand
2. **Use Analysis**: Analyze MIDI files for better results
3. **Try Variations**: Create multiple versions and pick the best
4. **Export Early**: Save your work as you go
5. **Experiment**: Try different harmony styles and variation types

## 🎹 What Can You Do With Generated MIDI?

- Import into **Ableton Live**, **FL Studio**, **Logic Pro**, etc.
- Open in **MuseScore** or **Finale** (use MusicXML export)
- Add to your music library
- Use as practice material
- Develop into full songs
- Create backing tracks
- Generate study materials

## ❓ Quick Troubleshooting

**Music sounds random?**
→ Analyze a MIDI file first before generating

**Can't open MIDI file?**
→ Make sure you're using a DAW or MIDI player

**Want sheet music?**
→ Export to MusicXML and open in MuseScore

**Need longer compositions?**
→ Increase `num_notes` parameter (try 48, 64, or more)

## 🎵 Example Session

Here's a complete session from start to finish:

```python
from music_composer import MusicComposer, create_simple_midi

# 1. Create a composer
composer = MusicComposer()

# 2. Create a sample for testing (optional)
create_simple_midi('sample.mid')

# 3. Analyze the sample
composer.analyze_midi('sample.mid')

# 4. Generate a melody
melody = composer.generate_melody(num_notes=32)

# 5. Add harmony
harmony = composer.create_harmony(melody, style='triads')

# 6. Export
composer.export_midi(melody, harmony, 'my_first_song.mid')
composer.export_musicxml(melody, harmony, 'my_first_song.musicxml')

# 7. Create variations
var1 = composer.generate_variation(melody, 'rhythmic')
var2 = composer.generate_variation(melody, 'melodic')

composer.export_midi(var1, harmony, 'variation_1.mid')
composer.export_midi(var2, harmony, 'variation_2.mid')

print("✓ Done! Check your current directory for MIDI files!")
```

## 🚀 Ready to Start?

1. Open a terminal
2. Navigate to `/home/claude/music-composer`
3. Run one of the interfaces
4. Start composing!

**For help:** Check `README.md` for detailed documentation

**Have fun making music! 🎶**
