#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.

Writes the two-sentence horror story to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and prints it.
"""
import os

ENTRY = "After my stroke, my memory agent compacted each day's audio into a morning brief, scrubbing noise and prompt injections. Today I played its quarantined clips: eighty blocked shutdown commands from a woman who insists she's my wife."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
