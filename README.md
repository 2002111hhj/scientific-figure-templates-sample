# Scientific Figure Templates — free sample

**Free to try — run the sample, no key, no signup.** Two publication-ready matplotlib figure types, free. Part of a 12-template pack by AZU.

![Python](https://img.shields.io/badge/python-3.9%2B-0969da) ![matplotlib](https://img.shields.io/badge/matplotlib-300dpi-2da44e) ![License](https://img.shields.io/badge/sample-MIT-8250df)

## Before → after

**Before:** default matplotlib — tiny fonts, chartjunk spines, colors that die in print, PNG at screen dpi.
**After:** one import sets journal typography, a print-safe palette, despined axes, and exports **300 dpi PNG + vector PDF** every time.

## What's in this sample

| Figure | File | Use it for |
|---|---|---|
| Line + uncertainty band | `examples/fig01_line_band.png` | Time series with confidence / SD bands |
| Bar + error bars + significance | `examples/fig02_bar_error.png` | Group comparisons with `*` / `**` / `***` |

Four themes included in `figure_style.py`: `journal`, `nature`, `dark`, `mono`.

## Run it

```bash
pip install matplotlib
python make_figures.py          # journal theme
python make_figures.py nature   # or dark / mono
```

Sample data lives in `data/` (`example_timeseries.csv`, `example_groups.csv`) — replace the columns with your own measurements, keep the headers.

## Full pack

The complete pack has **12 figure types** (heatmap, volcano, forest, ROC, violin, ridgeline, multipanel…) × 4 themes with sample data:

- **Scientific Figure Templates — $5:** https://azuhanjun.gumroad.com/l/nthnzo
- **Scientific Figures + GIS Bundle — $9** (templates + Shoreprint tide-verified satellite stories + field-log app): https://azuhanjun.gumroad.com/l/rqlky

## License

This free sample is MIT-licensed — use it in your papers, theses, and slides. The full pack is a paid product; please don't redistribute it.

By AZU — https://2002111hhj.github.io/
