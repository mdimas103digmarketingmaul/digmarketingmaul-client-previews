"""Writes every generated page, and points the navbar/footer links of home, qris and ekosistem to them.
Run:  python3 hijra-bank/halaman/build/build.py"""
import sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from lib import ROOT, relink
from lainnya import PAGES

for slug, html in PAGES.items():
    f = ROOT / slug / 'index.html'
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html)
for p in ('home', 'ekosistem', 'qris'):
    f = ROOT / p / 'index.html'
    s = f.read_text()
    n = relink(s) if p != 'qris' else relink(s.replace('href="./" aria-current="page"', 'href="__QRIS__"')).replace('href="__QRIS__"', 'href="./" aria-current="page"')
    if n != s:
        f.write_text(n)
print(len(PAGES), 'halaman:', ', '.join(PAGES))
