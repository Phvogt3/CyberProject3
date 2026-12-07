import json
import sys
from pathlib import Path

import soundfile as sf
import torch
import torch.nn.functional as F
import torchaudio.functional as AF

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "aasist"))

AASIST_SAMPLES = 64600


def load_audio(path):
    wav, sr = sf.read(path, dtype="float32")
    if wav.ndim > 1:
        wav = wav.mean(axis=1)
    wav = torch.from_numpy(wav)
    if sr != 16000:
        wav = AF.resample(wav, sr, 16000)
    return wav


def load_ecapa():
    from huggingface_hub import snapshot_download
    from speechbrain.inference.speaker import SpeakerRecognition

    src = snapshot_download(
        "speechbrain/spkrec-ecapa-voxceleb",
        local_dir=str(ROOT / "pretrained_models" / "ecapa_src"),
    )
    return SpeakerRecognition.from_hparams(
        source=src,
        savedir=str(ROOT / "pretrained_models" / "ecapa_run"),
        overrides={"pretrained_path": src},
    )


def load_aasist():
    from models.AASIST import Model

    conf = json.load(open(ROOT / "aasist/config/AASIST.conf"))
    model = Model(conf["model_config"])
    weights = torch.load(ROOT / "aasist/models/weights/AASIST.pth", map_location="cpu")
    model.load_state_dict(weights)
    model.eval()
    return model


def load_whisper():
    import whisper

    return whisper.load_model("base.en")


def ecapa_embedding(model, wav):
    with torch.no_grad():
        emb = model.encode_batch(wav.unsqueeze(0))
    return emb.squeeze()


def cosine(a, b):
    return F.cosine_similarity(a, b, dim=0).item()

def trim_silence(wav, frame=400, thresh_db=-40):
    if wav.shape[0] < frame:
        return wav
    frames = wav[: wav.shape[0] // frame * frame].reshape(-1, frame)
    energy = frames.pow(2).mean(dim=1).clamp_min(1e-10)
    db = 10 * torch.log10(energy / energy.max())
    voiced = (db > thresh_db).nonzero()
    if len(voiced) == 0:
        return wav
    start = voiced[0].item() * frame
    end = (voiced[-1].item() + 1) * frame
    return wav[start:end]


def aasist_bona_fide_prob(model, wav):
    wav = trim_silence(wav)
    if wav.shape[0] < AASIST_SAMPLES:
        wav = wav.repeat(AASIST_SAMPLES // wav.shape[0] + 1)
    starts = range(0, wav.shape[0] - AASIST_SAMPLES + 1, 16000)
    batch = torch.stack([wav[s:s + AASIST_SAMPLES] for s in starts])
    with torch.no_grad():
        _, out = model(batch)
    return torch.softmax(out, dim=1)[:, 1].mean().item()


def transcribe(model, wav):
    result = model.transcribe(wav.numpy(), fp16=False, language="en")
    return result["text"].strip()
