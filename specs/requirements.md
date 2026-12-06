# Requirements

Project: Deepfake-Resistant Voice Authentication (DSC 4354 Project 3)
Team: Phillip Vogt, Bryan Stuhr, Mason Pluard
Source: DSC_4354_Project_3 spec PDF (Nov 9, 2026)

Each requirement has an ID, a short statement, acceptance criteria, the rubric points it earns, and the milestone it is due by. Edit the acceptance criteria as decisions get made. A requirement is done only when every criterion is met and checked.

Milestones: M1 Setup (Nov 22, done), M2 Prototype (Dec 6), M3 Final app and demo (Dec 12)

## R1 Enrollment

A new user registers by recording several voice samples.

Acceptance criteria:
1. The user enters a name and records at least [3] samples of [3 to 5] seconds each.
2. The system stores a voice template for that user (embeddings only, no raw audio in the repo).
3. Recordings that are too short or empty are rejected with a clear message.
4. A new person can be enrolled live during the demo.

Rubric: part of Enrollment and identity verification (15 pts, final). Due: M2

## R2 Identity verification

At login, the system compares the new sample against the enrolled template and shows the score.

Acceptance criteria:
1. Uses a pretrained verification model (ECAPA-TDNN).
2. Displays the similarity score and the threshold on screen.
3. Threshold is a chosen, justified value: [0.25, SpeechBrain default, or tuned from our own tests].
4. A different enrolled person is rejected as "Reject (wrong person)".

Rubric: 5 pts (M2), 15 pts (final). Due: M2

## R3 Deepfake and spoof detection

The system checks whether the login audio is real speech using a trained model.

Acceptance criteria:
1. Uses AASIST with real pretrained weights (no rules or simulated output).
2. Displays the bona fide probability and the threshold.
3. Input judged fake produces "Reject (suspected fake or spoof)".
4. Model citation and a 1 to 2 paragraph explanation are in the README.
5. Optional: add a second, newer (2025 to 2026) detection model. Decision: [yes / no].

Rubric: 5 pts (M2), 20 pts (final). Due: M2

## R4 Liveness challenge

The system issues a random challenge that a pre-recorded fake cannot anticipate.

Acceptance criteria:
1. Each login shows a randomly generated phrase.
2. The system checks that the spoken audio contains that phrase (speech-to-text model: [Whisper]).
3. A phrase mismatch produces "Reject (suspected fake or spoof)".
4. A used phrase cannot be reused for the next attempt.

Rubric: progress at M2, 10 pts (final). Due: M3

## R5 Decision logic

Each login attempt produces exactly one of three outcomes.

Acceptance criteria:
1. Outcomes: Accept, Reject (wrong person), Reject (suspected fake or spoof).
2. Order of checks is documented in design.md and matches the code.
3. The reason for the decision is shown to the user.

Rubric: supports R2, R3, R4. Due: M2

## R6 Web interface

A browser-based app that runs locally with clear setup steps.

Acceptance criteria:
1. Framework: [Gradio].
2. Separate views for enrollment and login.
3. Records from the browser microphone.
4. Starts with one command documented in the README.

Rubric: part of 5 pts (M2). Due: M2

## R7 Reliability and error handling

Acceptance criteria:
1. Missing audio, short audio, unknown user, and missing challenge each show a clear error instead of crashing.
2. Audio of any sample rate or channel count is converted to 16 kHz mono.
3. [Silence trimming applied before scoring.]

Rubric: 5 pts (final). Due: M3

## R8 Attack evaluation

Measure how well the system resists realistic fake inputs.

Acceptance criteria:
1. Level 1 and 2 attacks (replayed recording) tested with first results by M2.
2. AI-generated voice attacks (TTS and cloned voice) tested by M3.
3. Results table: attack type, number of attempts, number detected, which check caught it.
4. Failure cases analyzed for the presentation.

Rubric: part of 5 pts (M2), 5 pts (presentation), 5 pts (live demo). Due: M2 and M3

## R9 Documentation and compliance

Acceptance criteria:
1. README has setup, run steps, model citations, and team labor division.
2. README has a short AI tool usage log.
3. All external code, models, datasets, and AI tools are credited.
4. No raw biometric data committed to GitHub.
5. Signed consent forms collected before recording anyone outside the team, if needed.

Rubric: required for all milestones. Due: M2

## Open questions

1. Verification threshold: keep 0.25 or tune it from our own recordings?
2. AASIST flagged 2 of 3 real test clips as fake. Do we lower the spoof threshold, trim silence, or add a second detector?
3. Do we need consent forms, or will only team members enroll?
4. Which TTS or cloning tool will we use for the AI voice attacks?
