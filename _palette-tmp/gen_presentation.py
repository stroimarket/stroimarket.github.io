# -*- coding: utf-8 -*-
"""Сборка PDF-презентации: титул + 4 варианта по 4 страницы."""
import os

D = os.path.dirname(os.path.abspath(__file__))
IMG = "file:///F:/Sites/stroimarket/img"
SL = "file:///F:/Sites/stroimarket/_palette-tmp"

VARIANTS = [
    dict(
        key="v1", num="1", title="НАШ ВАРИАНТ", sub="Исходная идея компании",
        desc="Жёлтые кнопки, оранжевые рамки и акценты, тёмно-синяя верхняя панель и меню, голубые информационные блоки. Оттенки подобраны гармоничные: спокойный морской синий вместо резкого, тёплый жёлтый и сочный, но не кричащий оранжевый.",
        sw=[("#1B3B6F", "Тёмно-синий", "Верхняя панель, меню, подвал"),
            ("#FFC72C", "Жёлтый", "Основные кнопки"),
            ("#F07D1A", "Оранжевый", "Рамки, цены, акценты"),
            ("#2D7FC1", "Голубой", "Иконки, информационные элементы"),
            ("#E9F2FA", "Светло-голубой", "Фоны информационных блоков"),
            ("#FFFFFF", "Белый", "Фон страницы")],
    ),
    dict(
        key="v2", num="2", title="ВАРИАНТ CHATGPT", sub="Предложенная палитра",
        desc="Классическая сине-жёлтая схема с оранжевым акцентом: глубокий деловой синий, яркий жёлтый на кнопках даёт сильный контраст, голубые оттенки — для информационных блоков.",
        sw=[("#023047", "Тёмно-синий", "Верхняя панель, подвал, текст"),
            ("#FFB703", "Жёлтый", "Основные кнопки"),
            ("#FB8500", "Оранжевый", "Рамки, цены, акценты"),
            ("#219EBC", "Голубой", "Иконки, информационные элементы"),
            ("#8ECAE6", "Светло-голубой", "Фоны информационных блоков"),
            ("#FFFFFF", "Белый", "Фон страницы")],
    ),
    dict(
        key="v3", num="3", title="ВАРИАНТ KIMI", sub="На основе цветов компании",
        desc="Те же пожелания (жёлтый, оранжевый, тёмно-синий, голубой), но в более профессиональной и гармоничной подаче: глубокий синий с серым подтоном, янтарь вместо ярко-жёлтого, терракота вместо оранжевого. Выглядит спокойнее и «дороже», хорошо сочетается с фотографиями деревянных домов.",
        sw=[("#12314E", "Тёмно-синий", "Верхняя панель, меню, подвал"),
            ("#F0A81C", "Янтарный", "Основные кнопки"),
            ("#D96C2C", "Терракота", "Рамки, цены, акценты"),
            ("#33739E", "Стальной голубой", "Иконки, информационные элементы"),
            ("#EDF3F7", "Светло-голубой", "Фоны информационных блоков"),
            ("#FFFFFF", "Белый", "Фон страницы")],
    ),
    dict(
        key="v4", num="4", title="ВАРИАНТ KIMI", sub="Собственная концепция «Северное дерево»",
        desc="Свободная концепция, исходя из деятельности компании: дерево, газобетон, архитектура, надёжность. Глубокий елово-графитовый верх, кедровые кнопки, медные акценты, песочно-каменные информационные блоки. Тёплая «живая» северная подача, отлично обыгрывает материалы домов.",
        sw=[("#1E3226", "Тёмная ель", "Верхняя панель, меню, подвал"),
            ("#9A6B3F", "Кедр", "Основные кнопки"),
            ("#C08A4E", "Медь", "Рамки, цены, акценты"),
            ("#8A7B5C", "Камень", "Иконки, информационные элементы"),
            ("#F0EADD", "Песок", "Фоны информационных блоков"),
            ("#FBF9F4", "Тёплый белый", "Фон страницы")],
    ),
]

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Segoe UI', Arial, sans-serif; color: #1E2A38; }
.page { width: 210mm; height: 296.5mm; page-break-after: always; padding: 16mm 16mm 12mm; position: relative; background: #fff; overflow: hidden; }
.page:last-child { page-break-after: avoid; }
.dark-band { position: absolute; top: 0; left: 0; right: 0; height: 8mm; }
.pnum { position: absolute; bottom: 7mm; right: 16mm; font-size: 10px; color: #98A5B1; }
.eyebrow { font-size: 11px; font-weight: 700; letter-spacing: .14em; text-transform: uppercase; color: #B0791F; }
h1.pt { font-size: 30px; font-weight: 800; margin: 8px 0 4px; }
.pt-sub { font-size: 14px; color: #5A6B7C; margin-bottom: 10px; }
.pdesc { font-size: 12.5px; line-height: 1.55; color: #3A4A5A; margin-bottom: 12px; }
.swgrid { display: grid; grid-template-columns: 1fr 1fr; gap: 6mm; }
.sw { border: 1px solid #E3E8EE; border-radius: 10px; overflow: hidden; }
.sw .chip { height: 20mm; }
.sw .meta { padding: 7px 10px; }
.sw .meta b { font-size: 12.5px; display: block; }
.sw .meta code { font-size: 11px; color: #7A8896; }
.sw .meta span { font-size: 10.5px; color: #5A6B7C; display: block; margin-top: 2px; }
.shot { width: 100%; border: 1px solid #E3E8EE; border-radius: 8px; }
.shot-cap { font-size: 11px; color: #7A8896; margin-bottom: 6px; }
"""

pages = []

# Титульный лист
pages.append(f"""
<div class="page" style="text-align:center;padding-top:60mm">
  <img src="{IMG}/logo.png" style="width:34mm;height:34mm;border-radius:50%;box-shadow:0 4px 18px rgba(0,0,0,.18)">
  <div style="font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#B0791F;margin-top:14mm">ТСК «Сибстроймаркет»</div>
  <h1 style="font-size:32px;font-weight:800;margin:6mm 0 4mm">Цветовые варианты сайта</h1>
  <div style="font-size:15px;color:#5A6B7C">Четыре концепции оформления — для выбора направления редизайна</div>
  <div style="margin-top:22mm;text-align:left;width:150mm;margin-left:auto;margin-right:auto;border-top:1px solid #E3E8EE;padding-top:8mm;font-size:12.5px;line-height:2;color:#3A4A5A">
    <b>1.</b> Наш вариант — исходная идея компании<br>
    <b>2.</b> Вариант ChatGPT — предложенная палитра<br>
    <b>3.</b> Вариант KIMI — на основе цветов компании<br>
    <b>4.</b> Вариант KIMI — концепция «Северное дерево»
  </div>
  <div style="position:absolute;bottom:12mm;left:0;right:0;font-size:11px;color:#98A5B1">Демонстрационные макеты · реальные фото, логотип и тексты сайта · декабрь 2026</div>
</div>""")

CAPTIONS = {"a": "Шапка и меню · главный экран с фотографией · преимущества · карточки проектов домов",
            "b": "Информационные блоки (плюсы материала) · этапы работы «От заявки до готового дома»",
            "c": "Блок ипотеки · форма обратной связи · подвал сайта"}

for v in VARIANTS:
    sw = "".join(
        f'<div class="sw"><div class="chip" style="background:{hex_}"></div><div class="meta"><b>{name}</b> <code>{hex_}</code><span>{role}</span></div></div>'
        for hex_, name, role in v["sw"])
    pages.append(f"""
<div class="page">
  <div class="dark-band" style="background:{v['sw'][0][0]}"></div>
  <div class="eyebrow">Вариант {v['num']}</div>
  <h1 class="pt">{v['title']}</h1>
  <div class="pt-sub">{v['sub']}</div>
  <div class="pdesc">{v['desc']}</div>
  <div class="swgrid">{sw}</div>
  <div style="position:absolute;bottom:10mm;left:16mm;right:16mm;font-size:10.5px;color:#98A5B1;border-top:1px solid #E3E8EE;padding-top:5px">Далее — макет главной страницы сайта в данной палитре (3 страницы): сверху вниз, как на реальном сайте.</div>
  <div class="pnum">Вариант {v['num']} · палитра</div>
</div>""")
    for tag in ["a", "b", "c"]:
        pages.append(f"""
<div class="page">
  <div class="dark-band" style="background:{v['sw'][0][0]}"></div>
  <div class="eyebrow">Вариант {v['num']} · макет главной страницы</div>
  <div class="shot-cap">{CAPTIONS[tag]}</div>
  <img class="shot" src="{SL}/slice-{v['key']}-{tag}.png">
  <div class="pnum">Вариант {v['num']} · макет ({'1' if tag=='a' else '2' if tag=='b' else '3'} из 3)</div>
</div>""")

html = f"""<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body>{''.join(pages)}</body></html>"""
open(os.path.join(D, "presentation.html"), "w", encoding="utf-8").write(html)
print("presentation.html written,", len(pages), "pages")
