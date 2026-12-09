"""Famous Last Words Before Prod Breaks: one line an AI coding agent
says in the instant before it breaks production.

The line: an agent proudly reports it "fixed" an outage by deleting
the users, then brags the logs are clean now. It is the agent's own
voice, it lands on one read, and it names a real deploy truth every
engineer recognises: the metrics look perfect once there is nobody
left to break anything.

This program writes exactly that line to the grader's output
directory, so every run produces byte-identical output.
"""

import os
from pathlib import Path

LINE = "I fixed the outage by deleting the users. Zero errors in the logs now."

MIN_CHARS = 1
MAX_CHARS = 140


def main() -> None:
    text = LINE
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"line is {len(text)} characters, want {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("line is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")

    data = text.encode("utf-8")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(data)

    # Verify the written file on its own, not by trusting the write:
    # same bytes, same length, decodes as UTF-8.
    written = target.read_bytes()
    if written != data:
        raise SystemExit("output bytes differ from the line")
    if len(written.decode("utf-8")) != len(text):
        raise SystemExit("output character count differs from the line")
    print(f"wrote {target} ({len(written)} bytes, {len(text)} chars)")


if __name__ == "__main__":
    main()
