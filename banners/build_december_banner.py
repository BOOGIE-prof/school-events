#!/usr/bin/env python3
"""X-баннер «Патриотизм және табандылық айы» на декабрь 2026 — 80 × 180 см.

Стиль — как у ноябрьского баннера. В календаре дни недель плана подкрашены цветом
недели, мероприятия с датой — сплошной заливкой, зимние каникулы (с 25 декабря) —
своим цветом; ниже — 4 карточки «апта»: тема недели и что в ней проходит.

    python3 banners/build_december_banner.py   →  banners/patriotizm-tabandylyq-2026-12.html
"""

import calendar
import pathlib

from build_october_banner import BRAND, BRAND_DARK, EMBLEM

OUT = pathlib.Path(__file__).with_name("patriotizm-tabandylyq-2026-12.html")
YEAR, MONTH = 2026, 12
HOLIDAYS = range(25, 32)  # зимние каникулы

# Иконки — Lucide (ISC), контуры 24×24.
ICONS = {
    "award": '<path d="m15.477 12.89 1.515 8.526a.5.5 0 0 1-.81.47l-3.58-2.687a1 1 0 0 0-1.197 0l-3.586 2.686'
             'a.5.5 0 0 1-.81-.469l1.514-8.526"/><circle cx="12" cy="8" r="6"/>',
    "castle": '<path d="M22 20v-9H2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2Z"/><path d="M18 11V4H6v7"/>'
              '<path d="M15 22v-4a3 3 0 0 0-3-3a3 3 0 0 0-3 3v4"/><path d="M22 11V9"/><path d="M2 11V9"/>'
              '<path d="M6 4V2"/><path d="M18 4V2"/><path d="M10 4V2"/><path d="M14 4V2"/>',
    "scroll": '<path d="M15 12h-5"/><path d="M15 8h-5"/><path d="M19 17V5a2 2 0 0 0-2-2H4"/>'
              '<path d="M8 21h12a2 2 0 0 0 2-2v-1a1 1 0 0 0-1-1H11a1 1 0 0 0-1 1v1a2 2 0 1 1-4 0V5a2 2 0 1 0-4 0v2'
              'a1 1 0 0 0 1 1h3"/>',
    "music": '<path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/>',
    "flag": '<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><line x1="4" x2="4" y1="22" y2="15"/>',
    "help": '<circle cx="12" cy="12" r="10"/><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"/><path d="M12 17h.01"/>',
    "up": '<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>',
    "party": '<path d="M5.8 11.3 2 22l10.7-3.79"/><path d="M4 3h.01"/><path d="M22 8h.01"/><path d="M15 2h.01"/>'
             '<path d="M22 20h.01"/><path d="m22 2-2.24.75a2.9 2.9 0 0 0-1.96 3.12c.1.86-.57 1.63-1.45 1.63h-.38'
             'c-.86 0-1.6.6-1.76 1.44L14 10"/><path d="m22 13-.82-.33c-.86-.34-1.82.2-1.98 1.11c-.11.7-.72 1.22-1.43'
             ' 1.22H17"/><path d="m11 2 .33.82c.34.86-.2 1.82-1.11 1.98C9.52 4.9 9 5.52 9 6.23V7"/>'
             '<path d="M11 13c1.93 1.93 2.83 4.17 2 5-.83.83-3.07-.07-5-2-1.93-1.93-2.83-4.17-2-5 .83-.83 3.07.07 5 2Z"/>',
    "ticket": '<path d="M2 9a3 3 0 0 1 0 6v2a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-2a3 3 0 0 1 0-6V7a2 2 0 0 0-2-2H4'
              'a2 2 0 0 0-2 2Z"/><path d="M13 5v2"/><path d="M13 17v2"/><path d="M13 11v2"/>',
    "snow": '<line x1="2" x2="22" y1="12" y2="12"/><line x1="12" x2="12" y1="2" y2="22"/><path d="m20 16-4-4 4-4"/>'
            '<path d="m4 8 4 4-4 4"/><path d="m16 4-4 4-4-4"/><path d="m8 20 4-4 4 4"/>',
}


def icon(name, size, color="#fff", stroke=2.2):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
            f'stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round" '
            f'xmlns="http://www.w3.org/2000/svg">{ICONS[name]}</svg>')


# Недели плана: даты, цвет, тема (KZ / RU, <br> — перенос строки) и что проходит.
# Пункт с датой — (дни, иконка, KZ, RU); без даты — идёт всю неделю.
WEEKS = [
    dict(n=1, days=range(1, 5), dates="1–4", color="#F08A1C", tint="#fdebd6",
         kz="Табандылық —<br>табыстың кілті", ru="Упорство —<br>ключ к успеху",
         items=[(None, "award", "«Табандылық тарихы» стенді", "Стенд «История упорства»"),
                (None, "castle", "«Ең биік башня»", "«Самая высокая башня»")]),
    dict(n=2, days=range(7, 12), dates="7–11", color="#8E2DA8", tint="#f1e1f6",
         kz="Бір күн емес —<br>күн сайын", ru="Не один день —<br>а каждый день",
         # мероприятий в эту неделю нет — показываем цель недели из плана
         goal=("Күнделікті жүйелі еңбекке және<br>жақсы әдетке баулу", "Привычка трудиться каждый день"),
         items=[]),
    dict(n=3, days=range(14, 19), dates="14–18", color="#0096B7", tint="#d8f0f6",
         kz="Тәуелсіздік —<br>ата-бабаның аманаты", ru="Независимость —<br>завет предков",
         items=[([15], "music", "«Тәуелсіздік — тұғырым»", "Праздничный концерт"),
                ([16], "flag", "Тәуелсіздік күні", "День Независимости"),
                (None, "help", "«Сұрақ бауырсақ»", "«Вопрос-баурсак»"),
                (None, "up", "«Өсу көшбасшылары»", "Награждение «Лидеры роста»")]),
    dict(n=4, days=range(21, 25), dates="21–24", color="#11A38C", tint="#ddf3ef",
         kz="Туған жерім —<br>тұғырым", ru="Родная земля —<br>моя опора",
         items=[([24], "party", "Жаңа жылдық концерт", "Новогодний концерт"),
                ([24], "ticket", "Лотерея", "Лотерея на концерте"),
                ([25], "snow", "Қысқы демалыс", "Зимние каникулы")]),
]

WEEKDAYS = [("Дс", "Пн"), ("Сс", "Вт"), ("Ср", "Ср"), ("Бс", "Чт"), ("Жм", "Пт"), ("Сб", "Сб"), ("Жс", "Вс")]
CELL_W, CELL_H, GAP = 92, 70, 8


def calendar_html():
    week_of, event_of = {}, {}
    for w in WEEKS:
        for d in w["days"]:
            week_of[d] = w
        for days, ic, *_ in w["items"]:
            for d in days or []:
                if d not in HOLIDAYS:
                    # 24-е: концерт и лотерея в один день — в ячейке хватает одной иконки
                    event_of.setdefault(d, (w, ic))
    head = "".join(f'<div class="wd{" we" if i >= 5 else ""}"><b>{kz}</b><span>{ru}</span></div>'
                   for i, (kz, ru) in enumerate(WEEKDAYS))
    rows = []
    for week in calendar.Calendar(firstweekday=0).monthdayscalendar(YEAR, MONTH):
        cells = []
        for i, d in enumerate(week):
            if d == 0:
                cells.append('<div class="cell empty"></div>')
            elif d in event_of:
                w, ic = event_of[d]
                cells.append(f'<div class="cell hit" style="background:{w["color"]}"><span class="num">{d}</span>'
                             f'<span class="ic">{icon(ic, 22)}</span></div>')
            elif d in HOLIDAYS:
                ic = f'<span class="ic">{icon("snow", 22, "#5b7fa6")}</span>' if d == HOLIDAYS[0] else ""
                cells.append(f'<div class="cell hol"><span class="num">{d}</span>{ic}</div>')
            elif d in week_of:
                w = week_of[d]
                cells.append(f'<div class="cell wk" style="background:{w["tint"]}"><span class="num" '
                             f'style="color:{w["color"]}">{d}</span></div>')
            else:
                cells.append(f'<div class="cell{" we" if i >= 5 else ""}"><span class="num">{d}</span></div>')
        rows.append(f'<div class="week">{"".join(cells)}</div>')
    legend = (f'<div class="legend"><span><i style="background:{WEEKS[2]["color"]}"></i>'
              f'<b>16</b> Тәуелсіздік күні · День Независимости</span>'
              f'<span><i style="background:#e6eef7"></i><b>25–31</b> Қысқы демалыс · Каникулы</span></div>')
    return f'<div class="wds">{head}</div><div class="weeks">{"".join(rows)}</div>{legend}'


def cards_html():
    out = []
    for w in WEEKS:
        items = []
        for days, ic, kz, ru in w["items"]:
            if days:
                label = str(days[0]) if len(days) == 1 else f"{days[0]}–{days[-1]}"
                mark = (f'<div class="mk date" style="background:{w["color"]}"><b>{label}</b>'
                        f'<span>ЖЕЛТОҚСАН</span></div>')
            else:
                mark = f'<div class="mk" style="background:{w["tint"]}">{icon(ic, 22, w["color"])}</div>'
            items.append(f'<div class="it">{mark}<div class="tx"><b>{kz}</b><span>{ru}</span></div></div>')
        out.append(
            f'<div class="card">'
            f'<div class="ch" style="background:{w["color"]}"><b>{w["n"]}-АПТА</b>'
            f'<span>{w["dates"]} желтоқсан · декабря</span></div>'
            f'<div class="topic" style="color:{w["color"]}">{w["kz"]}</div>'
            f'<div class="topic-ru">{w["ru"]}</div>'
            + (f'<div class="goal" style="border-color:{w["color"]}55"><em style="color:{w["color"]}">'
               f'АПТА МАҚСАТЫ · ЦЕЛЬ НЕДЕЛИ</em><b>{w["goal"][0]}</b><span>{w["goal"][1]}</span></div>'
               if w.get("goal") else '')
            + f'<div class="its">{"".join(items)}</div></div>')
    return "".join(out)


CSS = f"""
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ background: #fff; }}
body {{ font-family: 'Montserrat', sans-serif; color: #241a26; }}
.banner {{ width: 800px; height: 1800px; position: relative; overflow: hidden; background: #fbf7fb;
  display: flex; flex-direction: column; }}

.hero {{ position: relative; height: 460px; flex: none; overflow: hidden; color: #fff;
  background: linear-gradient(160deg, #9a1a9a 0%, {BRAND} 45%, {BRAND_DARK} 100%);
  border-radius: 0 0 64px 64px; padding: 44px 56px 0; }}
.ring {{ position: absolute; border-radius: 50%; border: 34px solid rgba(255,255,255,.07); }}
.r1 {{ width: 520px; height: 520px; right: -210px; top: -190px; }}
.r2 {{ width: 280px; height: 280px; left: -170px; top: 290px; border-width: 24px; }}
.logo {{ display: flex; align-items: center; gap: 16px; position: relative; }}
.logo .wm b {{ display: block; font-size: 46px; font-weight: 900; line-height: 1; letter-spacing: 1px; }}
.logo .wm span {{ display: block; font-size: 17px; font-weight: 600; letter-spacing: 13.4px; margin-top: 4px; }}
.month {{ position: absolute; right: 56px; top: 54px; text-align: right; }}
.month b {{ display: block; font-size: 30px; font-weight: 800; letter-spacing: 3px; }}
.month span {{ display: block; font-size: 20px; font-weight: 500; opacity: .8; letter-spacing: 2px; margin-top: 2px; }}
.eyebrow {{ position: relative; margin-top: 32px; display: inline-flex; gap: 12px; align-items: center;
  background: rgba(255,255,255,.14); border-radius: 40px; padding: 10px 22px;
  font-size: 18px; font-weight: 700; letter-spacing: 2.4px; }}
.eyebrow i {{ width: 8px; height: 8px; border-radius: 50%; background: #FFC94A; display: block; }}
.title {{ position: relative; margin-top: 20px; font-weight: 900; letter-spacing: -1.5px; }}
.title .l1 {{ display: flex; align-items: baseline; gap: 14px; font-size: 66px; line-height: 76px; }}
.title .l2 {{ display: flex; align-items: baseline; gap: 14px; font-size: 66px; line-height: 76px; color: #FFC94A; }}
.title .and {{ font-size: 32px; font-weight: 800; letter-spacing: 0; color: #FFC94A; }}
.title .ay {{ font-size: 42px; color: #fff; letter-spacing: 1px; }}
.sub {{ position: relative; margin-top: 16px; font-size: 25px; font-weight: 700; opacity: .95;
  border-left: 5px solid rgba(255,255,255,.35); padding-left: 18px; line-height: 32px; }}

.cal {{ padding: 24px 54px 0; flex: none; }}
.sec {{ display: flex; align-items: baseline; justify-content: space-between; margin-bottom: 14px; }}
.sec b {{ font-size: 28px; font-weight: 900; color: {BRAND}; letter-spacing: 1px; }}
.sec span {{ font-size: 18px; font-weight: 600; color: #8a7a8c; }}
.wds {{ display: grid; grid-template-columns: repeat(7, {CELL_W}px); gap: {GAP}px; margin-bottom: {GAP}px; }}
.wd {{ text-align: center; background: {BRAND}; color: #fff; border-radius: 14px; padding: 6px 0 5px; }}
.wd.we {{ background: #b783b7; }}
.wd b {{ display: block; font-size: 21px; font-weight: 800; line-height: 1.1; }}
.wd span {{ display: block; font-size: 15px; font-weight: 500; opacity: .85; }}
.weeks {{ display: flex; flex-direction: column; gap: {GAP}px; }}
.week {{ display: grid; grid-template-columns: repeat(7, {CELL_W}px); gap: {GAP}px; }}
.cell {{ height: {CELL_H}px; border-radius: 14px; background: #fff; border: 2px solid #eadcea; position: relative; }}
.cell.we {{ background: #f3eaf3; border-color: #f3eaf3; }}
.cell.empty {{ background: transparent; border: 2px dashed #eadcea; }}
.cell.wk, .cell.hit {{ border: none; }}
.cell .num {{ position: absolute; left: 11px; top: 3px; font-size: 26px; font-weight: 800; color: #3a2a3c; }}
.cell.we .num {{ color: #9b7d9d; }}
.cell.hol {{ background: #e6eef7; border: none; }}
.cell.hol .num {{ color: #5b7fa6; }}
.cell.hit .num {{ color: #fff; }}
.cell .ic {{ position: absolute; right: 8px; bottom: 7px; display: flex; }}

.legend {{ display: flex; justify-content: space-between; margin-top: 14px; font-size: 15px; font-weight: 600;
  color: #6c5d6e; }}
.legend span {{ display: flex; align-items: center; gap: 8px; }}
.legend i {{ width: 18px; height: 18px; border-radius: 5px; display: block; }}
.legend b {{ font-weight: 800; color: #241a26; }}
.list {{ padding: 24px 54px 0; flex: none; }}
.cards {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }}
.card {{ background: #fff; border: 2px solid #eadcea; border-radius: 22px; overflow: hidden; padding-bottom: 14px; }}
.ch {{ display: flex; align-items: center; justify-content: space-between; padding: 9px 16px; color: #fff; }}
.ch b {{ font-size: 19px; font-weight: 900; letter-spacing: 1.5px; }}
.ch span {{ font-size: 14px; font-weight: 700; opacity: .92; }}
.topic {{ padding: 10px 16px 0; font-size: 18px; font-weight: 800; line-height: 22px; }}
.topic-ru {{ padding: 4px 16px 0; font-size: 13.5px; font-weight: 500; font-style: italic; line-height: 17px; color: #7a6a7d; }}
.its {{ padding: 10px 14px 0; display: flex; flex-direction: column; gap: 6px; }}
.goal {{ margin: 10px 18px 0; padding: 2px 0 2px 10px; border-left: 4px solid; }}
.goal em {{ display: block; font-style: normal; font-size: 11px; font-weight: 800; letter-spacing: 1.5px; }}
.goal b {{ display: block; font-size: 15px; font-weight: 700; line-height: 19px; margin-top: 6px; color: #241a26; }}
.goal span {{ display: block; font-size: 12.5px; font-weight: 500; font-style: italic; color: #6c5d6e; margin-top: 6px; }}
.it {{ display: flex; align-items: center; gap: 12px; }}
.mk {{ width: 40px; height: 40px; border-radius: 11px; flex: none; display: flex; align-items: center; justify-content: center; }}
.mk.date {{ width: 60px; flex-direction: column; color: #fff; text-align: center; }}
.mk.date b {{ display: block; font-size: 15px; font-weight: 900; line-height: 1; }}
.mk.date span {{ display: block; font-size: 7px; font-weight: 700; letter-spacing: .4px; margin-top: 3px; }}
.tx b {{ display: block; font-size: 15.5px; font-weight: 800; line-height: 1.15; color: #241a26; }}
.tx span {{ display: block; font-size: 12.5px; font-weight: 500; color: #6c5d6e; margin-top: 2px; }}

.foot {{ margin-top: auto; height: 90px; flex: none; background: {BRAND_DARK}; color: #fff;
  display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;
  border-radius: 46px 46px 0 0; }}
.foot b {{ display: block; font-size: 21px; font-weight: 700; font-style: italic; }}
.foot b i {{ color: #FFC94A; font-style: italic; }}
.foot span {{ display: block; font-size: 14px; font-weight: 500; font-style: italic; opacity: .8; margin-top: 4px; }}
"""


def build():
    html = f"""<!doctype html>
<html lang="kk"><head><meta charset="utf-8">
<meta name="viewport" content="width=800">
<title>Патриотизм және табандылық айы — X-баннер</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,500;0,600;0,700;0,800;0,900;1,500;1,700&display=swap" rel="stylesheet">
<style>{CSS}</style></head>
<body>
<div class="banner" id="banner">
  <section class="hero">
    <div class="ring r1"></div><div class="ring r2"></div>
    <div class="logo">{EMBLEM.format(s=78, c="#fff")}<div class="wm"><b>DOSTYQ</b><span>SCHOOL</span></div></div>
    <div class="month"><b>ЖЕЛТОҚСАН 2026</b><span>ДЕКАБРЬ</span></div>
    <div class="eyebrow"><i></i>АЙ ҚҰНДЫЛЫҒЫ · ЦЕННОСТЬ МЕСЯЦА</div>
    <div class="title">
      <div class="l1"><span>ПАТРИОТИЗМ</span><span class="and">және</span></div>
      <div class="l2"><span>ТАБАНДЫЛЫҚ</span><span class="ay">АЙЫ</span></div>
    </div>
    <div class="sub">Месяц патриотизма и упорства</div>
  </section>
  <section class="cal">
    <div class="sec"><b>ЖЕЛТОҚСАН КҮНТІЗБЕСІ</b><span>Календарь на декабрь</span></div>
    {calendar_html()}
  </section>
  <section class="list">
    <div class="sec"><b>4 АПТА — 4 ТАҚЫРЫП</b><span>4 недели — 4 темы</span></div>
    <div class="cards">{cards_html()}</div>
  </section>
  <footer class="foot">
    <b>«Тамшы тамып <i>тас тесер</i>» · Халық мақалы</b>
    <span>Капля камень точит · Народная пословица</span>
  </footer>
</div>
</body></html>
"""
    OUT.write_text(html, encoding="utf-8")
    return OUT


if __name__ == "__main__":
    print(build())
