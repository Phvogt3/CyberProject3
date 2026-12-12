import random
import re
from pathlib import Path

import gradio as gr
import torch

import voice_models as vm

ROOT = Path(__file__).parent
ENROLL_DIR = ROOT / "enrollments"
ENROLL_DIR.mkdir(exist_ok=True)

VERIFY_THRESHOLD = 0.25
SPOOF_THRESHOLD = 0.5
PHRASE_THRESHOLD = 0.6
MIN_SECONDS = 1.0

WORDS = [
    "apple", "river", "garden", "yellow", "window", "pencil", "forest", "silver",
    "orange", "rocket", "candle", "bridge", "mountain", "pocket", "tiger", "violin",
    "planet", "basket", "winter", "harbor", "copper", "dragon", "lemon", "marble",
    "island", "jacket", "kitten", "ladder", "meadow", "button", "castle", "anchor",
]

print("Loading models...")
ECAPA = vm.load_ecapa()
AASIST = vm.load_aasist()
WHISPER = vm.load_whisper()
print("Models loaded.")


def enrolled_users():
    return sorted(p.stem for p in ENROLL_DIR.glob("*.pt"))


def load_audio(path):
    if path is None:
        raise gr.Error("No recording found. Record your voice first.")
    wav = vm.load_audio(path)
    if wav.shape[0] < MIN_SECONDS * 16000:
        raise gr.Error("Recording is too short. Speak for at least one second.")
    return wav


def enroll(name, s1, s2, s3):
    name = re.sub(r"[^a-zA-Z0-9_]", "", (name or "").strip().replace(" ", "_"))
    if not name:
        raise gr.Error("Enter a name using letters or numbers.")
    embeddings = [vm.ecapa_embedding(ECAPA, load_audio(s)) for s in (s1, s2, s3)]
    torch.save({"name": name, "embeddings": embeddings}, ENROLL_DIR / f"{name}.pt")
    users = enrolled_users()
    message = banner(f"{name} enrolled", "#154734")
    return message, gr.update(choices=users, value=name), None, None, None


def phrase_box(phrase):
    return (
        '<div style="border:2px solid #154734; border-radius:8px; padding:18px; text-align:center;">'
        '<div style="font-size:14px; opacity:0.7;">Read this phrase out loud</div>'
        f'<div style="font-size:30px; font-weight:600; margin-top:6px;">{phrase}</div>'
        '</div>'
    )


def new_challenge():
    phrase = " ".join(random.sample(WORDS, 4))
    return phrase, phrase_box(phrase)


def banner(text, color):
    return (
        f'<div style="background:{color}; color:white; border-radius:8px; padding:16px; '
        f'font-size:24px; font-weight:600; text-align:center;">{text}</div>'
    )


def phrase_match(expected, heard):
    expected_words = expected.lower().split()
    heard_words = re.sub(r"[^a-z\s]", " ", heard.lower()).split()
    hits = sum(1 for w in expected_words if w in heard_words)
    return hits / len(expected_words)


def login(name, phrase, recording):
    if not name:
        raise gr.Error("Choose an enrolled user.")
    if not phrase:
        raise gr.Error("No phrase found. Click New phrase.")
    wav = load_audio(recording)

    template = torch.load(ENROLL_DIR / f"{name}.pt")
    test_emb = vm.ecapa_embedding(ECAPA, wav)
    sims = [vm.cosine(test_emb, e) for e in template["embeddings"]]
    similarity = sum(sims) / len(sims)

    p_real = vm.aasist_bona_fide_prob(AASIST, wav)
    heard = vm.transcribe(WHISPER, wav)
    match = phrase_match(phrase, heard)

    verified = similarity >= VERIFY_THRESHOLD
    real = p_real >= SPOOF_THRESHOLD
    live = match >= PHRASE_THRESHOLD

    if not real or not live:
        decision = banner("Rejected: suspected fake or spoof", "#9b1c1c")
    elif not verified:
        decision = banner("Rejected: wrong person", "#b45309")
    else:
        decision = banner("Accepted", "#154734")

    details = (
        "| Check | Score | Min | Result |\n"
        "|---|---|---|---|\n"
        f"| Voice match | {similarity:.3f} | {VERIFY_THRESHOLD} | {'Pass' if verified else 'Fail'} |\n"
        f"| Real voice | {p_real:.3f} | {SPOOF_THRESHOLD} | {'Pass' if real else 'Fail'} |\n"
        f"| Phrase match | {match:.2f} | {PHRASE_THRESHOLD} | {'Pass' if live else 'Fail'} |\n\n"
        f"Asked for: {phrase}  \nHeard: {heard or '(nothing)'}  \n"
        "Models: ECAPA-TDNN (voice match), AASIST (real voice), Whisper (phrase match)"
    )
    new_phrase, new_box = new_challenge()
    return decision, details, new_phrase, new_box, None


def refresh_users():
    return gr.update(choices=enrolled_users())


BAYLOR_GREEN = gr.themes.Color(
    c50="#e7f0eb", c100="#c4dace", c200="#9cc1ae", c300="#6fa58a", c400="#3f7f60",
    c500="#154734", c600="#123d2d", c700="#0f3426", c800="#0c2a1f", c900="#092018",
    c950="#061611", name="baylor_green",
)

theme = gr.themes.Soft(
    primary_hue=BAYLOR_GREEN,
    neutral_hue="stone",
    radius_size="sm",
    font=[gr.themes.GoogleFont("Source Sans 3"), "sans-serif"],
).set(
    button_primary_background_fill="#154734",
    button_primary_background_fill_dark="#154734",
    button_primary_background_fill_hover="#1e5c44",
    button_primary_background_fill_hover_dark="#1e5c44",
    button_primary_text_color="white",
    button_primary_text_color_dark="white",
    color_accent="#154734",
)

CSS = ".gradio-container {max-width: 1100px !important; margin: auto;}"

RAW_MIC_JS = """
<script>
(() => {
  const md = navigator.mediaDevices;
  if (!md || !md.getUserMedia) return;
  const orig = md.getUserMedia.bind(md);
  md.getUserMedia = (c = {}) => {
    if (c.audio) {
      const a = typeof c.audio === "object" ? c.audio : {};
      c = { ...c, audio: { ...a, echoCancellation: false, noiseSuppression: false, autoGainControl: false } };
      console.log("[raw-mic] processing disabled", c.audio);
    }
    return orig(c);
  };
})();
</script>
"""

with gr.Blocks(title="Voice Authentication", theme=theme, css=CSS, head=RAW_MIC_JS) as demo:
    gr.Markdown("# Deepfake Resistant Voice Authentication\nDSC 4354 Project 3 | Phillip Vogt, Bryan Stuhr, Mason Pluard")

    with gr.Tab("Log in"):
        phrase_state = gr.State("")
        with gr.Row():
            with gr.Column(scale=1):
                user_in = gr.Dropdown(choices=enrolled_users(), label="Who are you?")
                phrase_display = gr.HTML()
                login_rec = gr.Audio(sources=["microphone"], type="filepath", format="wav", label="Your recording")
                with gr.Row():
                    login_btn = gr.Button("Log in", variant="primary", scale=3)
                    challenge_btn = gr.Button("New phrase", scale=1)
            with gr.Column(scale=1):
                decision_out = gr.HTML()
                details_out = gr.Markdown("Results will show here after you log in.")

    with gr.Tab("Enroll a new user"):
        gr.Markdown("Type your name, then record three short clips of 3 to 5 seconds in your normal voice.")
        name_in = gr.Textbox(label="Name", placeholder="First and last name")
        with gr.Row():
            rec1 = gr.Audio(sources=["microphone"], type="filepath", format="wav", label="Clip 1")
            rec2 = gr.Audio(sources=["microphone"], type="filepath", format="wav", label="Clip 2")
            rec3 = gr.Audio(sources=["microphone"], type="filepath", format="wav", label="Clip 3")
        enroll_btn = gr.Button("Enroll", variant="primary")
        enroll_out = gr.HTML()

    demo.load(new_challenge, None, [phrase_state, phrase_display])
    demo.load(refresh_users, None, user_in)
    challenge_btn.click(new_challenge, None, [phrase_state, phrase_display])
    login_btn.click(
        login,
        [user_in, phrase_state, login_rec],
        [decision_out, details_out, phrase_state, phrase_display, login_rec],
    )
    enroll_btn.click(enroll, [name_in, rec1, rec2, rec3], [enroll_out, user_in, rec1, rec2, rec3])

if __name__ == "__main__":
    demo.launch()
