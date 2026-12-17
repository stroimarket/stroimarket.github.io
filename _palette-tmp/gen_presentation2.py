# -*- coding: utf-8 -*-
"""PDF: два варианта дизайна сайта (альбомные страницы, только макеты)."""
import os

D = os.path.dirname(os.path.abspath(__file__))
SL = "file:///F:/Sites/stroimarket/_palette-tmp"

CSS = """
@page { size: A4 landscape; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Segoe UI', Arial, sans-serif; }
.page { width: 297mm; height: 209.5mm; page-break-after: always; position: relative;
        background: #F4F6F8; display: flex; align-items: center; justify-content: center; overflow: hidden; }
.page:last-child { page-break-after: avoid; }
.shot { border-radius: 6px; box-shadow: 0 6px 30px rgba(20,40,60,.18); }
.tag { position: absolute; bottom: 6mm; right: 8mm; font-size: 10px; letter-spacing: .12em;
       text-transform: uppercase; color: #A5B0BA; }
"""

pages = []
# (variant file key, label)
for key, label in [("v3", "Вариант 1"), ("v4", "Вариант 2")]:
    for n in range(1, 6):
        pages.append(f"""
<div class="page">
  <img class="shot" src="{SL}/L-{key}-{n}.png" style="max-width:286mm;max-height:192mm;">
  <div class="tag">{label} · {n} / 5</div>
</div>""")

html = f"""<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body>{''.join(pages)}</body></html>"""
open(os.path.join(D, "presentation2.html"), "w", encoding="utf-8").write(html)
print("presentation2.html written,", len(pages), "pages")
