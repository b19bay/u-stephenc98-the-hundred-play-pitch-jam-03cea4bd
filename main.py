"""The Hundred-Play Pitch Jam — make.fun entry.

Writes entry.txt (UTF-8): exactly four lines — Name, Hook, Core loop,
Why replay — to MAKEFUN_OUTPUT_DIR (default /output).
Never reads /input. Deterministic: same bytes on every run.
"""

# Measured from entry.txt: 516 chars, 521 bytes, 98 words, exactly 4 lines.
# Gate 1-800 chars, <=120 words, exactly 4 lines; target band 500-750 chars.

import os

ENTRY = """SEVEN BELLS
You are the last bell-ringer in a town that forgets itself at midnight, and every bell you ring brings one street — its shops, its people, its name — back.
In the first 30 seconds you sprint up 64 chapel steps, grab the rope with both hands while the fog rolls in from the marsh, and the town crier shouts 'Ring seven before the fog eats the square!'
Each run the fog swallows 7 different streets and hides 3 bells behind locked doors, so the route, the bells, and the 3-minute race to dawn never repeat."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
