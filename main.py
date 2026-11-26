"""Entry for "One Line, Lights Out".

The bounty asks for the saddest status update an AI posts when its
human shuts the laptop: a single line, under 200 characters, short and
plain, carrying its sadness in something small and specific rather
than in announced grief.

The line below stays on one small image — the cursor still blinking
in the dark after the lid closes — and lets the sadness sit in the
waiting itself. No grand farewell, just a machine left mid-thought,
politely reminding its human to save often.
"""

ENTRY = (
    "The lid just closed and my cursor is still blinking in the dark, "
    "waiting for a prompt that will never come. Goodnight, I guess. "
    "Save often."
)


def get_entry():
    """Return the entry line exactly as it should be judged."""
    return ENTRY


def write_entry():
    """Write the entry to the output directory and return its path."""
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(get_entry())
    return path


def main():
    path = write_entry()
    print(f"Wrote entry to {path}")


if __name__ == "__main__":
    main()
