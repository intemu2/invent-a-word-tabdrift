"""Invent a Word We Need - Tabdrift entry for Firt / intemu2.

Tabdrift: drifting across open browser tabs without finishing the task
that started them.

The program is deliberately offline and dependency-free: it only writes
that one line to /output/entry.txt, with no trailing newline or space.
"""

from pathlib import Path

ENTRY = "Tabdrift: drifting across open browser tabs without finishing the task that started them."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    # Read back and prove the gate before exiting: exactly 89 characters,
    # 89 UTF-8 bytes, one line, no trailing newline or whitespace. If the
    # file ever holds anything else, fail loudly instead of shipping it.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if len(written) != 89 or len(written.encode("utf-8")) != 89:
        raise ValueError("entry.txt must hold exactly 89 characters")
    if written != ENTRY or "\n" in written:
        raise ValueError("entry.txt must hold exactly the Tabdrift line")


if __name__ == "__main__":
    main()
