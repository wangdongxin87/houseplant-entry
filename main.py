"""One Line From a Houseplant That Has Given Up.

Draft thinking: a generic thirst joke is forgettable, so the plant
should sound quietly resigned rather than angry. The windowsill,
the dust, and an unreliable watering schedule are the specific
details every neglected houseplant owner will recognize.
"""

import os

# Final: "already" closes the door; dust-as-reliable-companion stings.
LINE = (
    "Don't bother watering me now — I've already made peace with "
    "the windowsill, and frankly the dust has been more "
    "consistent than you."
)

MAX_CHARS = 160


def main() -> None:
    # Normalize whitespace so the entry is exactly one clean line.
    line = " ".join(LINE.split())
    assert 0 < len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, limit {MAX_CHARS}"
    )
    assert "\n" not in line, "entry must stay on a single line"
    assert line == line.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
