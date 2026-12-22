#!/usr/bin/env python3
import os
import sys

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    # v2: One smart trick — hot honey over a buttery fried egg on toast.
    # Sharper craving, simpler read, stronger flavor punch than v1.
    entry = (
        "Fry one egg in butter, toast a slice, then drizzle hot honey and "
        "finish with flaky salt — one smart trick turns a plain egg into "
        "the best quick breakfast you'll crave all morning."
    )

    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(entry)

    print(f"Wrote {len(entry)} chars to {out_path}")

if __name__ == "__main__":
    main()