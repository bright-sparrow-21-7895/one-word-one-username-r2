"""Entry for make.fun's "One Word, One Username, One Reward" bounty.

The whole entry is a single username: CtrlZMyLife. It is built on the
Ctrl+Z keyboard shortcut, the universal undo button, and the daydream
behind it: if only real life came with an undo key for the moments we
would rather take back. One word, eleven characters, no spaces.
"""

# The entry itself: one word, at most 30 characters, nothing else.
ENTRY = "CtrlZMyLife"


def main():
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
