# 🎵 AI Music Composer - Project Overview

## What We Built

A complete AI-powered music composition system that can:
- **Analyze** existing MIDI files to learn musical patterns
- **Generate** new melodies and harmonies
- **Create** variations of existing compositions
- **Export** to multiple formats (MIDI, MusicXML)

## 🎯 Key Features

### 1. Music Analysis
- Extracts key signatures, tempo, and time signatures
- Analyzes note distributions and intervals
- Identifies rhythmic patterns
- Provides statistical insights

### 2. Intelligent Generation
- Generates melodies based on learned patterns
- Creates harmonic accompaniment (triads or seventh chords)
- Uses probabilistic models for natural-sounding output
- Supports custom seed patterns

### 3. Musical Variations
- **Rhythmic**: Same notes, different timing
- **Melodic**: Similar rhythm, varied pitches
- **Ornamental**: Adds decorative notes
- **Inversion**: Creates mirror melodies

### 4. Multiple Interfaces
- **Web UI**: Beautiful Streamlit interface with visualizations
- **CLI**: Interactive command-line tool
- **Python API**: Use as a library in your code

### 5. Professional Export
- **MIDI**: Universal format for all DAWs
- **MusicXML**: For notation software
- **JSON**: Analysis data for sharing

## 📁 Project Structure

```
music-composer/
│
├── Core Library
│   └── music_composer.py          # Main composition engine
│
├── User Interfaces
│   ├── app.py                      # Streamlit web interface
│   └── music_composer_cli.py      # Command-line interface
│
├── Documentation
│   ├── README.md                   # Complete documentation
│   ├── QUICK_START.md             # Quick start guide
│   └── PROJECT_OVERVIEW.md        # This file
│
└── Utilities
    └── demo.py                     # Feature demonstration
```

## 🔧 Technical Stack

### Python Libraries
- **music21**: Music theory and notation (v9.9.1)
- **mido**: MIDI file handling (v1.3.3)
- **pretty_midi**: MIDI manipulation (v0.2.11)
- **numpy**: Numerical operations (v2.3.3)
- **scipy**: Scientific computing (v1.16.2)
- **streamlit**: Web interface (v1.51.0)
- **plotly**: Interactive visualizations (v6.4.0)
- **matplotlib**: Plotting (v3.10.7)

### Core Algorithms
1. **Pattern Recognition**: Statistical analysis of melodies
2. **Probabilistic Generation**: Weighted random selection
3. **Harmonic Analysis**: Scale-based chord construction
4. **Variation Techniques**: Classical composition methods

## 🎼 How It Works

### Analysis Phase
```
MIDI File → Parser → Extract Patterns → Statistical Analysis → Pattern Database
```

1. Parse MIDI file with music21
2. Extract notes, intervals, rhythms
3. Build frequency distributions
4. Store learned patterns

### Generation Phase
```
Pattern Database → Probabilistic Selection → Note Generation → Harmony → Export
```

1. Use learned patterns as weights
2. Generate notes with weighted randomness
3. Apply harmonic rules
4. Export to chosen format

### Variation Phase
```
Original Melody → Transformation Rules → Modified Melody → Export
```

1. Apply variation algorithm
2. Maintain musical coherence
3. Export variation

## 💻 Usage Examples

### Example 1: Quick Composition
```python
from music_composer import MusicComposer

composer = MusicComposer()
melody = composer.generate_melody(32)
composer.export_midi(melody, None, 'song.mid')
```

### Example 2: Learn and Generate
```python
from music_composer import MusicComposer

composer = MusicComposer()
composer.analyze_midi('reference.mid')
melody = composer.generate_melody(48)
harmony = composer.create_harmony(melody, 'triads')
composer.export_midi(melody, harmony, 'inspired.mid')
```

### Example 3: Create Variations
```python
from music_composer import MusicComposer

composer = MusicComposer()
original = composer.generate_melody(24)

variations = []
for style in ['rhythmic', 'melodic', 'ornamental', 'inversion']:
    var = composer.generate_variation(original, style)
    variations.append(var)
    composer.export_midi(var, None, f'{style}_var.mid')
```

## 🎨 Use Cases

### For Musicians
- Generate practice exercises
- Create accompaniment patterns
- Explore harmonic possibilities
- Develop musical ideas

### For Composers
- Overcome writer's block
- Generate variations of themes
- Experiment with styles
- Create reference tracks

### For Producers
- Generate MIDI patterns
- Create placeholder melodies
- Develop musical sketches
- Quick idea generation

### For Educators
- Demonstrate musical concepts
- Generate teaching examples
- Create practice materials
- Analyze composition techniques

## 📊 Technical Capabilities

### Supported Input Formats
- MIDI (.mid, .midi)
- MusicXML (.musicxml, .xml)

### Supported Output Formats
- MIDI (.mid) - Universal DAW format
- MusicXML (.musicxml) - Notation software
- JSON (.json) - Analysis data

### Musical Features
- Key signatures (all major/minor keys)
- Time signatures (common meters)
- Tempo ranges (40-240 BPM typical)
- Note ranges (MIDI 0-127)
- Chord types (triads, seventh chords)

### Generation Parameters
- Melody length: 1-1000+ notes
- Harmony styles: triads, seventh chords
- Variation types: 4 types
- Export formats: 3 formats

## 🚀 Getting Started

### Method 1: Web Interface
```bash
cd /home/claude/music-composer
streamlit run app.py
```

### Method 2: Command Line
```bash
cd /home/claude/music-composer
python music_composer_cli.py
```

### Method 3: Python Script
```python
from music_composer import MusicComposer

composer = MusicComposer()
# Your code here...
```

## 🎯 Best Practices

1. **Always analyze before generating** for better results
2. **Start with shorter melodies** (16-32 notes)
3. **Export frequently** to save your work
4. **Try multiple variations** to find the best version
5. **Use the web interface** for visual feedback

## 📈 Future Enhancements

Potential additions:
- Machine learning models for generation
- Audio file analysis (MP3, WAV)
- Drum pattern generation
- Bass line creation
- Genre-specific models
- Chord progression analysis
- Multi-track composition
- Audio synthesis output
- Real-time MIDI playback
- Cloud storage integration

## 🔍 Advanced Features

### Pattern Analysis
- Note frequency distribution
- Interval distribution
- Rhythm analysis
- Scale detection
- Chord progression analysis

### Generation Options
- Seed pattern support
- Custom note ranges
- Multiple harmony styles
- Configurable lengths

### Variation Techniques
- Classical transformation methods
- Probabilistic modifications
- Style-preserving changes
- Structural coherence

## 📝 Output Files

The system generates:
- **MIDI files**: Can be opened in any DAW
- **MusicXML files**: Can be opened in notation software
- **JSON files**: Contains analysis data
- **Multiple variations**: Different versions of compositions

## 🎵 Sample Outputs

Included in `/mnt/user-data/outputs/`:
- `test_output.mid` - Example MIDI composition
- `test_output.musicxml` - Example MusicXML score
- `test_sample.mid` - Sample training file
- `README.md` - Full documentation
- `QUICK_START.md` - Quick start guide

## 💡 Pro Tips

1. **Analyze multiple files** to learn broader patterns
2. **Chain variations** to create evolution
3. **Mix harmony styles** for variety
4. **Export to both formats** for flexibility
5. **Save analysis JSON** for reference

## 🎓 Learning Resources

### Understanding the Code
- Check `music_composer.py` for core algorithms
- Read inline comments for details
- Review `demo.py` for usage examples

### Musical Concepts
- Key signatures and scales
- Chord construction
- Interval theory
- Rhythmic notation

### Tools Integration
- Import MIDI into your DAW
- Use MusicXML in MuseScore
- Combine with other tools

## 🌟 What Makes This Special

1. **Complete Solution**: Analysis + Generation + Export
2. **Multiple Interfaces**: CLI, Web, and API
3. **Professional Output**: Industry-standard formats
4. **Easy to Use**: Simple API, clear documentation
5. **Educational**: Learn music theory while composing
6. **Flexible**: Adapt to different styles and needs

## 📞 Support

For questions or issues:
1. Check `README.md` for detailed docs
2. Review `QUICK_START.md` for basics
3. Run `demo.py` for examples
4. Explore the code with inline comments

## 🎉 Summary

You now have a complete AI music composition system that can:
✅ Analyze existing music
✅ Generate new melodies
✅ Create harmonies
✅ Make variations
✅ Export professionally

**Ready to compose? Start with the Quick Start guide!**

---

*Built with ♪ using music21, mido, and Claude AI*
