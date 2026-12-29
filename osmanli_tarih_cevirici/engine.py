"""Core JDN calendar conversion engine for Hijri, Rumi (Mali), and Gregorian dates.

Zero external dependencies (Python 3.9+ stdlib only).
"""

from __future__ import annotations

import datetime
from typing import Any, Dict, Optional, Tuple

TTK_URL = "https://www.ttk.gov.tr/tarih-cevirme-kilavuzu/"
LIVE_WEB_URL = "https://emanetarsiv.com/tarih/"

HICRI_AY_ADLARI = [
    "",
    "Muharrem",
    "Safer",
    "Rebiülevvel",
    "Rebiülahir",
    "Cemaziyelevvel",
    "Cemaziyelahir",
    "Receb",
    "Şaban",
    "Ramazan",
    "Şevval",
    "Zilkade",
    "Zilhicce",
]

HICRI_AY_RUMUZLARI = ["", "M", "S", "Ra", "R", "Ca", "C", "B", "Ş", "N", "L", "Za", "Z"]

HICRI_AYLAR: Dict[str, int] = {
    "m": 1, "muharrem": 1, "1": 1,
    "s": 2, "safer": 2, "2": 2,
    "ra": 3, "rebiulevvel": 3, "rebiülevvel": 3, "3": 3,
    "r": 4, "rebiulahir": 4, "rebiülahir": 4, "4": 4,
    "ca": 5, "cemaziyelevvel": 5, "5": 5,
    "c": 6, "cemaziyelahir": 6, "6": 6,
    "b": 7, "receb": 7, "recep": 7, "7": 7,
    "ş": 8, "saban": 8, "şaban": 8, "şa'ban": 8, "8": 8,
    "n": 9, "ramazan": 9, "9": 9,
    "l": 10, "sevval": 10, "şevval": 10, "10": 10,
    "za": 11, "zilkade": 11, "11": 11,
    "z": 12, "zilhicce": 12, "12": 12,
}

RUMI_AY_ADLARI: Dict[int, str] = {
    1: "Kanun-ı Sani (Ocak)",
    2: "Şubat",
    3: "Mart",
    4: "Nisan",
    5: "Mayıs",
    6: "Haziran",
    7: "Temmuz",
    8: "Ağustos",
    9: "Eylül",
    10: "Teşrin-i Evvel (Ekim)",
    11: "Teşrin-i Sani (Kasım)",
    12: "Kanun-ı Evvel (Aralık)",
}

RUMI_AYLAR: Dict[str, int] = {
    "mart": 3, "3": 3,
    "nisan": 4, "4": 4,
    "mayis": 5, "mayıs": 5, "5": 5,
    "haziran": 6, "6": 6,
    "temmuz": 7, "7": 7,
    "agustos": 8, "ağustos": 8, "8": 8,
    "eylul": 9, "eylül": 9, "9": 9,
    "tesrinievvel": 10, "teşrinievvel": 10, "tesrin-i evvel": 10, "teşrin-i evvel": 10, "ekim": 10, "10": 10,
    "tesrinisani": 11, "teşrinisani": 11, "tesrin-i sani": 11, "teşrin-i sani": 11, "kasim": 11, "kasım": 11, "11": 11,
    "kanunuevvel": 12, "kanunievvel": 12, "kanun-ı evvel": 12, "kanun-i evvel": 12, "aralik": 12, "aralık": 12, "12": 12,
    "kanunusani": 1, "kanunisani": 1, "kanun-ı sani": 1, "kanun-i sani": 1, "ocak": 1, "1": 1,
    "subat": 2, "şubat": 2, "2": 2,
}

TR_AYLAR = [
    "", "Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran",
    "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık",
]
TR_GUNLER = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]


def hijri_to_jdn(year: int, month: int, day: int) -> int:
    if not 1 <= month <= 12:
        raise ValueError(f"Gecersiz Hicri ay: {month}")
    if not 1 <= day <= 30:
        raise ValueError(f"Gecersiz Hicri gun: {day}")
    return (
        day
        + (295001 * (month - 1) + 9900) // 10000
        + (year - 1) * 354
        + (3 + 11 * year) // 30
        + 1948439
    )


def jdn_to_hijri(jdn: int) -> Tuple[int, int, int]:
    l_val = jdn - 1948440 + 10632
    n_val = (l_val - 1) // 10631
    l_val = l_val - 10631 * n_val + 354
    j_val = ((10985 - l_val) // 5316) * ((50 * l_val) // 17719) + (l_val // 5670) * ((43 * l_val) // 15238)
    l_val = (
        l_val
        - ((30 - j_val) // 15) * ((17719 * j_val) // 50)
        - (j_val // 16) * ((15238 * j_val) // 43)
        + 29
    )
    month = (24 * l_val) // 709
    day = l_val - (709 * month) // 24
    year = 30 * n_val + j_val - 30
    return year, month, day


def gregorian_to_jdn(year: int, month: int, day: int) -> int:
    datetime.date(year, month, day)  # validates calendar date
    a = (14 - month) // 12
    y = year + 4800 - a
    m = month + 12 * a - 3
    return day + (153 * m + 2) // 5 + 365 * y + y // 4 - y // 100 + y // 400 - 32045


def jdn_to_gregorian(jdn: int) -> datetime.date:
    a = jdn + 32044
    b = (4 * a + 3) // 146097
    c = a - (146097 * b) // 4
    d = (4 * c + 3) // 1461
    e = c - (1461 * d) // 4
    m = (5 * e + 2) // 153
    day = e - (153 * m + 2) // 5 + 1
    month = m + 3 - 12 * (m // 10)
    year = 100 * b + d - 4800 + (m // 10)
    return datetime.date(year, month, day)


def julian_to_jdn(year: int, month: int, day: int) -> int:
    if not 1 <= month <= 12 or not 1 <= day <= 31:
        raise ValueError(f"Gecersiz Julyen tarih: {year}-{month}-{day}")
    a = (14 - month) // 12
    y = year + 4800 - a
    m = month + 12 * a - 3
    jdn = day + (153 * m + 2) // 5 + 365 * y + y // 4 - 32083
    if jdn_to_julian(jdn) != (year, month, day):
        raise ValueError(f"Gecersiz Julyen tarih: {year}-{month}-{day}")
    return jdn


def jdn_to_julian(jdn: int) -> Tuple[int, int, int]:
    c = jdn + 32082
    d = (4 * c + 3) // 1461
    e = c - (1461 * d) // 4
    m = (5 * e + 2) // 153
    day = e - (153 * m + 2) // 5 + 1
    month = m + 3 - 12 * (m // 10)
    year = d - 4800 + (m // 10)
    return year, month, day


def jdn_to_rumi(jdn: int) -> str:
    dt = jdn_to_gregorian(jdn)
    if dt < datetime.date(1840, 3, 13):
        return "Uygulanmaz (Rumi takvim 13 Mart 1840 tarihinde resmen yururluge girdi)"
    if dt < datetime.date(1917, 3, 1):
        jy, jm, jd = jdn_to_julian(jdn)
        ry = jy - (585 if jm in (1, 2) else 584)
        return f"R. {jd} {RUMI_AY_ADLARI[jm]} {ry}"
    ry = dt.year - 584
    return f"R. {dt.day} {RUMI_AY_ADLARI[dt.month]} {ry}"


def format_tr(dt: datetime.date) -> str:
    return f"{dt.day} {TR_AYLAR[dt.month]} {dt.year} {TR_GUNLER[dt.weekday()]} ({dt.isoformat()})"


def parse_hicri_day(raw: str) -> Tuple[int, int, str]:
    key = raw.strip().lower().replace("'", "").replace("\u2019", "")
    if key in ("gurre", "gurre-i"):
        return 1, 1, "Gurre (1)"
    if key in ("evail",):
        return 1, 10, "Evail (1-10)"
    if key in ("evasit", "evasıt"):
        return 11, 20, "Evasıt (11-20)"
    if key in ("evahir",):
        return 21, 30, "Evahir (21-30)"
    if key in ("selh",):
        return 29, 30, "Selh (29/30)"
    d = int(key)
    if not 1 <= d <= 30:
        raise ValueError("Hicri gun 1-30 arasinda olmalidir.")
    return d, d, str(d)


def convert_hijri(year: int, month: Optional[str] = None, day: Optional[str] = None) -> Dict[str, Any]:
    """Convert Hijri date (or Hijri year range if month is omitted) to Gregorian and Rumi."""
    if not 1 <= year <= 1500:
        raise ValueError(f"Hicri yil 1-1500 arasinda olmalidir: {year}")

    if month is None:
        j1 = hijri_to_jdn(year, 1, 1)
        j2 = hijri_to_jdn(year + 1, 1, 1) - 1
        dt1, dt2 = jdn_to_gregorian(j1), jdn_to_gregorian(j2)
        return {
            "girdi": f"H. {year} yılı",
            "miladi": f"{format_tr(dt1)} — {format_tr(dt2)}",
            "miladi_aralik": {"alt": dt1.isoformat(), "ust": dt2.isoformat(), "sapma_gun": 1, "neden": "Hilal ruyeti +-1 gun"},
            "rumi": f"{jdn_to_rumi(j1)} — {jdn_to_rumi(j2)}" if dt2 >= datetime.date(1840, 3, 13) else jdn_to_rumi(j1),
            "not": "Hicri yil 354/355 gundur; hilal ruyetine gore +-1 gun sapma olabilir.",
            "canli_web": LIVE_WEB_URL,
            "ttk_kontrol": TTK_URL,
        }

    ay_key = month.strip().lower()
    if ay_key not in HICRI_AYLAR:
        raise ValueError(f"Taninmayan Hicri ay veya kisaltma: {month}")
    m = HICRI_AYLAR[ay_key]
    d1, d2, label = parse_hicri_day(day or "1")
    j1 = hijri_to_jdn(year, m, d1)
    dt1 = jdn_to_gregorian(j1)
    if d1 == d2:
        miladi = format_tr(dt1)
        rumi = jdn_to_rumi(j1)
        dt_alt = dt1 - datetime.timedelta(days=1)
        dt_ust = dt1 + datetime.timedelta(days=1)
    else:
        j2 = hijri_to_jdn(year, m, d2)
        dt2 = jdn_to_gregorian(j2)
        miladi = f"{format_tr(dt1)} — {format_tr(dt2)}"
        rumi = f"{jdn_to_rumi(j1)} — {jdn_to_rumi(j2)}" if dt2 >= datetime.date(1840, 3, 13) else jdn_to_rumi(j1)
        dt_alt = dt1 - datetime.timedelta(days=1)
        dt_ust = dt2 + datetime.timedelta(days=1)
    return {
        "girdi": f"H. {label} {HICRI_AY_ADLARI[m]} ({HICRI_AY_RUMUZLARI[m]}) {year}",
        "miladi": miladi,
        "miladi_aralik": {"alt": dt_alt.isoformat(), "ust": dt_ust.isoformat(), "sapma_gun": 1, "neden": "Hilal ruyeti +-1 gun"},
        "rumi": rumi,
        "not": "Hilal ruyeti farki nedeniyle Hicri donusumde +-1 gun sapma olabilir.",
        "canli_web": LIVE_WEB_URL,
        "ttk_kontrol": TTK_URL,
    }


def convert_rumi(year: int, month: Optional[str] = None, day: Optional[int] = None) -> Dict[str, Any]:
    """Convert Rumi (Mali) date (or year range if month is omitted) to Gregorian and Hijri."""
    if not 1256 <= year <= 1420:
        raise ValueError(f"Rumi yil 1256-1420 arasinda olmalidir: {year}")

    if month is None:
        if year < 1332:
            j1 = julian_to_jdn(year + 584, 3, 1)
            j2 = julian_to_jdn(year + 585, 3, 1) - 1
            not_str = "1917 oncesi Rumi yil 1 Mart'ta baslar (Ocak-Subat +585, Mart-Aralik +584)."
        elif year == 1332:
            j1 = julian_to_jdn(1916, 3, 1)
            j2 = gregorian_to_jdn(1917, 2, 28)
            not_str = "1332 yili 1917 takvim islahiyla 13 gun kisaltilarak 28 Subat 1917'de bitti."
        elif year == 1333:
            j1 = gregorian_to_jdn(1917, 3, 1)
            j2 = gregorian_to_jdn(1917, 12, 31)
            not_str = "1333 yili gecis yili olarak 10 ay surdu."
        else:
            j1 = gregorian_to_jdn(year + 584, 1, 1)
            j2 = gregorian_to_jdn(year + 584, 12, 31)
            not_str = "1918 sonrasi Rumi yil 1 Ocak'ta baslar (+584)."
        dt1, dt2 = jdn_to_gregorian(j1), jdn_to_gregorian(j2)
        h1, h2 = jdn_to_hijri(j1), jdn_to_hijri(j2)
        return {
            "girdi": f"R. {year} yılı",
            "miladi": f"{format_tr(dt1)} — {format_tr(dt2)}",
            "miladi_aralik": {"alt": dt1.isoformat(), "ust": dt2.isoformat(), "sapma_gun": 0, "neden": "Tam Rumi yil araligi"},
            "hicri": f"H. {h1[2]} {HICRI_AY_ADLARI[h1[1]]} {h1[0]} — H. {h2[2]} {HICRI_AY_ADLARI[h2[1]]} {h2[0]}",
            "not": not_str,
            "canli_web": LIVE_WEB_URL,
            "ttk_kontrol": TTK_URL,
        }

    ay_key = month.strip().lower()
    if ay_key not in RUMI_AYLAR:
        raise ValueError(f"Taninmayan Rumi ay: {month}")
    m = RUMI_AYLAR[ay_key]
    d = 1 if day is None else int(day)

    if year < 1333 or (year == 1333 and m in (1, 2)):
        if year == 1332 and m == 2 and d > 15:
            raise ValueError("16-28 Subat 1332 gunleri 1917 takvim islahiyla atlandi (15 Subat 1332 -> 1 Mart 1333).")
        jy = year + (585 if m in (1, 2) else 584)
        jdn = julian_to_jdn(jy, m, d)
        not_str = "1917 oncesi Julyen esasli Rumi takvim (+12/+13 gun farki uygulandi)."
        sapma = 1 if (year == 1332 and m == 2 and d == 15) else 0
    else:
        dt_g = datetime.date(year + 584, m, d)
        jdn = gregorian_to_jdn(dt_g.year, dt_g.month, dt_g.day)
        not_str = "1 Mart 1333 (1917) sonrasi Gregoryen gun/ay esitlenmis Rumi takvim."
        sapma = 1 if (year == 1333 and m == 3 and d <= 15) else 0

    dt = jdn_to_gregorian(jdn)
    hy, hm, hd = jdn_to_hijri(jdn)
    return {
        "girdi": f"R. {d} {RUMI_AY_ADLARI[m]} {year}",
        "miladi": format_tr(dt),
        "miladi_aralik": {
            "alt": (dt - datetime.timedelta(days=sapma)).isoformat(),
            "ust": (dt + datetime.timedelta(days=sapma)).isoformat(),
            "sapma_gun": sapma,
            "neden": "1917 takvim gecisi" if sapma else "Tam gun Rumi-Miladi donusum",
        },
        "hicri": f"H. {hd} {HICRI_AY_ADLARI[hm]} ({HICRI_AY_RUMUZLARI[hm]}) {hy}",
        "not": not_str,
        "canli_web": LIVE_WEB_URL,
        "ttk_kontrol": TTK_URL,
    }


def convert_miladi(iso_date: str) -> Dict[str, Any]:
    """Convert Gregorian ISO date (YYYY-MM-DD) to Hijri and Rumi."""
    dt = datetime.date.fromisoformat(iso_date.strip())
    jdn = gregorian_to_jdn(dt.year, dt.month, dt.day)
    hy, hm, hd = jdn_to_hijri(jdn)
    ha_y, ha_m, ha_d = jdn_to_hijri(jdn - 1)
    hu_y, hu_m, hu_d = jdn_to_hijri(jdn + 1)
    return {
        "girdi": format_tr(dt),
        "hicri": f"H. {hd} {HICRI_AY_ADLARI[hm]} ({HICRI_AY_RUMUZLARI[hm]}) {hy}",
        "hicri_aralik": {
            "alt": f"H. {ha_d} {HICRI_AY_ADLARI[ha_m]} {ha_y}",
            "ust": f"H. {hu_d} {HICRI_AY_ADLARI[hu_m]} {hu_y}",
            "sapma_gun": 1,
            "neden": "Hilal ruyeti +-1 gun",
        },
        "rumi": jdn_to_rumi(jdn),
        "not": "Hicri karsilikta hilal ruyeti nedeniyle +-1 gun sapma olabilir.",
        "canli_web": LIVE_WEB_URL,
        "ttk_kontrol": TTK_URL,
    }
