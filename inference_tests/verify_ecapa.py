import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import voice_models as vm

SAMPLES = Path(__file__).parent / "samples" / "real"

model = vm.load_ecapa()

pairs = [
    (SAMPLES / "spk1_snt1.wav", SAMPLES / "spk1_snt2.wav", "same speaker"),
    (SAMPLES / "spk1_snt1.wav", SAMPLES / "spk2_snt1.wav", "different speaker"),
]

print("ECAPA-TDNN speaker verification (cosine similarity, threshold 0.25)")
for path_a, path_b, label in pairs:
    a = vm.load_audio(path_a).unsqueeze(0)
    b = vm.load_audio(path_b).unsqueeze(0)
    score, decision = model.verify_batch(a, b)
    print(f"{label:18s} {path_a.name} vs {path_b.name}: score={score.item():.4f} match={bool(decision.item())}")
