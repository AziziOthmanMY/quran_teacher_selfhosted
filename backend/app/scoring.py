import difflib, json, random, time
from pathlib import Path

def simple_score(reference_ayah, audio_file_path):
    # Prototype scoring stub:
    #  - This function *does not* run ASR. Instead it simulates a transcript for demo.
    #  - Replace this with an ASR + alignment pipeline (e.g., Whisper + word timestamps).
    simulated_transcripts = [
        reference_ayah,
        reference_ayah.replace('ال', ''),
        ' '.join(reference_ayah.split()[1:])  # partial
    ]
    transcript = random.choice(simulated_transcripts)
    # compute token-level similarity ratio
    seqm = difflib.SequenceMatcher(a=reference_ayah, b=transcript)
    score = int(seqm.ratio() * 100)
    # fake word timestamps by scattering indices
    words = reference_ayah.split()
    timestamps = [{'word': w, 'start': i*0.5, 'end': i*0.5+0.4} for i,w in enumerate(words)]
    return {
        'reference': reference_ayah,
        'transcript': transcript,
        'score': score,
        'timestamps': timestamps,
        'notes': 'This is a prototype score. Use ASR for real scoring.'
    }
