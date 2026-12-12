"""The funniest one-line thing a laptop said before dying.

Battery at 1%, screen flickering, fan screaming. The laptop does not
beg for its charger — it files its resignation. It was never short on
charge; it was short on patience for the 47 Chrome tabs.
"""

import os

LINE = "Tell my charger I tried: 47 tabs, one update, a fan screaming since Tuesday. This isn't death. It's resignation."

PRIMARY_PATH = "/output/entry.txt"
FALLBACK_PATH = os.path.join("output", "entry.txt")


def write_line(path):
    """Write the line (plus a trailing newline) to path, creating dirs."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, limit is 120"
    try:
        write_line(PRIMARY_PATH)
    except OSError:
        # /output is not writable here (running by hand): fall back local.
        write_line(FALLBACK_PATH)
    print(LINE)


if __name__ == "__main__":
    main()
