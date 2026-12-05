# Viral AI One-Line Jokes (make.fun)
# Gate: /output/entry.txt is UTF-8 text of 1 to 280 characters,
# a single line. One original joke; a joke wins its pair when it
# is funnier: sharper surprise, truer observation, cleaner punch.
# Draft basis: the joke turns on the most human behaviour an AI
# could copy - passing the blame down the chain.

import os

ENTRY = 'Our AI finally passed the Turing test today - not by sounding human, but by blaming the intern for its own mistakes.'


def write_entry(text, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
