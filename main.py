import os
from pathlib import Path
# calm fox entrypoint

LINE = (
    "Sorry I'm late, my group chat got possessed, the exorcist read one "
    "message, crossed himself, and left me to answer 214 demons alone."
)

def main():
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)

if __name__ == "__main__":
    main()
