"""ML demo: whisper_demo.py
This is a guide-style script showing how you would run OpenAI Whisper (or another local ASR)
to transcribe an uploaded audio file and perform a simple edit-distance comparison to a reference ayah.

This script DOES NOT include Whisper by default to keep dependencies small. To use Whisper:
pip install -U openai-whisper  # or use whisperx for timestamps
Then replace the `fake_transcribe` with actual model transcriptions.
"""
import difflib, sys, json

def fake_transcribe(audio_path):
    # Replace with real ASR transcription
    return "بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ"

def score_against_reference(reference, transcript):
    seq = difflib.SequenceMatcher(a=reference, b=transcript)
    return int(seq.ratio()*100), transcript

if __name__ == '__main__':
    if len(sys.argv)<3:
        print('Usage: python whisper_demo.py <audio_path> "<reference_ayah>"')
        sys.exit(1)
    audio = sys.argv[1]
    ref = sys.argv[2]
    transcript = fake_transcribe(audio)
    score, transcript = score_against_reference(ref, transcript)
    print(json.dumps({'reference': ref, 'transcript': transcript, 'score': score}, ensure_ascii=False))
