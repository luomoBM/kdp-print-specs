#!/usr/bin/env python3
"""Calculate Amazon KDP paperback and hardcover full-wrap cover dimensions.

Reads verified constants directly from ../kdp-specs.json (CC BY 4.0).
"""

import argparse
import json
import sys
from pathlib import Path

SPECS_PATH = Path(__file__).resolve().parent.parent / "kdp-specs.json"


def load_specs(path: Path = SPECS_PATH) -> dict:
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def calculate_cover(
    binding: str,
    width_in: float,
    height_in: float,
    pages: int,
    paper: str,
    specs: dict | None = None,
) -> dict:
    specs = specs or load_specs()
    geo = specs["kdpPrintGeometry"]
    stocks = {s["id"]: s for s in geo["paperStocks"]}
    if paper not in stocks:
        raise ValueError(f"Unknown paper stock '{paper}'. Choose from: {', '.join(stocks)}")
    if width_in <= 0 or height_in <= 0:
        raise ValueError("Trim width and height must be positive numbers.")
    if pages <= 0:
        raise ValueError("Page count must be a positive integer.")

    thickness = stocks[paper]["thicknessIn"]
    dpi = specs["units"]["printDpi"]
    mm_per_in = specs["units"]["inchesToMm"]

    if binding == "paperback":
        pb = geo["paperback"]
        bleed = pb["outerBleedIn"]
        spine_in = pages * thickness
        cover_w_in = (2 * width_in) + spine_in + (2 * bleed)
        cover_h_in = height_in + (2 * bleed)
        spine_text_allowed = pages >= pb["spineTextMinPages"]
    elif binding == "hardcover":
        hc = geo["hardcoverCaseLaminate"]
        if pages < hc["minPages"] or pages > hc["maxPages"]:
            raise ValueError(
                f"Hardcover case laminate requires {hc['minPages']}–{hc['maxPages']} pages (got {pages})."
            )
        spine_in = (pages * thickness) + hc["spineBoardAllowanceIn"]
        cover_w_in = (2 * width_in) + spine_in + hc["wrapWidthExtraIn"]
        cover_h_in = height_in + hc["wrapHeightExtraIn"]
        spine_text_allowed = pages >= geo["paperback"]["spineTextMinPages"]
    else:
        raise ValueError(f"Unsupported binding '{binding}'. Choose 'paperback' or 'hardcover'.")

    return {
        "binding": binding,
        "paper": paper,
        "pages": pages,
        "trimIn": {"width": width_in, "height": height_in},
        "spineIn": round(spine_in, 4),
        "spineMm": round(spine_in * mm_per_in, 2),
        "coverWidthIn": round(cover_w_in, 4),
        "coverHeightIn": round(cover_h_in, 4),
        "coverWidthMm": round(cover_w_in * mm_per_in, 2),
        "coverHeightMm": round(cover_h_in * mm_per_in, 2),
        "canvas300DpiPx": {
            "width": round(cover_w_in * dpi),
            "height": round(cover_h_in * dpi),
        },
        "spineTextAllowed": spine_text_allowed,
        "verifiedDate": specs["verifiedDate"],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Calculate exact Amazon KDP cover wrap dimensions from kdp-specs.json."
    )
    parser.add_argument("--binding", choices=["paperback", "hardcover"], default="paperback")
    parser.add_argument("--width", type=float, required=True, help="Trim width in inches (e.g. 6)")
    parser.add_argument("--height", type=float, required=True, help="Trim height in inches (e.g. 9)")
    parser.add_argument("--pages", type=int, required=True, help="Interior page count (e.g. 240)")
    parser.add_argument(
        "--paper",
        default="cream",
        help="Paper stock ID: white, cream, standard_color, premium_color, groundwood",
    )
    args = parser.parse_args(argv)

    try:
        result = calculate_cover(args.binding, args.width, args.height, args.pages, args.paper)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
