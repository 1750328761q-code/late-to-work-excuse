"""
Module for generating a funny one-line excuse for being late to work.
"""

import os

# Contest entry line (exactly 93 characters, single line with em dash)
entry_line = "Sorry I'm late \u2014 my alarm went off, I negotiated snooze terms, and somehow I signed a treaty."

def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(entry_line)

if __name__ == "__main__":
    main()
