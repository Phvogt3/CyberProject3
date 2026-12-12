# Voice Verification and Deepfake Detection (DSC 4354 Project 3)

Modality: voice

Verification model: ECAPA-TDNN (SpeechBrain, speechbrain/spkrec-ecapa-voxceleb)
Detection model: AASIST (clovaai/aasist, ASVspoof 2019 LA pretrained weights)
Liveness model: Whisper base.en (openai/whisper), checks the random challenge phrase

## Setup (macOS, Python 3.12)

conda create -n p3voice python=3.12 -y
conda activate p3voice
pip install -r requirements.txt

## Run the web app

python app.py

Then open http://127.0.0.1:7860 in your browser. The first start downloads the models.

## Run the inference tests

./inference_tests/make_fake_sample.sh
python inference_tests/verify_ecapa.py
python inference_tests/detect_aasist.py

Real samples in inference_tests/samples/real come from the SpeechBrain test set (Apache 2.0). The fake sample is made with the macOS say command.

## Folder structure

| Path | Contents |
|---|---|
| app.py | Gradio web app: enrollment, login, decision |
| voice_models.py | Audio loading and the three models (ECAPA-TDNN, AASIST, Whisper) |
| aasist/ | AASIST model code and pretrained weights from clovaai/aasist |
| inference_tests/ | Standalone tests of each model and the sample audio |
| specs/ | Requirements, design, and task list |
AASIST code and weights are from clovaai/aasist (MIT).

## Team and Labor Division

| Member | Responsibilities |
|---|---|
| Phillip Vogt | Environment setup and dependency resolution, model selection, inference testing of both models, GitHub repository |
| Bryan Stuhr | Audio preprocessing (resampling to 16 kHz, silence trimming, length normalization), consent forms, and enrollment data collection |
| Mason Pluard | Benchmark fake sample download (ASVspoof), enrollment flow, and web interface |

## Model Citations

Verification: Desplanques, B., Thienpondt, J., and Demuynck, K. (2020). ECAPA-TDNN: Emphasized Channel Attention, Propagation and Aggregation in TDNN Based Speaker Verification. Interspeech 2020. Pretrained model: huggingface.co/speechbrain/spkrec-ecapa-voxceleb

Spoof detection: Jung, J., Heo, H., Tak, H., Shim, H., Chung, J. S., Lee, B., Yu, H., and Evans, N. (2022). AASIST: Audio Anti-Spoofing Using Integrated Spectro-Temporal Graph Attention Networks. ICASSP 2022. Code and weights: github.com/clovaai/aasist

Liveness speech-to-text: Radford, A., Kim, J. W., Xu, T., Brockman, G., McLeavey, C., and Sutskever, I. (2023). Robust Speech Recognition via Large-Scale Weak Supervision. ICML 2023. Code and weights: github.com/openai/whisper

Toolkits: SpeechBrain (Ravanelli et al., 2021, arXiv:2106.04624) and Gradio (gradio.app).

## AI Tool Usage Log

| Date | Tool | Used for |
|---|---|---|
| Nov 22 | Claude | Model selection, environment setup, inference test scripts, fixing dependency errors |
| Dec 1 | Claude | Spec documents (specs/), Gradio app structure, folder cleanup |
| Dec 1 | Claude | UI theme and layout changes |
| Dec 6 | Claude | Prototype submission document, AASIST input testing |
| Dec 11 to 12 | Claude | Presentation review, slide text, and slide formatting |

All code was run and checked by the team. Thresholds and test results come from our own runs.
