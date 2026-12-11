#!/usr/bin/env python3
"""Write the honest restart-required popup line to entry.txt."""

import os
from pathlib import Path


ENTRY = (
    'Restart required in 10s to move the Mute button 4px left and re-pin News; '
    'your unsaved 4-hour deck is fine, unless you trusted "Remind Me Later" '
    'yesterday too. [Restart Now] [Also Now]'
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # No trailing newline: the entry is exactly one line of text.
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
