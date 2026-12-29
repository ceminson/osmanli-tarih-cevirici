# osmanli-tarih-cevirici

[![CI](https://github.com/ceminson/osmanli-tarih-cevirici/actions/workflows/ci.yml/badge.svg)](https://github.com/ceminson/osmanli-tarih-cevirici/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-211B16.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-54473D.svg)](pyproject.toml)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-0%20(stdlib)-211B16.svg)](osmanli_tarih_cevirici/engine.py)
[![Canli Web Araci](https://img.shields.io/badge/Canli%20Web-emanetarsiv.com%2Ftarih-B0180E.svg)](https://emanetarsiv.com/tarih/)

**Sıfır bağımlılıklı, 3 yönlü Osmanlıca arşiv tarih çevirici (Hicri Kameri ↔ Rumi Mali ↔ Miladi Gregoryen).**

> **Kurulum yapmadan tarayıcıda deneyin:** **[emanetarsiv.com/tarih/](https://emanetarsiv.com/tarih/)** (TR) · **[Date Converter](https://emanetarsiv.com/en/date-converter/)** (EN) · **[Datum-Umrechner](https://emanetarsiv.com/de/datum-umrechner/)** (DE) · **[English README](README.en.md)**

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/demo-terminal-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/demo-terminal.svg" />
    <img src="assets/demo-terminal.svg" alt="osmanli-tarih-cevirici CLI demo" width="880" />
  </picture>
</p>

---

## Neyi Çözer?

Osmanlı belgelerinde (nüfus cüzdanları, tapu senetleri, fermanlar, mezar taşları, salnameler) karşılaşılan üç klasik takvim tuzağını tek pakette çözer:

1. **1 Mart 1333 (1917) Rumi Takvim Islahı:** 1917 öncesinde Rumi yıl 1 Mart'ta başlar (Ocak-Şubat aylarında `+585`, Mart-Aralık aylarında `+584`) ve Jülyen esaslı `+12/+13` gün farkı uygulanır. 16-28 Şubat 1332 atlanan günleri otomatik yakalanır.
2. **Osmanlı Arşiv Ay Rumuzları ve Gün Dilimleri:** `M, S, Ra, R, Ca, C, B, Ş, N, L, Za, Z` kısaltmaları ile `gurre` (1), `evail` (1-10), `evasit` (11-20), `evahir` (21-30) ve `selh` (29/30) aralıkları eksiksiz çözümlenir.
3. **Yalnız Yıl Girişi ve Hilal Rüyeti Aralığı:** Nüfus kayıtlarında yalnızca `1315` gibi yıl varsa tüm Miladi başlangıç–bitiş aralığını verir; Hicri dönüşümlerde hilal gözlemi farkı (`±1` gün) şeffafça belirtilir.

---

## 10 Saniyede Kullanım

Harici paket gerekmez (`Python 3.9+` standart kütüphanesi):

```bash
git clone https://github.com/ceminson/osmanli-tarih-cevirici.git
cd osmanli-tarih-cevirici

# 5 klasik ornekle canli demo
python3 -m osmanli_tarih_cevirici demo

# Rumi yil araligi (ornegin nufus cuzdaninda 1315)
python3 -m osmanli_tarih_cevirici rumi 1315

# 1917 oncesi tam Rumi tarih
python3 -m osmanli_tarih_cevirici rumi 21 Kanunuevvel 1311

# Hicri gurre / evahir / tek harfli ay rumuzu
python3 -m osmanli_tarih_cevirici hicri gurre M 1246 --json
python3 -m osmanli_tarih_cevirici hicri evahir Ca 1261

# Miladi -> Hicri & Rumi
python3 -m osmanli_tarih_cevirici miladi 1923-10-29
```

Paket olarak kurmak isterseniz:

```bash
pip install -e .
osmanli-tarih rumi 1315
```

---

## Python API

```python
from osmanli_tarih_cevirici import convert_hijri, convert_rumi, convert_miladi

print(convert_rumi(1311, "Kanunuevvel", 21)["miladi"])
# 2 Ocak 1896 Perşembe (1896-01-02)

print(convert_hijri(1246, "M", "gurre")["miladi"])
# 22 Haziran 1830 Salı (1830-06-22)

print(convert_miladi("1923-10-29")["rumi"])
# R. 29 Teşrin-i Evvel (Ekim) 1339
```

---

## Desteklenen Kısaltmalar

| Hicri Rumuz | Ay Adı | Rumi Ay | Bugünkü Karşılığı |
|---|---|---|---|
| `M` | Muharrem | Mart | Mart |
| `S` | Safer | Nisan – Eylül | Nisan – Eylül |
| `Ra` / `R` | Rebiülevvel / Rebiülahir | Teşrin-i Evvel | Ekim |
| `Ca` / `C` | Cemaziyelevvel / Cemaziyelahir | Teşrin-i Sani | Kasım |
| `B` / `Ş` / `N` | Receb / Şaban / Ramazan | Kanun-ı Evvel | Aralık |
| `L` / `Za` / `Z` | Şevval / Zilkade / Zilhicce | Kanun-ı Sani / Şubat | Ocak / Şubat (`+585`, 1917 öncesi) |

---

## Canlı Web Araçları

- **Osmanlıca Tarih Çevirici (Web):** [emanetarsiv.com/tarih/](https://emanetarsiv.com/tarih/)
- **1840'larda Köyünüzün Eski Adı (16.296 yerleşim):** [emanetarsiv.com/koyum/](https://emanetarsiv.com/koyum/)
- **Belge Okuma Masası:** [emanetarsiv.com/okuma/](https://emanetarsiv.com/okuma/)

## Lisans

[MIT](LICENSE)
