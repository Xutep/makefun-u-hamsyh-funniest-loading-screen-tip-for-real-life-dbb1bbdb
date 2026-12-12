"""Write one loading screen tip for surviving everyday adult life.

The tip is a single sentence in loading screen voice: second person,
short, fake-helpful, with one clean turn at the end. It is written to
/output/entry.txt, where the bounty harness reads it.
"""

import os

TIP = (
    "Tip: Restock the toilet paper before the last roll; "
    "that final square isn't a supply, it's a countdown."
)


def output_path():
    """Return the harness output path, falling back to ./output locally."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        return os.path.join(env_dir, "entry.txt")
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main():
    words = TIP.replace(";", " ").split()
    assert len(words) <= 25, f"tip has {len(words)} words, over the 25-word limit"
    assert 1 <= len(TIP) <= 160, f"tip has {len(TIP)} characters, outside 1-160"
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TIP + "\n")
    print(TIP)
    print(f"({len(words)} words, {len(TIP)} characters, written to {path})")


if __name__ == "__main__":
    main()
