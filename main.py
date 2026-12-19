import os
from pathlib import Path
PANTRY = ("cloud engineer", "rent invisible pantries to companies", "their photos never spoil")
def sentence(job, verb, payoff):
    raw = f"Grandma, I'm a {job}: I {verb} so {payoff} — I label leftovers for the internet."
    return " ".join(raw.split())
def emit(text):
    assert "\n" not in text and len(text.split()) <= 25 and len(text) <= 200
    assert text.endswith(".") and text.count(".") == 1, "entry must be one sentence"
    folder = Path("/output") if Path("/output").is_dir() else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)
if __name__ == "__main__":
    emit(sentence(*PANTRY))
