"""
Demo Script - Showcases all features of AI Music Composer
"""

from music_composer import MusicComposer, create_simple_midi
import os


def print_section(title):
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)


def demo_basic_generation():
    """Demo 1: Basic melody generation without analysis"""
    print_section("DEMO 1: Basic Melody Generation")
    
    composer = MusicComposer()
    
    print("\n📝 Generating a simple 16-note melody...")
    melody = composer.generate_melody(num_notes=16)
    
    print(f"✓ Generated {len(melody)} notes")
    print(f"  First 8 notes: {[n[0] for n in melody[:8]]}")
    
    print("\n🎹 Adding triadic harmony...")
    harmony = composer.create_harmony(melody, style='triads')
    print(f"✓ Generated {len(harmony)} chords")
    
    print("\n💾 Exporting to MIDI...")
    output = 'demo1_basic.mid'
    composer.export_midi(melody, harmony, output)
    print(f"✓ Saved to: {os.path.abspath(output)}")
    
    return composer, melody


def demo_analysis_based_generation():
    """Demo 2: Generate music based on analyzed patterns"""
    print_section("DEMO 2: Analysis-Based Generation")
    
    composer = MusicComposer()
    
    print("\n🎵 Creating sample MIDI file...")
    sample_file = 'training_sample.mid'
    create_simple_midi(sample_file)
    print(f"✓ Created: {sample_file}")
    
    print(f"\n🔍 Analyzing {sample_file}...")
    patterns = composer.analyze_midi(sample_file)
    
    print("\n📊 Analysis Results:")
    print(f"  Key: {patterns['key']}")
    print(f"  Time Signature: {patterns['time_signature']}")
    print(f"  Tempo: {patterns['tempo']} BPM")
    print(f"  Total Notes: {len(patterns['notes'])}")
    print(f"  Note Range: {patterns['note_range']}")
    
    print("\n🎼 Generating melody based on learned patterns...")
    melody = composer.generate_melody(num_notes=24)
    print(f"✓ Generated {len(melody)} notes")
    
    print("\n🎹 Adding seventh chord harmony...")
    harmony = composer.create_harmony(melody, style='seventh')
    
    print("\n💾 Exporting...")
    output = 'demo2_analysis_based.mid'
    composer.export_midi(melody, harmony, output)
    print(f"✓ Saved to: {os.path.abspath(output)}")
    
    return composer, melody


def demo_variations():
    """Demo 3: Creating variations of a melody"""
    print_section("DEMO 3: Creating Variations")
    
    composer = MusicComposer()
    
    print("\n🎼 Generating original melody...")
    original_melody = composer.generate_melody(num_notes=16)
    print(f"✓ Original melody: {len(original_melody)} notes")
    
    print("\n💾 Saving original...")
    composer.export_midi(original_melody, None, 'demo3_original.mid')
    
    variation_types = ['rhythmic', 'melodic', 'ornamental', 'inversion']
    
    for i, var_type in enumerate(variation_types, 1):
        print(f"\n🔄 Creating {var_type} variation...")
        variation = composer.generate_variation(original_melody, variation_type=var_type)
        
        output = f'demo3_variation_{i}_{var_type}.mid'
        composer.export_midi(variation, None, output)
        print(f"✓ Saved: {output}")
    
    print("\n✓ Created 4 different variations!")


def demo_complete_workflow():
    """Demo 4: Complete composition workflow"""
    print_section("DEMO 4: Complete Composition Workflow")
    
    composer = MusicComposer()
    
    # Step 1: Create and analyze
    print("\n📁 Step 1: Creating and analyzing training data...")
    create_simple_midi('reference.mid')
    composer.analyze_midi('reference.mid')
    composer.save_analysis('analysis_data.json')
    print("✓ Analysis saved")
    
    # Step 2: Generate main melody
    print("\n🎼 Step 2: Generating main melody (32 notes)...")
    main_melody = composer.generate_melody(num_notes=32)
    print(f"✓ Main melody created")
    
    # Step 3: Create harmony
    print("\n🎹 Step 3: Adding harmonic accompaniment...")
    harmony = composer.create_harmony(main_melody, style='triads')
    print(f"✓ Harmony added")
    
    # Step 4: Save main composition
    print("\n💾 Step 4: Exporting main composition...")
    composer.export_midi(main_melody, harmony, 'demo4_main_composition.mid')
    composer.export_musicxml(main_melody, harmony, 'demo4_main_composition.musicxml')
    print("✓ Exported to MIDI and MusicXML")
    
    # Step 5: Create an interesting variation
    print("\n🔄 Step 5: Creating ornamental variation...")
    variation = composer.generate_variation(main_melody, 'ornamental')
    var_harmony = composer.create_harmony(variation, style='seventh')
    composer.export_midi(variation, var_harmony, 'demo4_variation.mid')
    print("✓ Variation saved")
    
    print("\n🎉 Complete workflow finished!")
    print("   Created:")
    print("   - Main composition (MIDI + MusicXML)")
    print("   - Ornamental variation with seventh chords")
    print("   - Analysis data (JSON)")


def demo_export_formats():
    """Demo 5: Different export formats"""
    print_section("DEMO 5: Export Format Demonstration")
    
    composer = MusicComposer()
    melody = composer.generate_melody(num_notes=20)
    harmony = composer.create_harmony(melody)
    
    print("\n💾 Exporting in multiple formats...")
    
    # MIDI export
    print("  → MIDI format...")
    composer.export_midi(melody, harmony, 'demo5_export.mid')
    
    # MusicXML export
    print("  → MusicXML format...")
    composer.export_musicxml(melody, harmony, 'demo5_export.musicxml')
    
    # Analysis export
    print("  → Analysis data (JSON)...")
    create_simple_midi('temp_for_analysis.mid')
    composer.analyze_midi('temp_for_analysis.mid')
    composer.save_analysis('demo5_analysis.json')
    
    print("\n✓ All formats exported successfully!")
    print("   MIDI: For DAWs (Ableton, FL Studio, Logic, etc.)")
    print("   MusicXML: For notation software (MuseScore, Finale, etc.)")
    print("   JSON: For data analysis and sharing")


def main():
    """Run all demos"""
    print("\n" + "🎵"*35)
    print("AI Music Composer - Complete Demonstration".center(70))
    print("🎵"*35)
    
    print("\nThis demo will showcase all features of the music composer:")
    print("1. Basic melody generation")
    print("2. Analysis-based generation")
    print("3. Creating variations")
    print("4. Complete workflow")
    print("5. Multiple export formats")
    
    input("\nPress Enter to start the demo...")
    
    try:
        # Run all demos
        demo_basic_generation()
        input("\nPress Enter for next demo...")
        
        demo_analysis_based_generation()
        input("\nPress Enter for next demo...")
        
        demo_variations()
        input("\nPress Enter for next demo...")
        
        demo_complete_workflow()
        input("\nPress Enter for next demo...")
        
        demo_export_formats()
        
        # Summary
        print_section("DEMO COMPLETE!")
        print("\n🎉 All demos completed successfully!")
        print("\n📁 Generated files:")
        
        # List all generated MIDI files
        midi_files = [f for f in os.listdir('.') if f.endswith('.mid')]
        for f in sorted(midi_files):
            size = os.path.getsize(f)
            print(f"   • {f} ({size} bytes)")
        
        print("\n📝 Next steps:")
        print("   1. Listen to the generated MIDI files")
        print("   2. Import them into your DAW")
        print("   3. Try the CLI: python music_composer_cli.py")
        print("   4. Try the web UI: streamlit run app.py")
        print("   5. Read README.md for detailed documentation")
        
        print("\n✨ Happy composing!")
        
    except Exception as e:
        print(f"\n❌ Error during demo: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()