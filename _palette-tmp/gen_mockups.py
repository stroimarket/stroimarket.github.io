# -*- coding: utf-8 -*-
"""Генератор демо-макетов главной страницы в 4 цветовых вариантах."""
import os

OUT = os.path.dirname(os.path.abspath(__file__))
IMG = "file:///F:/Sites/stroimarket/img"

PALETTES = {
    "v1": dict(
        header="#1B3B6F", accent="#FFC72C", accent_ink="#1E2A38", orange="#F07D1A",
        blue="#2D7FC1", blue_light="#E9F2FA", ink="#1E2A38", muted="#5A6B7C",
        page="#FFFFFF", line="#E3E8EE", hero_overlay="rgba(16,34,64,.55)",
    ),
    "v2": dict(
        header="#023047", accent="#FFB703", accent_ink="#023047", orange="#FB8500",
        blue="#219EBC", blue_light="#E3F1F7", ink="#023047", muted="#4A6B7E",
        page="#FFFFFF", line="#DCE7EC", hero_overlay="rgba(2,48,71,.55)",
    ),
    "v3": dict(
        header="#12314E", accent="#F0A81C", accent_ink="#16283A", orange="#D96C2C",
        blue="#33739E", blue_light="#EDF3F7", ink="#16283A", muted="#5C6E7E",
        page="#FFFFFF", line="#DFE7ED", hero_overlay="rgba(10,32,52,.55)",
    ),
    "v4": dict(
        header="#1E3226", accent="#9A6B3F", accent_ink="#FFFFFF", orange="#C08A4E",
        blue="#8A7B5C", blue_light="#F0EADD", ink="#26221C", muted="#6B6257",
        page="#FBF9F4", line="#E5DECF", hero_overlay="rgba(24,36,28,.55)",
    ),
}

CSS = """
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Segoe UI','Onest',Arial,sans-serif;background:#fff;color:{ink};width:1400px}}
a{{text-decoration:none;color:inherit}}
.topbar{{background:{header};color:#fff;font-size:13.5px;padding:9px 0}}
.topbar .wrap,.wrap{{width:1280px;margin:0 auto}}
.topbar .wrap{{display:flex;justify-content:space-between}}
.header{{background:{header};padding:16px 0 20px;border-top:1px solid rgba(255,255,255,.12)}}
.header .wrap{{display:flex;align-items:center;gap:36px}}
.logo{{width:58px;height:58px;border-radius:50%;box-shadow:0 2px 8px rgba(0,0,0,.25)}}
.brand{{color:#fff;line-height:1.2}}
.brand b{{font-size:19px;display:block}}
.brand span{{font-size:12px;opacity:.75}}
.nav{{display:flex;gap:26px;margin-left:auto;color:#fff;font-size:15px}}
.nav a{{opacity:.92}}
.btn{{display:inline-block;border-radius:12px;padding:13px 26px;font-size:15px;font-weight:700;border:none;cursor:pointer}}
.btn-primary{{background:{accent};color:{accent_ink}}}
.btn-outline{{background:transparent;color:#fff;border:1.5px solid rgba(255,255,255,.65)}}
.btn-card{{display:block;text-align:center;background:{blue_light};color:{ink};border:1.5px solid {orange};border-radius:10px;padding:11px;font-size:14.5px;font-weight:600}}
.hero{{position:relative;background:url('{IMG}/hero-zima-1280.jpg') center/cover no-repeat}}
.hero .ov{{position:absolute;inset:0;background:{hero_overlay}}}
.hero .wrap{{position:relative;z-index:2;padding-top:90px;padding-bottom:56px}}
.eyebrow{{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{orange};margin-bottom:14px}}
.hero h1{{color:#fff;font-size:40px;font-weight:800;line-height:1.18;max-width:820px}}
.hero p{{color:rgba(255,255,255,.88);font-size:18px;margin:18px 0 30px;max-width:640px}}
.hero .btns{{display:flex;gap:16px}}
.hero-feats{{display:grid;grid-template-columns:repeat(4,1fr);gap:30px 40px;margin-top:56px}}
.hf{{display:flex;gap:14px;align-items:flex-start}}
.hf svg{{flex:0 0 30px;color:{accent};margin-top:2px}}
.hf b{{display:block;color:#fff;font-size:15px;margin-bottom:4px}}
.hf span{{color:rgba(255,255,255,.75);font-size:12.5px;line-height:1.45}}
.features{{background:{page};padding:56px 0}}
.features .wrap{{display:grid;grid-template-columns:repeat(4,1fr);gap:24px}}
.feat{{background:{blue_light};border-radius:16px;padding:22px;display:flex;gap:14px;align-items:flex-start}}
.feat .ic{{flex:0 0 42px;height:42px;border-radius:50%;background:{blue};color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:19px}}
.feat b{{display:block;font-size:15.5px;margin-bottom:5px}}
.feat span{{font-size:13.5px;color:{muted};line-height:1.45}}
.section{{padding:64px 0}}
.section.alt{{background:{blue_light}}}
.sec-head{{margin-bottom:38px}}
.sec-head h2{{font-size:32px;font-weight:800;margin-bottom:12px}}
.sec-head p{{color:{muted};font-size:16px;max-width:720px}}
.cards{{display:grid;grid-template-columns:repeat(3,1fr);gap:28px}}
.card{{background:#fff;border:1px solid {line};border-radius:18px;overflow:hidden;box-shadow:0 4px 18px rgba(20,40,60,.06)}}
.card img{{width:100%;height:250px;object-fit:cover;display:block}}
.card .body{{padding:22px}}
.card h3{{font-size:20px;margin-bottom:12px}}
.specs{{list-style:none;margin-bottom:14px}}
.specs li{{font-size:14.5px;color:{muted};padding:4px 0}}
.price{{display:block;font-size:17px;font-weight:800;color:{orange};margin-bottom:16px}}
.pluses{{display:grid;grid-template-columns:1fr 1fr;gap:18px 48px;margin-top:8px}}
.plus{{display:flex;gap:14px;align-items:flex-start}}
.plus .ic{{flex:0 0 34px;height:34px;border-radius:50%;background:{blue};color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800}}
.plus p{{font-size:15.5px;line-height:1.5}}
.steps{{display:grid;grid-template-columns:repeat(5,1fr);gap:28px}}
.step .num{{display:flex;align-items:center;gap:12px;font-size:30px;font-weight:800;color:{orange}}}
.step .num i{{flex:1;height:1px;background:{line}}}
.step h3{{font-size:18px;margin:14px 0 8px}}
.step p{{font-size:14px;color:{muted};line-height:1.5}}
.bank-grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;margin-top:32px}}
.bank{{background:#fff;border:1px solid {line};border-radius:18px;padding:28px}}
.bank .rate{{font-size:26px;font-weight:800;color:{orange};margin-bottom:8px}}
.bank b{{font-size:17px}}
.bank a{{display:block;text-align:center;margin-top:18px;padding:11px;border-radius:10px;border:1.5px solid {blue};color:{blue};font-size:14px;font-weight:600}}
.formwrap{{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}}
.formwrap h2{{font-size:30px;margin-bottom:14px}}
.formwrap .lead{{color:{muted};font-size:16px;line-height:1.6}}
.form-card{{background:#fff;border:1.5px solid {orange};border-radius:20px;padding:32px}}
.field{{margin-bottom:16px}}
.field label{{display:block;font-size:13.5px;font-weight:600;margin-bottom:6px}}
.field input{{width:100%;padding:13px 16px;border:1.5px solid {line};border-radius:10px;font-size:15px}}
.consent{{display:flex;gap:10px;font-size:12.5px;color:{muted};margin:14px 0 20px;line-height:1.4}}
.footer{{background:{header};color:#fff;padding:56px 0 0}}
.footer .wrap{{display:grid;grid-template-columns:1.3fr 1fr 1fr 1.2fr;gap:40px}}
.footer h4{{font-size:15px;margin-bottom:16px;opacity:.95}}
.footer ul{{list-style:none}}
.footer li{{margin-bottom:9px;font-size:14px;opacity:.8}}
.footer .about{{font-size:14px;line-height:1.6;opacity:.85;margin-top:14px}}
.footer .phone{{font-size:20px;font-weight:800;color:{accent}}}
.fbottom{{border-top:1px solid rgba(255,255,255,.15);margin-top:44px;padding:18px 0;font-size:12.5px;opacity:.65}}
.fbottom .wrap{{display:flex;justify-content:space-between;grid-template-columns:none}}
"""

HTML = """<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><style>{css}</style></head><body>

<div class="topbar"><div class="wrap"><span>г. Усолье-Сибирское, пр-т Ленинский 3, офис 3.1</span><span>пн–вс с 8:00 до 20:00 &nbsp;·&nbsp; +7 (950) 133-33-45</span></div></div>
<header class="header"><div class="wrap">
  <img class="logo" src="{IMG}/logo.png" alt="ТСК «Сибстроймаркет»">
  <div class="brand"><b>ТСК «Сибстроймаркет»</b><span>Строительство домов в Иркутской области</span></div>
  <nav class="nav"><a>Проекты</a><a>Услуги</a><a>Цены</a><a>Портфолио</a><a>Ипотека</a><a>О компании</a><a>Контакты</a></nav>
  <a class="btn btn-primary">Заказать звонок</a>
</div></header>

<section class="hero"><div class="ov"></div><div class="wrap">
  <span class="eyebrow" style="color:{accent}">Строительная компания</span>
  <h1>Строим в Ангарске, Усолье-Сибирском, Черемхово и других городах Иркутской области.</h1>
  <div class="btns" style="margin-top:28px"><a class="btn btn-primary">Рассчитать стоимость</a><a class="btn btn-outline">Смотреть проекты</a></div>
  <div class="hero-feats">
    <div class="hf"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3.5"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14.5c2.9.4 5 2.8 5 5.5"/></svg><div><b>Профессиональный коллектив</b><span>Опыт в строительстве более 10 лет</span></div></div>
    <div class="hf"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/></svg><div><b>Эскизный проект дома</b><span>Разработаем эскиз и планировки под ваш участок</span></div></div>
    <div class="hf"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8.5 7h7M8.5 11h.01M12 11h.01M15.5 11h.01M8.5 14.5h.01M12 14.5h.01M15.5 14.5h.01M8.5 18h.01M12 18h.01M15.5 18h.01"/></svg><div><b>Экспресс-оценка бюджета</b><span>Быстро оценим стоимость строительства ещё до проекта</span></div></div>
    <div class="hf"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5"/><path d="M9 13l2 2 4-4.5"/></svg><div><b>Договор подряда</b><span>Оформляем все документы, фиксируем сроки и стоимость</span></div></div>
    <div class="hf"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v5c0 4.5-3 8.5-7 10-4-1.5-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4.5"/></svg><div><b>Гарантия 12–60 месяцев</b><span>Гарантия на все виды работ по договору</span></div></div>
    <div class="hf"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18"/><path d="M7 15h4"/></svg><div><b>Любое финансирование</b><span>Ипотека, рассрочка, материнский капитал, эскроу-счета</span></div></div>
    <div class="hf"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M2 7h11v9H2z"/><path d="M13 10h4l3 3v3h-7"/><circle cx="6.5" cy="18.5" r="1.8"/><circle cx="16.5" cy="18.5" r="1.8"/></svg><div><b>Комплектация объекта</b><span>Поставка материалов от проверенных поставщиков</span></div></div>
    <div class="hf"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M19 5L5 19"/><circle cx="7" cy="7" r="2.5"/><circle cx="17" cy="17" r="2.5"/></svg><div><b>Возврат НДФЛ</b><span>Помогаем подготовить документы на налоговый вычет</span></div></div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">Направления</span><h2>НАШИ ПРОЕКТЫ</h2><p>Строим по готовым и индивидуальным проектам. В типовые проекты можно внести любые корректировки под ваш участок и пожелания.</p></div>
  <div class="cards">
    <div class="card"><img src="{IMG}/photos/pb0225-render-1.jpg" alt=""><div class="body"><h3>УЮТ+ ПБ0225</h3>
      <ul class="specs"><li>▦ Застройка 96 м²</li><li>Материал: Профилированный брус</li></ul>
      <span class="price">от 6 000 000 ₽</span><a class="btn-card">Смотреть проект</a></div></div>
    <div class="card"><img src="{IMG}/photos/gb2425-render-1.jpg" alt=""><div class="body"><h3>УЮТ+ ГБ2425</h3>
      <ul class="specs"><li>▦ Застройка 106 м²</li><li>Материал: Газобетон</li></ul>
      <span class="price">от 6 996 000 ₽</span><a class="btn-card">Смотреть проект</a></div></div>
    <div class="card"><img src="{IMG}/photos/standart-gb0826-render-2.jpg" alt=""><div class="body"><h3>СТАНДАРТ ГБ0826</h3>
      <ul class="specs"><li>▦ Застройка 80 м²</li><li>Материал: Газобетон</li></ul>
      <span class="price">от 4 500 000 ₽</span><a class="btn-card">Смотреть проект</a></div></div>
  </div>
</div></section>

<section class="section alt"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">Материал</span><h2>Плюсы профилированного бруса</h2></div>
  <div class="pluses">
    <div class="plus"><div class="ic">+</div><p>Экологичность — натуральное дерево создаёт благоприятный микроклимат, особенно важный для семей с детьми.</p></div>
    <div class="plus"><div class="ic">+</div><p>Долговечность — при качественной обработке и уходе дом служит 50 лет и более.</p></div>
    <div class="plus"><div class="ic">+</div><p>Эстетика — стены из бруса не требуют дополнительной отделки, выглядят благородно и уютно.</p></div>
    <div class="plus"><div class="ic">+</div><p>Быстрые сроки сборки — коробка дома возводится за 2–4 недели.</p></div>
    <div class="plus"><div class="ic">+</div><p>Хорошая теплоёмкость — при правильной толщине стен дом сохраняет тепло даже в сибирские холода.</p></div>
    <div class="plus"><div class="ic">+</div><p>В брусовом доме на 10–15% больше полезной площади.</p></div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">Что будет после заявки</span><h2>От заявки до готового дома</h2></div>
  <div class="steps">
    <div class="step"><div class="num">01<i></i></div><h3>Расчёт</h3><p>Ответьте на 3 вопроса — пришлём расчёт и смету в мессенджер.</p></div>
    <div class="step"><div class="num">02<i></i></div><h3>Участок</h3><p>Приезжаем на участок: смотрим грунт, подъезд и где встанет дом.</p></div>
    <div class="step"><div class="num">03<i></i></div><h3>Смета и договор</h3><p>Цену закрепляем в договоре. Архитектурный проект дома (35 000 ₽).</p></div>
    <div class="step"><div class="num">04<i></i></div><h3>Стройка</h3><p>Фундамент, коробку и крышу делает одна бригада. Коробку ставим примерно за 60 дней.</p></div>
    <div class="step"><div class="num">05<i></i></div><h3>Сдача</h3><p>Принимаете дом, подписываете акт приёмки.</p></div>
  </div>
</div></section>

<section class="section alt"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">Финансирование</span><h2>Ипотека на строительство от 3%</h2>
  <p>Мы — аккредитованный подрядчик. Реализуем строительство по льготным программам, работаем с эскроу-счетами, рассрочкой и материнским капиталом.</p></div>
  <div class="bank-grid">
    <div class="bank"><div class="rate">от 6%</div><b>Сбербанк</b><a>Наша карточка на ДомКлик →</a></div>
    <div class="bank"><div class="rate">от 3%</div><b>Россельхозбанк</b><a>Мы на портале «Своё Село» →</a></div>
    <div class="bank"><div class="rate">от 6%</div><b>ДОМ.РФ</b><a>Наша карточка на «строим.дом.рф» →</a></div>
  </div>
</div></section>

<section class="section"><div class="wrap"><div class="formwrap">
  <div><span class="eyebrow">Консультация</span><h2>Обсудим ваш дом?</h2>
  <p class="lead">Расскажем о сроках, комплектациях и точной стоимости строительства под ваш участок. Перезвоним в течение 30 минут в рабочее время.</p></div>
  <div class="form-card">
    <div class="field"><label>Ваше имя</label><input placeholder="Иван"></div>
    <div class="field"><label>Телефон *</label><input placeholder="+7 (___) ___-__-__"></div>
    <div class="consent"><input type="checkbox" checked> Согласен на обработку персональных данных в соответствии с политикой конфиденциальности</div>
    <a class="btn btn-primary" style="display:block;text-align:center;">Перезвоните мне</a>
  </div>
</div></div></section>

<footer class="footer"><div class="wrap">
  <div><img class="logo" src="{IMG}/logo.png" style="width:52px;height:52px;"><p class="about">Строительство домов, а также отдельные виды строительных работ в Ангарске, Усолье-Сибирском, Черемхово и других городах Иркутской области.</p></div>
  <div><h4>Разделы</h4><ul><li>Проекты домов</li><li>Цены и комплектации</li><li>Портфолио</li><li>Ипотека</li><li>О компании</li></ul></div>
  <div><h4>Услуги</h4><ul><li>Строительство домов</li><li>Проектирование</li><li>Ограждающие конструкции</li><li>Инженерные сети</li><li>Отделочные работы</li></ul></div>
  <div><h4>Контакты</h4><ul><li class="phone">+7 (950) 133-33-45</li><li>mail@tsksibstroymarket.ru</li><li>г. Усолье-Сибирское, пр-т Ленинский 3, офис 3.1</li><li>Мы на Яндекс Картах · Мы на Авито</li></ul></div>
</div>
<div class="fbottom"><div class="wrap"><span>© 2026 ООО ТСК «Сибстроймаркет»</span><span>Политика обработки персональных данных</span><span>Сайт не является публичной офертой</span></div></div>
</footer>
</body></html>"""

for name, pal in PALETTES.items():
    css = CSS.format(**pal, IMG=IMG)
    html = HTML.format(css=css, IMG=IMG, accent=pal["accent"], orange=pal["orange"],
                       blue=pal["blue"], blue_light=pal["blue_light"], ink=pal["ink"],
                       muted=pal["muted"], line=pal["line"], header=pal["header"],
                       accent_ink=pal["accent_ink"], page=pal["page"],
                       hero_overlay=pal["hero_overlay"])
    path = os.path.join(OUT, f"mockup-{name}.html")
    open(path, "w", encoding="utf-8").write(html)
    print("written", path)
