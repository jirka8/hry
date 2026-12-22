#!/usr/bin/env python3
"""Složí pelhrimov/index.html ze šablony a mapových dat."""
from pathlib import Path

P = Path(__file__).resolve().parent.parent / "pelhrimov"
s = (P / "zdroj/sablona.html").read_text(encoding="utf-8")
s = s.replace("__DATA__", (P / "zdroj/mapa.json").read_text(encoding="utf-8"))
(P / "index.html").write_text(s, encoding="utf-8", newline="\n")
print("Hotovo: pelhrimov/index.html")
