"""Hot Take entry: one unhedged line about AI coding agents.

Running this program writes the take to /output/entry.txt, where the
make.fun gate checks it (UTF-8, 1-199 characters) and the blind
pairwise judge compares it against the other takes.
"""

from pathlib import Path

TAKE = (
    "AI didn't replace programmers; it exposed them: the 10x engineer's "
    "trick was pasting the same Stack Overflow answer into every repo, "
    "because most of their job was already copy-paste with confidence."
)

DEST = Path("/output/entry.txt")
LIMIT = 199


def emit() -> None:
    # Revision (pass 2): never write a take the gate would reject —
    # fail loudly here instead of scoring a silent zero at the gate.
    if not 1 <= len(TAKE) <= LIMIT or not TAKE.strip():
        raise SystemExit(f"take is {len(TAKE)} chars; gate allows 1-{LIMIT}")
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(TAKE, encoding="utf-8")


if __name__ == "__main__":
    emit()
