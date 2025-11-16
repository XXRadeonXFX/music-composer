"""
Music Composer Web Interface
"""

import streamlit as st
import os
from pathlib import Path
import plotly.graph_objects as go
import plotly.express as px
from music_composer import MusicComposer, create_simple_midi


def plot_melody(melody, title="Melody Visualization"):
    """Create a piano roll visualization of melody"""
    notes = [n[0] for n in melody]
    durations = [n[1] for n in melody]
    
    # Calculate start times
    start_times = [0]
    for i in range(len(durations) - 1):
        start_times.append(start_times[-1] + durations[i])
    
    fig = go.Figure()
    
    # Add note bars
    for i, (note, duration) in enumerate(melody):
        fig.add_trace(go.Bar(
            x=[duration],
            y=[note],
            orientation='h',
            base=start_times[i],
            name=f"Note {i+1}",
            showlegend=False,
            marker_color=f'rgb({100 + (note % 50) * 2}, {150}, {200})'
        ))
    
    fig.update_layout(
        title=title,
        xaxis_title="Time (quarter notes)",
        yaxis_title="MIDI Note Number",
        height=400,
        showlegend=False,
        yaxis=dict(
            tickmode='linear',
            tick0=0,
            dtick=12,
            range=[min(notes) - 5, max(notes) + 5]
        )
    )
    
    return fig


def plot_note_distribution(patterns):
    """Plot note distribution from analysis"""
    note_dist = patterns.get('note_distribution', {})
    
    if not note_dist:
        return None
    
    notes = list(note_dist.keys())
    counts = list(note_dist.values())
    
    fig = px.bar(
        x=notes,
        y=counts,
        labels={'x': 'MIDI Note', 'y': 'Frequency'},
        title='Note Distribution'
    )
    
    fig.update_layout(height=300)
    return fig


def plot_interval_distribution(patterns):
    """Plot interval distribution from analysis"""
    interval_dist = patterns.get('interval_distribution', {})
    
    if not interval_dist:
        return None
    
    intervals = list(interval_dist.keys())
    counts = list(interval_dist.values())
    
    # Sort by interval
    sorted_data = sorted(zip(intervals, counts))
    intervals, counts = zip(*sorted_data)
    
    fig = px.bar(
        x=intervals,
        y=counts,
        labels={'x': 'Interval (semitones)', 'y': 'Frequency'},
        title='Interval Distribution'
    )
    
    fig.update_layout(height=300)
    return fig


def main():
    st.set_page_config(
        page_title="AI Music Composer",
        page_icon="🎵",
        layout="wide"
    )
    
    st.title("🎵 AI Music Composer")
    st.markdown("*Analyze and generate music using AI*")
    
    # Initialize session state
    if 'composer' not in st.session_state:
        st.session_state.composer = MusicComposer()
    if 'melody' not in st.session_state:
        st.session_state.melody = None
    if 'harmony' not in st.session_state:
        st.session_state.harmony = None
    
    composer = st.session_state.composer
    
    # Sidebar
    with st.sidebar:
        st.header("🎹 Controls")
        
        mode = st.radio(
            "Select Mode",
            ["Analyze MIDI", "Generate Music", "Create Variations"]
        )
    
    # Main content
    if mode == "Analyze MIDI":
        st.header("📁 Analyze MIDI File")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # File upload
            uploaded_file = st.file_uploader(
                "Upload MIDI file",
                type=['mid', 'midi'],
                help="Upload a MIDI file to analyze its musical patterns"
            )
            
            if uploaded_file:
                # Save uploaded file
                filepath = f"/tmp/{uploaded_file.name}"
                with open(filepath, 'wb') as f:
                    f.write(uploaded_file.getbuffer())
                
                if st.button("Analyze", type="primary"):
                    with st.spinner("Analyzing..."):
                        try:
                            patterns = composer.analyze_midi(filepath)
                            st.success("✓ Analysis complete!")
                            
                            # Display analysis
                            st.subheader("Musical Properties")
                            
                            prop_col1, prop_col2, prop_col3 = st.columns(3)
                            with prop_col1:
                                st.metric("Key", patterns.get('key', 'Unknown'))
                            with prop_col2:
                                st.metric("Time Signature", patterns.get('time_signature', 'Unknown'))
                            with prop_col3:
                                st.metric("Tempo", f"{patterns.get('tempo', 0)} BPM")
                            
                            st.subheader("Statistics")
                            
                            stat_col1, stat_col2, stat_col3 = st.columns(3)
                            with stat_col1:
                                st.metric("Total Notes", len(patterns.get('notes', [])))
                            with stat_col2:
                                st.metric("Unique Notes", len(patterns.get('note_distribution', {})))
                            with stat_col3:
                                st.metric("Note Range", 
                                        f"{patterns.get('note_range', (0,0))[0]} - {patterns.get('note_range', (0,0))[1]}")
                            
                            # Visualizations
                            st.subheader("Analysis Visualizations")
                            
                            viz_col1, viz_col2 = st.columns(2)
                            
                            with viz_col1:
                                note_fig = plot_note_distribution(patterns)
                                if note_fig:
                                    st.plotly_chart(note_fig, use_container_width=True)
                            
                            with viz_col2:
                                interval_fig = plot_interval_distribution(patterns)
                                if interval_fig:
                                    st.plotly_chart(interval_fig, use_container_width=True)
                            
                        except Exception as e:
                            st.error(f"Error analyzing file: {e}")
        
        with col2:
            st.info("""
            **How to use:**
            
            1. Upload a MIDI file
            2. Click Analyze
            3. View musical patterns
            4. Use patterns to generate new music
            
            **Supported formats:**
            - .mid
            - .midi
            """)
            
            if st.button("Create Sample MIDI"):
                with st.spinner("Creating sample..."):
                    create_simple_midi('/tmp/sample.mid')
                    st.success("Sample created!")
                    
                    with open('/tmp/sample.mid', 'rb') as f:
                        st.download_button(
                            label="Download Sample",
                            data=f.read(),
                            file_name="sample.mid",
                            mime="audio/midi"
                        )
    
    elif mode == "Generate Music":
        st.header("🎼 Generate New Music")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("Generation Settings")
            
            num_notes = st.slider("Number of notes", 8, 64, 32)
            
            if st.button("Generate Melody", type="primary"):
                with st.spinner("Generating melody..."):
                    st.session_state.melody = composer.generate_melody(num_notes=num_notes)
                    st.success(f"✓ Generated {len(st.session_state.melody)} notes!")
            
            if st.session_state.melody:
                # Show melody visualization
                st.subheader("Melody Visualization")
                melody_fig = plot_melody(st.session_state.melody, "Generated Melody")
                st.plotly_chart(melody_fig, use_container_width=True)
                
                # Harmony options
                st.subheader("Add Harmony")
                
                harmony_col1, harmony_col2 = st.columns(2)
                
                with harmony_col1:
                    harmony_style = st.selectbox(
                        "Harmony Style",
                        ["triads", "seventh"],
                        format_func=lambda x: "Triads (3-note chords)" if x == "triads" else "Seventh chords (4-note)"
                    )
                
                with harmony_col2:
                    if st.button("Generate Harmony"):
                        with st.spinner("Creating harmony..."):
                            st.session_state.harmony = composer.create_harmony(
                                st.session_state.melody,
                                style=harmony_style
                            )
                            st.success("✓ Harmony created!")
                
                # Export options
                st.subheader("Export")
                
                export_col1, export_col2 = st.columns(2)
                
                with export_col1:
                    if st.button("Export MIDI"):
                        output_path = '/tmp/composition.mid'
                        composer.export_midi(
                            st.session_state.melody,
                            st.session_state.harmony,
                            output_path=output_path
                        )
                        
                        with open(output_path, 'rb') as f:
                            st.download_button(
                                label="Download MIDI",
                                data=f.read(),
                                file_name="composition.mid",
                                mime="audio/midi"
                            )
                
                with export_col2:
                    if st.button("Export MusicXML"):
                        output_path = '/tmp/composition.musicxml'
                        composer.export_musicxml(
                            st.session_state.melody,
                            st.session_state.harmony,
                            output_path=output_path
                        )
                        
                        with open(output_path, 'rb') as f:
                            st.download_button(
                                label="Download MusicXML",
                                data=f.read(),
                                file_name="composition.musicxml",
                                mime="application/xml"
                            )
        
        with col2:
            st.info("""
            **Generation Tips:**
            
            - Analyze a MIDI file first for better results
            - More notes = longer composition
            - Triads work well for simple harmony
            - Seventh chords add jazz flavor
            
            **What you can do:**
            - Generate melodies
            - Add harmonies
            - Export to MIDI/MusicXML
            - Import in any DAW
            """)
    
    elif mode == "Create Variations":
        st.header("🔄 Create Variations")
        
        if not st.session_state.melody:
            st.warning("⚠️ Generate a melody first!")
            if st.button("Go to Generate Music"):
                st.rerun()
        else:
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.subheader("Original Melody")
                orig_fig = plot_melody(st.session_state.melody, "Original Melody")
                st.plotly_chart(orig_fig, use_container_width=True)
                
                st.subheader("Create Variation")
                
                variation_type = st.selectbox(
                    "Variation Type",
                    ["rhythmic", "melodic", "ornamental", "inversion"],
                    format_func=lambda x: {
                        'rhythmic': 'Rhythmic - Keep notes, vary rhythm',
                        'melodic': 'Melodic - Vary notes, keep rhythm',
                        'ornamental': 'Ornamental - Add decorations',
                        'inversion': 'Inversion - Flip melody'
                    }[x]
                )
                
                if st.button("Generate Variation", type="primary"):
                    with st.spinner("Creating variation..."):
                        variation = composer.generate_variation(
                            st.session_state.melody,
                            variation_type=variation_type
                        )
                        st.session_state.melody = variation
                        st.success("✓ Variation created!")
                        st.rerun()
                
                if st.button("Export Variation"):
                    output_path = '/tmp/variation.mid'
                    composer.export_midi(
                        st.session_state.melody,
                        st.session_state.harmony,
                        output_path=output_path
                    )
                    
                    with open(output_path, 'rb') as f:
                        st.download_button(
                            label="Download Variation",
                            data=f.read(),
                            file_name="variation.mid",
                            mime="audio/midi"
                        )
            
            with col2:
                st.info("""
                **Variation Types:**
                
                **Rhythmic**
                - Keeps the notes
                - Changes timing
                - Same melody, different feel
                
                **Melodic**
                - Varies pitches
                - Keeps rhythm
                - Similar but different
                
                **Ornamental**
                - Adds decorations
                - Splits long notes
                - More elaborate
                
                **Inversion**
                - Flips intervals
                - Mirror image
                - Dramatic change
                """)
    
    # Footer
    st.markdown("---")
    st.markdown("*Built with music21, mido, and Streamlit*")


if __name__ == '__main__':
    main()