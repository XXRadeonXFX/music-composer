# 🎵 AI Music Composer - System Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                    AI Music Composer System                      │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │
          ┌──────────────────┴──────────────────┐
          │                                      │
          ▼                                      ▼
┌──────────────────┐                  ┌──────────────────┐
│  User Interfaces │                  │   Core Engine    │
└──────────────────┘                  └──────────────────┘
          │                                      │
    ┌─────┴─────┐                         ┌─────┴─────┐
    │           │                         │           │
    ▼           ▼                         ▼           ▼
┌────────┐  ┌────────┐            ┌──────────┐  ┌──────────┐
│Web UI  │  │  CLI   │            │ Analysis │  │Generator │
│(Streamlit)│ │(Terminal)│        │  Engine  │  │  Engine  │
└────────┘  └────────┘            └──────────┘  └──────────┘
                                         │           │
                                         │           │
                                         ▼           ▼
                                   ┌─────────────────────┐
                                   │  Pattern Database   │
                                   │  (learned patterns) │
                                   └─────────────────────┘
                                             │
                                             │
                                             ▼
                                   ┌─────────────────────┐
                                   │  Export Engine      │
                                   │  (MIDI/MusicXML)    │
                                   └─────────────────────┘
```

## Component Details

### 1. User Interfaces Layer

#### Web UI (Streamlit)
```
┌──────────────────────────────────┐
│     Streamlit Web Interface      │
├──────────────────────────────────┤
│ • File upload                    │
│ • Interactive controls           │
│ • Real-time visualizations       │
│ • Piano roll display             │
│ • Download buttons               │
└──────────────────────────────────┘
```

#### CLI (Command Line)
```
┌──────────────────────────────────┐
│   Interactive CLI Interface      │
├──────────────────────────────────┤
│ • Menu-driven navigation         │
│ • File selection                 │
│ • Parameter input                │
│ • Progress indicators            │
│ • Result display                 │
└──────────────────────────────────┘
```

#### Python API
```
┌──────────────────────────────────┐
│      Programmatic API            │
├──────────────────────────────────┤
│ • Direct function calls          │
│ • Full parameter control         │
│ • Batch processing               │
│ • Custom workflows               │
│ • Integration ready              │
└──────────────────────────────────┘
```

### 2. Core Engine Layer

#### Analysis Engine
```
Input MIDI File
      │
      ▼
┌──────────────┐
│ Parse MIDI   │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│Extract Notes │
│ Intervals    │
│ Rhythms      │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Build Stats  │
│ Distributions│
└──────┬───────┘
       │
       ▼
┌──────────────┐
│Pattern Store │
└──────────────┘
```

#### Generator Engine
```
Pattern Database
      │
      ▼
┌──────────────────┐
│Select Intervals  │
│(weighted random) │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ Generate Notes   │
│ (apply intervals)│
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ Assign Rhythms   │
│(from learned data)│
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  Add Harmony     │
│ (scale-based)    │
└────────┬─────────┘
         │
         ▼
    Generated Music
```

### 3. Data Flow

#### Complete Analysis → Generation → Export Flow

```
┌────────────┐
│ MIDI File  │
└─────┬──────┘
      │
      ▼
┌─────────────────────────┐
│  music21 Parser         │
│  • Read MIDI format     │
│  • Extract metadata     │
│  • Parse notes/chords   │
└──────────┬──────────────┘
           │
           ▼
┌─────────────────────────┐
│  Pattern Analyzer       │
│  • Note extraction      │
│  • Interval calculation │
│  • Rhythm analysis      │
│  • Statistical analysis │
└──────────┬──────────────┘
           │
           ▼
┌─────────────────────────┐
│  Pattern Database       │
│  • Note distribution    │
│  • Interval weights     │
│  • Rhythm patterns      │
│  • Musical properties   │
└──────────┬──────────────┘
           │
           ▼
┌─────────────────────────┐
│  Melody Generator       │
│  • Weighted selection   │
│  • Interval application │
│  • Rhythm assignment    │
│  • Range validation     │
└──────────┬──────────────┘
           │
           ▼
┌─────────────────────────┐
│  Harmony Generator      │
│  • Scale detection      │
│  • Chord construction   │
│  • Voice leading        │
└──────────┬──────────────┘
           │
           ▼
┌─────────────────────────┐
│  music21 Stream Builder │
│  • Construct score      │
│  • Add metadata         │
│  • Format parts         │
└──────────┬──────────────┘
           │
           ▼
┌─────────────────────────┐
│  Export Engine          │
│  • MIDI writer          │
│  • MusicXML writer      │
│  • JSON serializer      │
└──────────┬──────────────┘
           │
           ▼
    ┌──────┴──────┐
    │             │
    ▼             ▼
┌─────────┐  ┌─────────┐
│  .mid   │  │.musicxml│
└─────────┘  └─────────┘
```

### 4. Technology Stack

```
┌─────────────────────────────────────┐
│         Application Layer           │
├─────────────────────────────────────┤
│ • Streamlit (Web UI)                │
│ • Python CLI (Terminal UI)          │
└────────────┬────────────────────────┘
             │
             ▼
┌─────────────────────────────────────┐
│         Business Logic Layer        │
├─────────────────────────────────────┤
│ • MusicComposer class               │
│ • Generation algorithms             │
│ • Analysis algorithms               │
│ • Variation algorithms              │
└────────────┬────────────────────────┘
             │
             ▼
┌─────────────────────────────────────┐
│         Library Layer               │
├─────────────────────────────────────┤
│ • music21 (music theory)            │
│ • mido (MIDI handling)              │
│ • pretty_midi (MIDI tools)          │
│ • numpy (numerical operations)      │
│ • plotly (visualizations)           │
└────────────┬────────────────────────┘
             │
             ▼
┌─────────────────────────────────────┐
│         File System Layer           │
├─────────────────────────────────────┤
│ • MIDI files (.mid)                 │
│ • MusicXML files (.musicxml)        │
│ • JSON files (.json)                │
└─────────────────────────────────────┘
```

## Algorithm Details

### Pattern Analysis Algorithm
```python
def analyze_midi(filepath):
    1. Parse MIDI file → score object
    2. Extract key signature
    3. Extract time signature
    4. Extract tempo
    5. Loop through all notes:
       - Collect MIDI note numbers
       - Calculate intervals
       - Record durations
    6. Build frequency distributions
    7. Calculate statistics
    8. Return pattern dictionary
```

### Melody Generation Algorithm
```python
def generate_melody(num_notes, patterns):
    1. Get interval weights from patterns
    2. Get rhythm weights from patterns
    3. Choose starting note
    4. For each note to generate:
       - Select interval (weighted random)
       - Apply interval to current note
       - Validate note is in range
       - Select rhythm (weighted random)
       - Add (note, rhythm) to melody
    5. Return melody
```

### Harmony Generation Algorithm
```python
def create_harmony(melody, style):
    1. Get scale from key signature
    2. For each melody note:
       - Find closest scale degree
       - Build chord:
         * triads: root, 3rd, 5th
         * seventh: root, 3rd, 5th, 7th
       - Transpose to appropriate octave
       - Add chord to harmony
    3. Return harmony
```

### Variation Algorithms

#### Rhythmic Variation
```
Original: [C-1.0, D-1.0, E-2.0, F-1.0]
                  ↓
Rhythmic: [C-0.5, D-1.5, E-1.0, F-2.0]
(notes same, rhythms change)
```

#### Melodic Variation
```
Original: [C-1.0, D-1.0, E-2.0, F-1.0]
                  ↓
Melodic:  [C-1.0, E-1.0, D-2.0, G-1.0]
(rhythms same, notes vary)
```

#### Ornamental Variation
```
Original: [C-2.0, E-2.0]
                  ↓
Ornamental: [C-1.0, D-0.5, C-0.5, E-1.0, F-0.5, E-0.5]
(adds decorations)
```

#### Inversion
```
Original: [C-1.0, E-1.0, G-1.0]  (C up 4, up 3)
                  ↓
Inverted: [C-1.0, Ab-1.0, F-1.0] (C down 4, down 3)
(mirrors intervals)
```

## Performance Characteristics

### Analysis Phase
- Time Complexity: O(n) where n = number of notes
- Space Complexity: O(n) for storing patterns
- Typical Speed: <1 second for 1000 notes

### Generation Phase
- Time Complexity: O(m) where m = notes to generate
- Space Complexity: O(m)
- Typical Speed: Instant for 100 notes

### Export Phase
- Time Complexity: O(m)
- Space Complexity: O(m)
- Typical Speed: <1 second for 100 notes

## Security & Validation

```
Input Validation
     │
     ▼
┌─────────────────┐
│ File exists?    │
│ Valid MIDI?     │
│ Readable?       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Parameter check │
│ num_notes > 0?  │
│ Valid style?    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Range validation│
│ MIDI 0-127?     │
│ Positive rhythm?│
└────────┬────────┘
         │
         ▼
    Processing
```

## Extension Points

The system is designed for easy extension:

1. **New Generators**: Add to MusicComposer class
2. **New Variations**: Add to generate_variation()
3. **New Export Formats**: Add to export methods
4. **New Analysis**: Add to analyze_midi()
5. **New UIs**: Import MusicComposer class

## File Organization

```
music-composer/
│
├── Core Engine
│   └── music_composer.py
│       ├── MusicComposer class
│       ├── analyze_midi()
│       ├── generate_melody()
│       ├── create_harmony()
│       ├── generate_variation()
│       ├── export_midi()
│       └── export_musicxml()
│
├── Interfaces
│   ├── app.py (Streamlit)
│   └── music_composer_cli.py (CLI)
│
└── Documentation
    ├── README.md
    ├── QUICK_START.md
    ├── PROJECT_OVERVIEW.md
    ├── CHEAT_SHEET.md
    └── ARCHITECTURE.md
```

## Dependencies Graph

```
music_composer.py
    │
    ├─→ music21 (music theory)
    ├─→ mido (MIDI I/O)
    ├─→ pretty_midi (MIDI tools)
    ├─→ numpy (arrays)
    ├─→ scipy (scientific)
    └─→ collections (data structures)

app.py
    │
    ├─→ streamlit (web framework)
    ├─→ plotly (visualizations)
    └─→ music_composer (core)

music_composer_cli.py
    │
    ├─→ os (file operations)
    ├─→ pathlib (path handling)
    └─→ music_composer (core)
```

---

This architecture ensures:
- ✅ Modularity
- ✅ Extensibility
- ✅ Maintainability
- ✅ Performance
- ✅ User-friendliness
