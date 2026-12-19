import os
from pathlib import Path

class GrandmaTranslator:
    """Translate a cloud job into kitchen language."""
    def __init__(self, job, kitchen_image, payoff):
        self.job, self.kitchen_image, self.payoff = job, kitchen_image, payoff
    def explain(self):
        return f"Grandma, I'm a {self.job}: I {self.kitchen_image} so {self.payoff} — I label leftovers for the internet."

def main():
    line = GrandmaTranslator("cloud engineer", "rent invisible pantries to companies", "their photos never spoil").explain()
    assert "\n" not in line and len(line.split()) <= 25 and len(line) <= 200
    folder = Path("/output") if Path("/output").is_dir() else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)

if __name__ == "__main__":
    main()
