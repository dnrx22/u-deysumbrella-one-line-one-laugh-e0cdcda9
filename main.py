"""One line, one laugh: write a single funny line to entry.txt.

Deterministic: writes the exact same bytes on every run.
Stdlib only, no network.
"""

import os

LINE = "I asked my Wi-Fi for a sign, and it disconnected."

MAX_CHARS = 120


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    line.encode("utf-8")  # raises if not valid UTF-8-encodable text


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    expected = (LINE + "\n").encode("utf-8")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Round-trip check: what landed on disk must be exactly the intended bytes.
    with open(path, "rb") as f:
        actual = f.read()
    if actual != expected:
        raise RuntimeError("entry.txt contents do not match the intended line")
    print(LINE)


if __name__ == "__main__":
    main()
