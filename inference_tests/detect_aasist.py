import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import voice_models as vm

SAMPLES = Path(__file__).parent / "samples"

model = vm.load_aasist()

print("AASIST spoof detection (ASVspoof 2019 LA weights)")
for path in sorted(SAMPLES.rglob("*.wav")):
    p_real = vm.aasist_bona_fide_prob(model, vm.load_audio(path))
    label = "BONA FIDE" if p_real >= 0.5 else "SPOOF"
    print(f"{path.name:22s} p(bona fide)={p_real:.4f} -> {label}")
