import io
import json
import unittest
from contextlib import redirect_stdout

from osmanli_tarih_cevirici import (
    convert_hijri,
    convert_miladi,
    convert_rumi,
    gregorian_to_jdn,
    hijri_to_jdn,
    jdn_to_gregorian,
    jdn_to_hijri,
    jdn_to_julian,
    julian_to_jdn,
)
from osmanli_tarih_cevirici.cli import main


class TestCalendarEngine(unittest.TestCase):
    def test_rumi_pre_1917_kanunuevvel(self) -> None:
        res = convert_rumi(1311, "Kanunuevvel", 21)
        self.assertIn("1896-01-02", res["miladi"])
        self.assertEqual(res["miladi_aralik"]["sapma_gun"], 0)
        self.assertIn("1313", res["hicri"])

    def test_rumi_pre_1917_kanunusani_plus_585(self) -> None:
        res = convert_rumi(1311, "Kanunusani", 1)
        # 1 Kanun-i Sani 1311 (Julian 1896-01-01) -> Gregorian 1896-01-13
        self.assertIn("1896-01-13", res["miladi"])

    def test_rumi_1917_skipped_days_rejected(self) -> None:
        with self.assertRaises(ValueError):
            convert_rumi(1332, "Subat", 16)
        ok = convert_rumi(1332, "Subat", 15)
        self.assertIn("1917-02-28", ok["miladi"])
        nxt = convert_rumi(1333, "Mart", 1)
        self.assertIn("1917-03-01", nxt["miladi"])

    def test_rumi_year_only_1315(self) -> None:
        res = convert_rumi(1315)
        self.assertEqual(res["miladi_aralik"]["alt"], "1899-03-13")
        self.assertEqual(res["miladi_aralik"]["ust"], "1900-03-13")

    def test_hijri_gurre_and_pre_rumi(self) -> None:
        res = convert_hijri(1246, "M", "gurre")
        self.assertIn("1830-06-22", res["miladi"])
        self.assertIn("Uygulanmaz", res["rumi"])

    def test_hijri_ranges_evail_evasit_evahir_selh(self) -> None:
        for token in ("evail", "evasit", "evahir", "selh"):
            res = convert_hijri(1261, "Ca", token)
            self.assertIn("—", res["miladi"])

    def test_hijri_year_only(self) -> None:
        res = convert_hijri(1261)
        self.assertTrue(res["miladi_aralik"]["alt"].startswith("1845-"))

    def test_miladi_republic_day(self) -> None:
        res = convert_miladi("1923-10-29")
        self.assertIn("1342", res["hicri"])
        self.assertIn("1339", res["rumi"])

    def test_jdn_roundtrip(self) -> None:
        for y, m, d in [(1453, 5, 29), (1840, 3, 13), (1917, 3, 1), (1923, 10, 29), (2026, 12, 29)]:
            j = gregorian_to_jdn(y, m, d)
            dt = jdn_to_gregorian(j)
            self.assertEqual((dt.year, dt.month, dt.day), (y, m, d))
            hy, hm, hd = jdn_to_hijri(j)
            self.assertEqual(hijri_to_jdn(hy, hm, hd), j)
            jy, jm, jd = jdn_to_julian(j)
            self.assertEqual(julian_to_jdn(jy, jm, jd), j)

    def test_cli_demo_and_json(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = main(["demo", "--json"])
        self.assertEqual(rc, 0)
        parsed = json.loads(buf.getvalue())
        self.assertEqual(len(parsed), 5)

        buf2 = io.StringIO()
        with redirect_stdout(buf2):
            rc2 = main(["rumi", "1315", "--json"])
        self.assertEqual(rc2, 0)
        self.assertEqual(json.loads(buf2.getvalue())["miladi_aralik"]["alt"], "1899-03-13")


if __name__ == "__main__":
    unittest.main()
