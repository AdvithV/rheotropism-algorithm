"""Local-only command line for inspecting TIFFs and previewing ridge responses."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from .ridges import enhance_ridges
from .tiff_io import inspect_tiff, load_plane


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Local exploratory fungal image analysis; not validated tracking.")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("inspect", "ridges"):
        p = sub.add_parser(name)
        p.add_argument("file", type=Path)
        p.add_argument("--series", type=int, default=0)
        if name == "ridges":
            p.add_argument("--time", type=int, default=None)
            p.add_argument("--channel", type=int, default=None)
            p.add_argument("--output", type=Path, required=True)
            p.add_argument("--dark-filaments", action="store_true")
    args = parser.parse_args(argv)
    if args.command == "inspect":
        info = inspect_tiff(args.file, series_index=args.series)
        print(json.dumps(vars(info), indent=2))
    else:
        image = load_plane(args.file, series_index=args.series,
                           time_index=args.time, channel_index=args.channel)
        response = enhance_ridges(image, dark_filaments=args.dark_filaments)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        plt.imsave(args.output, response, cmap="gray", vmin=0, vmax=1)
        print(f"Saved exploratory ridge response locally: {args.output}")
        print("This is NOT a tip track, connectivity map, or rheotropism measurement.")


if __name__ == "__main__":
    main()
