# Design

Fill this in before writing the code for each requirement. Update it whenever the code changes.

## Architecture

Browser (Gradio UI) -> app.py -> preprocessing -> three checks -> decision -> result shown

| Component | File | Requirement | Status |
|---|---|---|---|
| Audio loading and preprocessing | voice_models.py | R7 | Started (resample, mono) |
| Verification model wrapper | voice_models.py | R2 | Built, needs testing |
| Spoof detection wrapper | voice_models.py | R3 | Built, needs testing |
| Speech-to-text for liveness | voice_models.py | R4 | Built, needs testing |
| Enrollment storage | enrollments/ | R1 | Built, needs testing |
| Decision logic | app.py | R5 | Built, needs testing |
| Web interface | app.py | R6 | Built, needs testing |

## Models

| Role | Model | Source | Input | Output |
|---|---|---|---|---|
| Verification | ECAPA-TDNN | speechbrain/spkrec-ecapa-voxceleb | 16 kHz mono audio | 192-dim embedding, cosine similarity |
| Spoof detection | AASIST | clovaai/aasist (ASVspoof 2019 LA) | 64,600 samples, 16 kHz | p(bona fide) |
| Liveness (speech-to-text) | [Whisper base.en] | [openai/whisper] | 16 kHz mono audio | transcript |

## Decision logic

Checks run on every login attempt:

1. Liveness: does the transcript match the challenge phrase? Threshold: [60% of words].
2. Spoof detection: is p(bona fide) at or above [0.5]?
3. Verification: is the average cosine similarity to the enrolled samples at or above [0.25]?

Outcome:

1. If check 1 or check 2 fails: Reject (suspected fake or spoof).
2. Else if check 3 fails: Reject (wrong person).
3. Else: Accept.

Reasoning for the order: [explain why fake checks come before identity].

## Data storage

1. Enrollment templates: [enrollments/<name>.pt] holding embeddings only.
2. enrollments/ is listed in .gitignore.
3. [Delete raw recordings after embedding?]

## Thresholds

| Threshold | Value | How it was chosen |
|---|---|---|
| Verification | [0.25] | [SpeechBrain default / tuned on N recordings] |
| Spoof | [0.5] | [default / tuned] |
| Phrase match | [0.6] | [chosen] |

## Decisions log

| Date | Decision | Reason | By |
|---|---|---|---|
| Nov 22 | Voice modality, ECAPA-TDNN + AASIST | Mature models with public weights; AASIST trained on ASVspoof (covered in L31) | Phillip |
| Nov 22 | Python 3.12 conda env, torch 2.8.0 | torch 2.8 has no Python 3.14 build | Phillip |
| Dec 1 | Gradio for the web interface | Built-in microphone recording, fastest path to a prototype | Phillip |
