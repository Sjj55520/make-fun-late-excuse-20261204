from os import environ
from pathlib import Path

EXCUSE = "Sorry I'm late—my calendar invited me to a meeting about meetings, and the exit required a password I set in 2019."


def deliver() -> str:
    text = " ".join(EXCUSE.strip().split())
    target = Path(environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return text


if __name__ == "__main__":
    print(deliver())
