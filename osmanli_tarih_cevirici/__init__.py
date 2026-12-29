"""Zero-dependency 3-way Ottoman archival calendar converter (Hijri <-> Rumi <-> Gregorian)."""

from .engine import (
    HICRI_AY_ADLARI,
    HICRI_AY_RUMUZLARI,
    RUMI_AY_ADLARI,
    convert_hijri,
    convert_miladi,
    convert_rumi,
    gregorian_to_jdn,
    hijri_to_jdn,
    jdn_to_gregorian,
    jdn_to_hijri,
    jdn_to_julian,
    jdn_to_rumi,
    julian_to_jdn,
)

__version__ = "0.1.0"
__all__ = [
    "__version__",
    "HICRI_AY_ADLARI",
    "HICRI_AY_RUMUZLARI",
    "RUMI_AY_ADLARI",
    "hijri_to_jdn",
    "jdn_to_hijri",
    "gregorian_to_jdn",
    "jdn_to_gregorian",
    "julian_to_jdn",
    "jdn_to_julian",
    "jdn_to_rumi",
    "convert_hijri",
    "convert_rumi",
    "convert_miladi",
]
