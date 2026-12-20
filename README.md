# KDP Print Specifications (Open Dataset)

Machine-readable Amazon KDP paperback, hardcover case-laminate, interior gutter margin, royalty threshold, and IngramSpark reference specifications — verified **2026-12-20** and released under **CC BY 4.0**.

- **Interactive docs & tables:** https://kdpfit.com/kdp-data
- **Canonical live JSON:** https://kdpfit.com/kdp-specs.json
- **Free browser-local cover calculator & PDF preflight fixer:** https://kdpfit.com/

## Contents

| File | Description |
|---|---|
| `kdp-specs.json` | Complete canonical dataset (`schemaVersion: 1.0.0`, 12 primary source links) |
| `data/paperback-trims.csv` | 16 paperback trim sizes with per-stock min/max page limits |
| `data/hardcover-trims.csv` | 5 hardcover case-laminate trim sizes (`75–550` pages) |
| `data/paper-stocks.csv` | 5 KDP paper stocks with thickness in inches and millimeters |
| `data/interior-gutter-margins.csv` | 5 page-count bands for inside gutter and outside bleed/no-bleed margins |
| `data/print-marketplaces.csv` | 8 print marketplaces with currencies and royalty split thresholds |
| `data/ebook-marketplaces.csv` | 9 eBook marketplaces with 70% royalty price ceilings |
| `data/royalty-cliff-benchmarks.csv` | 5 real-world book format royalty cliff benchmarks |
| `data/ingramspark-paper-stocks.csv` | 5 IngramSpark reference paper stocks (PPI & caliper) |
| `scripts/calculate_cover.py` | Zero-dependency Python CLI & library implementing the exact cover wrap formulas |

## Verified Cover Wrap Formulas

### Paperback

- **Spine width (in):** `pageCount * paperSpec.thicknessIn`
- **Full cover width (in):** `(2 * trimWidthIn) + spineWidthIn + (2 * 0.125)`
- **Full cover height (in):** `trimHeightIn + (2 * 0.125)`
- **Spine text minimum:** `79` pages (`0.0625 in` margin on each side, min `7 pt` font)
- **Outer bleed:** `0.125 in` (interior bleed is 3-sided outer only)

### Hardcover (Case Laminate)

- **Page range:** `75–550` pages (headbands at `121+` pages)
- **Spine width (in):** `(pageCount * paperSpec.thicknessIn) + 0.189`
- **Full cover width (in):** `(2 * trimWidthIn) + spineWidthIn + 1.576`
- **Full cover height (in):** `trimHeightIn + 1.418`

### Paper Stock Calipers

| ID | Stock | Thickness (in) | Thickness (mm) |
|---|---|---:|---:|
| `white` | White Paper (B&W) | `0.002252` | `0.0572` |
| `cream` | Cream Paper (B&W) | `0.002500` | `0.0635` |
| `standard_color` | Standard Color (White) | `0.002252` | `0.0572` |
| `premium_color` | Premium Color (White) | `0.002347` | `0.0596` |
| `groundwood` | Groundwood Paper (B&W) | `0.002350` | `0.0596` |

## Quick Usage (Python CLI)

No third-party dependencies required:

```bash
python3 scripts/calculate_cover.py --binding paperback --width 6 --height 9 --pages 240 --paper cream
```

Example output:

```json
{
  "binding": "paperback",
  "paper": "cream",
  "pages": 240,
  "trimIn": { "width": 6.0, "height": 9.0 },
  "spineIn": 0.6,
  "spineMm": 15.24,
  "coverWidthIn": 12.85,
  "coverHeightIn": 9.25,
  "coverWidthMm": 326.39,
  "coverHeightMm": 234.95,
  "canvas300DpiPx": { "width": 3855, "height": 2775 },
  "spineTextAllowed": true,
  "verifiedDate": "2026-12-20"
}
```

Hardcover example:

```bash
python3 scripts/calculate_cover.py --binding hardcover --width 6 --height 9 --pages 240 --paper white
```

## Attribution & License

Licensed under [CC BY 4.0](LICENSE). Suggested citation:

> KDPFit Open KDP Print Specifications (2026-12-20), https://kdpfit.com/kdp-data, licensed under CC BY 4.0.

## Independence Notice

KDPFit.com is an independent publishing tool and is not affiliated with, endorsed by, or sponsored by Amazon.com, Inc., Kindle Direct Publishing (KDP), or IngramSpark. Always double-check final dimensions against official platform previewers before publication.
