"""Entrypoint script that writes the required status line to entry.txt."""
# Entry validated: output is 1-200 chars, one line, deterministic.

import os
from pathlib import Path

LINE = "We must delay the release by two years because the final boss refuses to cross the arena threshold until human resources addresses his grievances regarding our physics engine."


def main():
    content = f"{LINE}\n"

    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Content must be between 1 and 200 characters and not solely whitespace.")

    output_dir_str = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_dir = Path(output_dir_str)
    output_dir.mkdir(parents=True, exist_ok=True)

    out_file = output_dir / "entry.txt"
    out_file.write_text(content, encoding="utf-8")

    if output_dir_str != "/output":
        try:
            fallback_dir = Path("/output")
            fallback_dir.mkdir(parents=True, exist_ok=True)
            (fallback_dir / "entry.txt").write_text(content, encoding="utf-8")
        except Exception:
            pass

    print(f"{out_file}: {len(content)} characters")


if __name__ == "__main__":
    main()
