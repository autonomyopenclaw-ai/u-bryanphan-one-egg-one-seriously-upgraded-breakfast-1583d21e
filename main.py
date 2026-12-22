#!/usr/bin/env python3
import os
import sys

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    # v1: Upgrade one plain egg with hot honey butter on toast
    entry = (
        "Fry one egg in butter, slide it onto toast, and drizzle hot honey "
        "over the top with a pinch of flaky salt — sweet, salty heat makes "
        "a plain egg craveable in minutes."
    )

    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(entry)

    print(f"Wrote {len(entry)} chars to {out_path}")

if __name__ == "__main__":
    main()