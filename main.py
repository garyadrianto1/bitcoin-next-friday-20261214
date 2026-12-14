"""Entry writer for the Bitcoin Next Friday make.fun bounty."""

import os
# Writability guard: probe the output directory before writing.
# If it cannot be created or written, fall back to the cwd.
# This only redirects the output location; entry bytes stay identical.
_probe_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(_probe_dir, exist_ok=True)
    _probe_path = os.path.join(_probe_dir, ".writability-probe")
    with open(_probe_path, "w", encoding="utf-8") as _probe_file:
        _probe_file.write("ok")
    os.remove(_probe_path)
except OSError:
    os.environ["MAKEFUN_OUTPUT_DIR"] = os.getcwd()

ENTRY_TEXT = (
    "BTC $46,240 on Friday 18 Dec 2026: post-hike ETF outflows of $238M "
    "in two days outweigh one relief week, pinning price under the "
    "$47,595 close."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
