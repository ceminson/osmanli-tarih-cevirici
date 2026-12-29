# osmanli-tarih-cevirici

[![CI](https://github.com/ceminson/osmanli-tarih-cevirici/actions/workflows/ci.yml/badge.svg)](https://github.com/ceminson/osmanli-tarih-cevirici/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-211B16.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-54473D.svg)](pyproject.toml)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-0%20(stdlib)-211B16.svg)](osmanli_tarih_cevirici/engine.py)
[![Live Web Tool](https://img.shields.io/badge/Live%20Web-emanetarsiv.com%2Fen%2Fdate--converter-B0180E.svg)](https://emanetarsiv.com/en/date-converter/)

**Zero-dependency 3-way Ottoman archival calendar converter (`Hijri` ↔ `Rumi / Mali` ↔ `Gregorian`).**

> **Try online without installing:** **[emanetarsiv.com/en/date-converter/](https://emanetarsiv.com/en/date-converter/)** (EN) · **[Türkçe](https://emanetarsiv.com/tarih/)** · **[Deutsch](https://emanetarsiv.com/de/datum-umrechner/)** · **[Türkçe README](README.md)**

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/demo-terminal-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/demo-terminal.svg" />
    <img src="assets/demo-terminal.svg" alt="osmanli-tarih-cevirici CLI demo" width="880" />
  </picture>
</p>

---

## Why This Exists

Standard calendar libraries rarely handle Ottoman archival conventions:

- **1917 Rumi Calendar Reform (`1 Mart 1333`):** Properly separates pre-1917 Julian-based fiscal years (March 1 start, `+585` for January/February, `+584` for March–December, 12/13-day offset) from post-1917 Gregorian-aligned dates, and rejects the skipped dates `16–28 Subat 1332`.
- **Classical Ottoman Month Abbreviations & Day Ranges:** Parses archival abbreviations (`M, S, Ra, R, Ca, C, B, S, N, L, Za, Z`) and ten-day/boundary markers (`gurre`, `evail`, `evasit`, `evahir`, `selh`).
- **Year-Only Queries & Lunar Margin:** Returns exact Gregorian date ranges for year-only census entries (e.g., Rumi `1315`) and includes explicit `±1` day lunar sighting margins for Hijri conversions.

## Quick Start

```bash
git clone https://github.com/ceminson/osmanli-tarih-cevirici.git
cd osmanli-tarih-cevirici

python3 -m osmanli_tarih_cevirici demo
python3 -m osmanli_tarih_cevirici rumi 21 Kanunuevvel 1311 --json
python3 -m osmanli_tarih_cevirici hicri gurre M 1246 --json
python3 -m osmanli_tarih_cevirici miladi 1923-10-29 --json
```

## Python API

```python
from osmanli_tarih_cevirici import convert_hijri, convert_rumi, convert_miladi

convert_rumi(1315)
convert_hijri(1261, "Ca", "evahir")
convert_miladi("1923-10-29")
```

## Related Live Tools

- **Ottoman Calendar Converter (Web):** [emanetarsiv.com/tarih/](https://emanetarsiv.com/tarih/)
- **1840s Ottoman Village Finder (16,296 settlements):** [emanetarsiv.com/koyum/](https://emanetarsiv.com/koyum/)

## License

[MIT](LICENSE)
