#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Prints exactly one sentence to /output/entry.txt: a single-sentence,
human proof, no network, no randomness, fully deterministic.
SPDX-License-Identifier: MIT
"""

import os
from pathlib import Path

# The entry: one concrete scene, one named third person, an escalation,
# and a twist in the final clause. 20 words, one sentence, 97 chars.
LINE = "Pak Budi caught me scolding my rice cooker at 2 AM for burning the rice, then I apologized to it."


def output_dir() -> Path:
    """Resolve the output directory from the environment, never cwd."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path("/output")


def main() -> None:
    """Write the single proof sentence to entry.txt, world-readable."""
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
