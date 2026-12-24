"""Three-Minute Protein Bowl.

Writes the one plain-text recipe line (178 characters, within the
180-character gate) for the make.fun bounty "One Bowl, Five Minutes:
Best High-Protein Snack" to entry.txt in the output directory.
Standard library only; no network access.
"""

import os
import shutil

ENTRY = (
    "Whisk 3 eggs in a bowl, microwave 90 seconds; fold in 100g cottage "
    "cheese, top with cheddar, hot salsa, crushed tortilla chips and hot "
    "sauce—fluffy, molten, crunchy, 32g protein."
)


def main() -> None:
    """Write the recipe line to <output>/entry.txt."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clean only the contents of the output directory, never the
    # directory itself: the grader mounts it as a volume.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(ENTRY) <= 180
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
