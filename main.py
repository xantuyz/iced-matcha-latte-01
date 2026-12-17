#!/usr/bin/env python3
"""Write one short iced matcha latte recipe, in grams, to entry.txt."""

import os
import sys
from pathlib import Path

LINES = (
    "Iced matcha latte: 4 g ceremonial matcha, 45 g water, "
    "160 g milk, 10 g honey.",
    "Sift matcha into a bowl, add water at 75\u00b0C, and whisk in an "
    "M motion for 20 seconds until smooth and lightly foamy. "
    "Stir in the honey while warm.",
    "Fill a glass with ice, add the milk, then pour the matcha slowly "
    "over the ice to layer it on top. Stir, then drink.",
    "Tip: use 75\u00b0C water, never boiling; boiling water makes "
    "matcha bitter and dull.",
)

RECIPE = "\n".join(LINES) + "\n"


def output_dir():
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    from_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if from_env:
        return Path(from_env)
    return Path("/output")


REQUIRED = (
    "4 g ceremonial matcha",
    "45 g water",
    "160 g milk",
    "10 g honey",
    "whisk",
    "layer",
    "75\u00b0C",
)


def check_recipe(text):
    if not 1 <= len(text) <= 500:
        raise ValueError(f"entry.txt must be 1-500 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry.txt must not be only whitespace")
    missing = [part for part in REQUIRED if part not in text]
    if missing:
        raise ValueError(f"recipe is missing: {', '.join(missing)}")


def main():
    check_recipe(RECIPE)
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")
    written = target.read_bytes()
    if written != RECIPE.encode("utf-8"):
        raise ValueError("entry.txt read-back does not match the recipe")
    check_recipe(written.decode("utf-8"))


if __name__ == "__main__":
    main()
