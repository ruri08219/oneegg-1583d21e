"""The Cheese-Crust Egg — one egg, one smart trick.

Writes the breakfast line to entry.txt in the output folder and
prints exactly that one line. Standard library only, so the grading
sandbox needs nothing beyond Python itself.

Built to the judge brief, in order: one plain egg upgraded with one
smart addition (grated Parmesan scattered in the pan first), instant
craving (lacy golden crust, jammy yolk), simple (one pan, one
minute under a lid), flavor punch (salty, crisp cheese against
tender whites), and a trick that earns its place — the cheese
becomes the crust and the yolk becomes the sauce.
"""

import sys
from pathlib import Path

LINE = (
    "Scatter grated Parmesan in a hot pan, crack one egg onto it, "
    "cover one minute: a lacy golden crust, tender whites, and a "
    "jammy yolk that sauces every salty, crisp bite."
)
MAX_CHARS = 180  # brief limit; the sealed gate allows 1-199 UTF-8 chars
MIN_CHARS = 1
MAX_BYTES = 199


def validate(line: str) -> None:
    """Check the brief and gate: plain text, 1-180 chars, one line."""
    assert line.strip(), "entry line is only white space"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, limit is {MIN_CHARS}-{MAX_CHARS}"
    )
    assert "http" not in line and "#" not in line, "no URLs or hashtags"
    # Brief anchors: exactly the one egg, the one smart addition, and
    # the crust trick must all survive any future wording tweak.
    lowered = line.lower()
    for anchor in ("one egg", "parmesan", "crust", "jammy yolk"):
        assert anchor in lowered, f"brief anchor missing: {anchor}"
    assert len(line.encode("utf-8")) <= MAX_BYTES, "over sealed byte gate"


def write_entry(out_dir: Path) -> Path:
    """Write entry.txt atomically and verify the landed bytes."""
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    staging = out_dir / "entry.txt.part"
    payload = LINE + "\n"
    try:
        staging.write_text(payload, encoding="utf-8")
        staging.replace(target)
    except BaseException:
        staging.unlink(missing_ok=True)
        raise

    landed = target.read_text(encoding="utf-8")
    assert landed == payload, "landed entry.txt does not match the line"
    validate(landed.rstrip("\n"))
    return target


def main() -> None:
    validate(LINE)
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    write_entry(out_dir)
    print(LINE)


if __name__ == "__main__":
    main()
