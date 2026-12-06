# Tasks

Work one task at a time. Before starting, confirm the requirement and design sections it points to are filled in. Check it off only when its acceptance criteria pass.

Owners: PV = Phillip Vogt, BS = Bryan Stuhr, MP = Mason Pluard

## M1 Setup (Nov 22) - done

1. [x] Choose modality and models (PV)
2. [x] Environment and requirements.txt (PV)
3. [x] Inference test of both models (PV)
4. [x] GitHub repo and labor division (PV)
5. [x] Detection model write-up (BS)

## M2 Functional prototype (due Dec 6)

| # | Task | Req | Owner | Status |
|---|---|---|---|---|
| 1 | Answer open questions 1 to 3 in requirements.md | all | All | [ ] |
| 2 | Fill in design.md decision logic and thresholds | R5 | PV | [ ] |
| 3 | Move model loading into one module (models.py) | R2, R3 | PV | [ ] |
| 4 | Silence trimming in voice_models.py (load_audio) | R7 | BS | [ ] |
| 5 | Enrollment: record samples, save embeddings | R1 | BS | [ ] |
| 6 | Login: verification score against template | R2 | PV | [ ] |
| 7 | Login: AASIST score on login audio | R3 | PV | [ ] |
| 8 | Decision logic with three outcomes | R5 | PV | [ ] |
| 9 | Gradio UI with Enroll and Login tabs | R6 | MP | [ ] |
| 10 | Random phrase generation and display | R4 | MP | [ ] |
| 11 | Replay attack test, first results | R8 | MP | [ ] |
| 12 | Consent forms if needed | R9 | BS | [ ] |
| 13 | Demo video or screenshots: enrollment, login, rejected fake | M2 submission | All | [ ] |
| 14 | Short update on remaining tasks | M2 submission | PV | [ ] |

## M3 Final app and presentation (due Dec 12)

| # | Task | Req | Owner | Status |
|---|---|---|---|---|
| 1 | Speech-to-text phrase check | R4 | [ ] | [ ] |
| 2 | Error handling for every bad input | R7 | [ ] | [ ] |
| 3 | TTS and voice cloning attacks | R8 | [ ] | [ ] |
| 4 | Attack results table and failure analysis | R8 | [ ] | [ ] |
| 5 | Tune thresholds from test results | R2, R3 | [ ] | [ ] |
| 6 | README final: setup, citations, AI usage log | R9 | [ ] | [ ] |
| 7 | Presentation slides | Presentation | All | [ ] |
| 8 | Demo rehearsal: live enrollment and two attacks | Live demo | All | [ ] |
