"""CLI entry point for osmanli-tarih-cevirici."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any, Dict, List, Optional

from .engine import convert_hijri, convert_miladi, convert_rumi


def _emit(payload: Dict[str, Any], as_json: bool) -> None:
    if as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return
    for k, v in payload.items():
        if isinstance(v, dict):
            continue
        print(f"{k:<12}: {v}")


def _demo(as_json: bool) -> int:
    samples = [
        convert_rumi(1315),
        convert_rumi(1311, "Kanunuevvel", 21),
        convert_hijri(1246, "M", "gurre"),
        convert_hijri(1261, "Ca", "evahir"),
        convert_miladi("1923-10-29"),
    ]
    if as_json:
        print(json.dumps(samples, ensure_ascii=False, indent=2))
        return 0
    for i, item in enumerate(samples, 1):
        print(f"--- Ornek {i} ---")
        _emit(item, False)
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass
    parser = argparse.ArgumentParser(
        prog="osmanli-tarih",
        description="3 yonlu Osmanlica tarih cevirici (Hicri <-> Rumi <-> Miladi). Canli web: https://emanetarsiv.com/tarih/",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_h = sub.add_parser("hicri", help="Hicri Kameri -> Miladi ve Rumi")
    p_h.add_argument("args", nargs="+", help="[YIL] veya [GUN AY YIL] (orn. 1261 veya gurre M 1246)")
    p_h.add_argument("--json", action="store_true", help="JSON ciktisi")

    p_r = sub.add_parser("rumi", help="Rumi Mali -> Miladi ve Hicri")
    p_r.add_argument("args", nargs="+", help="[YIL] veya [GUN AY YIL] (orn. 1315 veya 21 Kanunuevvel 1311)")
    p_r.add_argument("--json", action="store_true", help="JSON ciktisi")

    p_m = sub.add_parser("miladi", help="Miladi (YYYY-AA-GG) -> Hicri ve Rumi")
    p_m.add_argument("iso_date", help="Miladi tarih (orn. 1923-10-29)")
    p_m.add_argument("--json", action="store_true", help="JSON ciktisi")

    p_d = sub.add_parser("demo", help="5 klasik Osmanli tarih ornegini gosterir")
    p_d.add_argument("--json", action="store_true", help="JSON ciktisi")

    ns = parser.parse_args(argv)
    try:
        if ns.cmd == "demo":
            return _demo(ns.json)
        if ns.cmd == "miladi":
            _emit(convert_miladi(ns.iso_date), ns.json)
            return 0
        if ns.cmd == "hicri":
            parts = ns.args
            if len(parts) == 1:
                _emit(convert_hijri(int(parts[0])), ns.json)
            elif len(parts) == 3:
                _emit(convert_hijri(int(parts[2]), parts[1], parts[0]), ns.json)
            else:
                raise ValueError("Kullanim: hicri YIL veya hicri GUN AY YIL")
            return 0
        if ns.cmd == "rumi":
            parts = ns.args
            if len(parts) == 1:
                _emit(convert_rumi(int(parts[0])), ns.json)
            elif len(parts) == 3:
                _emit(convert_rumi(int(parts[2]), parts[1], int(parts[0])), ns.json)
            else:
                raise ValueError("Kullanim: rumi YIL veya rumi GUN AY YIL")
            return 0
    except ValueError as exc:
        sys.stderr.write(f"Hata: {exc}\n")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
