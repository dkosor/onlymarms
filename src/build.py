#!/usr/bin/env python3
"""Rebuild index.html from src/index.src.html. Run from the repo root: python3 src/build.py"""
import pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
src = (root / "src/index.src.html").read_text()

bars = []
for y in range(1962, 2027):
    if y == 2026:
        bars.append('<span class="yr cut" title="2026 — NSF grants lost"></span>')
        bars.append('<span class="yr new" title="2026 — community funded"></span>')
    else:
        bars.append(f'<span class="yr f{" dec" if y % 10 == 0 else ""}" title="{y}"></span>')
src = src.replace("{{TIMELINE}}", "".join(bars))

imgs = {'HERO':'hero.webp','EARTAG':'eartag.webp','LABCOAT':'labcoat.webp','THERECANBE':'thereCanBe.webp',
        'CHART':'chart.webp','MEADOW':'meadow.webp','G_BEERS':'g-beers.webp','G_GM_COFFEE':'g-gm-coffee.webp',
        'G_TACTICAL':'g-tactical.webp','G_TUX':'g-tux.webp','G_SHADES':'g-shades.webp','G_GM':'g-gm.webp',
        'G_NOSE':'g-nose.webp','G_SCIENTIST':'g-scientist.webp','G_AUDITORIUM':'g-auditorium.webp',
        'G_LAPTOP':'g-laptop-meadow.webp'}
for k, fn in imgs.items():
    src = src.replace("{{%s}}" % k, "img/" + fn)
assert "{{" not in src, "unsubstituted token remains"

src = src.replace('<img src="img/', '<img loading="lazy" decoding="async" src="img/')
src = src.replace('<img class="tp" src="img/', '<img class="tp" loading="lazy" decoding="async" src="img/')
src = src.replace('<img loading="lazy" decoding="async" src="img/hero.webp"', '<img fetchpriority="high" src="img/hero.webp"')
src = re.sub(r"^<title>.*?</title>\n", "", src, count=1)

URL = "https://coolingloop.github.io/onlymarms/"
DESC = ("A 64-year study of wild marmots lost its federal funding. The internet made a Solana memecoin "
        "about it, and it out-raised the OnlyFans. Contract, receipts and how to buy.")
head = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>$ONLYMARMS — the meme coin funding a 64-year marmot study</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="{URL}">
<meta name="theme-color" content="#121110">
<meta property="og:type" content="website">
<meta property="og:site_name" content="$ONLYMARMS">
<meta property="og:title" content="1000 meme coins? There can be OnlyMarms.">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="A marmot at sunrise above the clouds, captioned: 1000 meme coins? There can be OnlyMarms.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="1000 meme coins? There can be OnlyMarms.">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="{URL}og.jpg">
<link rel="icon" href="favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="favicon-180.png">
</head>
<body>
'''
(root / "index.html").write_text(head + src + "\n</body>\n</html>\n")
print("built index.html")
