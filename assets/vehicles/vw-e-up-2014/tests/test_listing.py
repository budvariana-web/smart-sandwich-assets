import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
page = (root / 'index.html').read_text(encoding='utf-8')
js = (root / 'assets' / 'app.js').read_text(encoding='utf-8')
for required in ('cr:{', 'ru:{', 'tr:{', 'sq:{', 'en:{'):
    assert required in js, f'missing locale {required}'
for required in ('languageSelect', 'tel:+38267354112', 'https://wa.me/38267354112', '€8,000'):
    assert required in page, f'missing required page content {required}'
for prohibited in ('WVWZZZAAZED904350', 'BD-BS 085', '130141033'):
    assert prohibited not in page + js, f'private value leaked: {prohibited}'
assert (root / 'assets' / 'vw-e-up-hero.jpg').is_file()
assert (root / 'print-qr.png').is_file()
print('PASS: content locales, contact links, price, privacy exclusions, and self-hosted assets')
