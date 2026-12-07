#!/usr/bin/env python3
"""Ещё 5 вариантов декабрьского X-баннера «Патриотизм және табандылық айы» (80 × 180 см).

Данные (недели, мероприятия, иконки) берутся из build_december_banner.py, поэтому
содержание у всех вариантов одно — меняется только оформление:

    v2 «Ұлттық»       — цвета флага: голубой и золото, солнце, орнамент, таймлайн
    v3 «Қысқы түн»    — тёмно-синяя зимняя ночь, снежинки, карточки недель
    v4 «Минимал»      — белый фон, строгая типографика Inter, линии вместо плашек
    v5 «Плакат»       — крупные цветные блоки, календарь недельными полосами
    v6 «Жол картасы»  — месяц как маршрут из 4 этапов к Новому году

    python3 banners/build_december_variants.py   →  banners/patriotizm-tabandylyq-2026-12-v2…v6.html
"""

import calendar
import math
import pathlib

from build_december_banner import HOLIDAYS, MONTH, WEEKDAYS, WEEKS, YEAR, icon
from build_october_banner import EMBLEM
from build_october_banner_v2 import ornament

HERE = pathlib.Path(__file__).parent
ROWS = calendar.Calendar(firstweekday=0).monthdayscalendar(YEAR, MONTH)
WEEK_OF = {d: w for w in WEEKS for d in w["days"]}
HIT = {15: ("music", WEEKS[2]), 16: ("flag", WEEKS[2]), 24: ("party", WEEKS[3])}

# Все мероприятия по порядку: дата, иконка, KZ, RU, неделя.
EVENTS = [
    ("1–4", "award", "«Табандылық тарихы» стенді", "Стенд «История упорства»", WEEKS[0]),
    ("1–4", "castle", "«Ең биік башня»", "«Самая высокая башня»", WEEKS[0]),
    ("14–18", "help", "«Сұрақ бауырсақ»", "«Вопрос-баурсак»", WEEKS[2]),
    ("14–18", "up", "«Өсу көшбасшылары»", "Награждение «Лидеры роста»", WEEKS[2]),
    ("15", "music", "«Тәуелсіздік — тұғырым»", "Праздничный концерт", WEEKS[2]),
    ("16", "flag", "Тәуелсіздік күні", "День Независимости", WEEKS[2]),
    ("24", "party", "Жаңа жылдық концерт · лотерея", "Новогодний концерт и лотерея", WEEKS[3]),
    ("25", "snow", "Қысқы демалыс басталады", "Начало зимних каникул", None),
]
# Мероприятия по неделям (для карточек и маршрута).
WEEK_ITEMS = {
    1: [("1–4", "award", "«Табандылық тарихы» стенді", "Стенд «История упорства»"),
        ("1–4", "castle", "«Ең биік башня»", "«Самая высокая башня»")],
    2: [],
    3: [("15", "music", "«Тәуелсіздік — тұғырым»", "Праздничный концерт"),
        ("16", "flag", "Тәуелсіздік күні", "День Независимости"),
        ("14–18", "help", "«Сұрақ бауырсақ»", "«Вопрос-баурсак»"),
        ("14–18", "up", "«Өсу көшбасшылары»", "Награждение «Лидеры роста»")],
    4: [("24", "party", "Жаңа жылдық концерт", "Новогодний концерт"),
        ("24", "ticket", "Лотерея", "Лотерея на концерте")],
}
GOAL = ("Күнделікті жүйелі еңбекке және жақсы әдетке баулу", "Привычка трудиться каждый день")
PROVERB = ("«Тамшы тамып тас тесер»", "Капля камень точит")
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,500;0,600;0,700;0,800;'
         '0,900;1,500;1,700&family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">')


def one_line(s):
    return s.replace("<br>", " ")


def kind(d, i):
    if d == 0:
        return "empty"
    if d in HIT:
        return "hit"
    if d in HOLIDAYS:
        return "hol"
    if d in WEEK_OF:
        return "wk"
    return "we" if i >= 5 else "plain"


def page(title, css, body):
    return f"""<!doctype html>
<html lang="kk"><head><meta charset="utf-8"><meta name="viewport" content="width=800">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
{FONTS}
<style>
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ background: #fff; }}
.banner {{ width: 800px; height: 1800px; position: relative; overflow: hidden; display: flex; flex-direction: column; }}
.nw {{ white-space: nowrap; }}
{css}
</style></head>
<body><div class="banner" id="banner">
{body}
</div></body></html>
"""


def logo(color, size=70):
    return (f'<div class="logo">{EMBLEM.format(s=size, c=color)}'
            f'<div class="wm"><b>DOSTYQ</b><span>SCHOOL</span></div></div>')


def sun(size, color):
    """Солнце с флага: круг и 24 луча."""
    c = size / 2
    rays = []
    for k in range(24):
        a = 2 * math.pi * k / 24
        r1, r2 = size * 0.30, size * 0.48
        rays.append(f'<line x1="{c + r1 * math.cos(a):.1f}" y1="{c + r1 * math.sin(a):.1f}" '
                    f'x2="{c + r2 * math.cos(a):.1f}" y2="{c + r2 * math.sin(a):.1f}"/>')
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" xmlns="http://www.w3.org/2000/svg">'
            f'<circle cx="{c}" cy="{c}" r="{size * 0.24:.1f}" fill="{color}"/>'
            f'<g stroke="{color}" stroke-width="{size * 0.022:.1f}" stroke-linecap="round">{"".join(rays)}</g></svg>')


def flake(size, opacity):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="#ffffff" '
            f'stroke-opacity="{opacity}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" '
            f'xmlns="http://www.w3.org/2000/svg"><line x1="2" x2="22" y1="12" y2="12"/>'
            f'<line x1="12" x2="12" y1="2" y2="22"/><path d="m20 16-4-4 4-4"/><path d="m4 8 4 4-4 4"/>'
            f'<path d="m16 4-4 4-4-4"/><path d="m8 20 4-4 4 4"/></svg>')


# ---------------------------------------------------------------- v2 «Ұлттық»
def v2():
    BLUE, DEEP, GOLD, NAVY = "#00A3C4", "#0083A8", "#FFC94A", "#0B3B4F"
    weeks = []
    for week in ROWS:
        cells = []
        for i, d in enumerate(week):
            k = kind(d, i)
            if k == "empty":
                cells.append('<div class="c empty"></div>')
            elif k == "hit":
                ic, w = HIT[d]
                bg, fg = (DEEP, "#fff") if d == 16 else (GOLD, NAVY)
                cells.append(f'<div class="c hit" style="background:{bg}"><span class="n" style="color:{fg}">{d}</span>'
                             f'<span class="ic">{icon(ic, 22, fg)}</span></div>')
            elif k == "hol":
                ic = f'<span class="ic">{icon("snow", 22, "#5b8aa0")}</span>' if d == 25 else ""
                cells.append(f'<div class="c hol"><span class="n">{d}</span>{ic}</div>')
            elif k == "wk":
                cells.append(f'<div class="c wk" style="border-top-color:{WEEK_OF[d]["color"]}">'
                             f'<span class="n">{d}</span></div>')
            else:
                cells.append(f'<div class="c {k}"><span class="n">{d}</span></div>')
        weeks.append(f'<div class="row">{"".join(cells)}</div>')
    wds = "".join(f'<div class="wd{" we" if i >= 5 else ""}"><b>{kz}</b><span>{ru}</span></div>'
                  for i, (kz, ru) in enumerate(WEEKDAYS))
    topics = "".join(
        f'<div class="tp"><span class="chip" style="background:{w["color"]}">{w["n"]}-АПТА · {w["dates"]}</span>'
        f'<b class="nw">{one_line(w["kz"])}</b><span class="nw">{one_line(w["ru"])}</span></div>' for w in WEEKS)
    tl = "".join(
        f'<div class="ev"><div class="d nw">{d}</div>'
        f'<div class="pin" style="background:{w["color"] if w else "#7fb3c8"}">{icon(ic, 20)}</div>'
        f'<div class="t"><b class="nw">{kz}</b><span class="nw">{ru}</span></div></div>'
        for d, ic, kz, ru, w in EVENTS)
    css = f"""
body {{ font-family: 'Montserrat', sans-serif; color: {NAVY}; }}
.banner {{ background: #f3f8fb; }}
.hero {{ position: relative; height: 470px; flex: none; overflow: hidden; color: #fff; padding: 44px 56px 0;
  background: linear-gradient(180deg, {BLUE} 0%, {DEEP} 100%); border-radius: 0 0 56px 56px; }}
.sun {{ position: absolute; right: -90px; top: 40px; opacity: .22; display: flex; }}
.logo {{ display: flex; align-items: center; gap: 14px; position: relative; }}
.logo .wm b {{ display: block; font-size: 42px; font-weight: 900; line-height: 1; letter-spacing: 1px; }}
.logo .wm span {{ display: block; font-size: 15px; font-weight: 600; letter-spacing: 12.3px; margin-top: 4px; }}
.month {{ position: absolute; right: 56px; top: 50px; text-align: right; }}
.month b {{ display: block; font-size: 28px; font-weight: 800; letter-spacing: 3px; }}
.month span {{ display: block; font-size: 18px; font-weight: 600; letter-spacing: 2px; color: {GOLD}; margin-top: 2px; }}
.eyebrow {{ position: relative; display: inline-block; margin-top: 30px; border: 2px solid {GOLD}; color: {GOLD};
  border-radius: 30px; padding: 8px 20px; font-size: 16px; font-weight: 800; letter-spacing: 2.4px; }}
.title {{ position: relative; margin-top: 16px; font-weight: 900; letter-spacing: -1.5px; }}
.title div {{ display: flex; align-items: baseline; gap: 14px; font-size: 66px; line-height: 74px; }}
.title .g {{ color: {GOLD}; }}
.title .s {{ font-size: 32px; font-weight: 800; letter-spacing: 0; }}
.title .ay {{ font-size: 42px; letter-spacing: 1px; }}
.sub {{ position: relative; margin-top: 10px; font-size: 24px; font-weight: 700; }}
.orn {{ position: absolute; left: 40px; bottom: 22px; display: flex; }}
.card {{ margin: 24px 34px 0; background: #fff; border: 2px solid #d4e6ee; border-radius: 28px; padding: 20px 20px 16px; flex: none; }}
.sec {{ display: flex; align-items: baseline; justify-content: space-between; padding: 0 2px; margin-bottom: 12px; }}
.sec b {{ font-size: 26px; font-weight: 900; color: {DEEP}; letter-spacing: 1px; }}
.sec span {{ font-size: 17px; font-weight: 600; color: #6b8794; }}
.wds, .row {{ display: grid; grid-template-columns: repeat(7, 92px); gap: 8px; }}
.wds {{ margin-bottom: 8px; }}
.wd {{ text-align: center; }}
.wd b {{ display: block; font-size: 19px; font-weight: 800; color: {DEEP}; line-height: 1.1; }}
.wd span {{ display: block; font-size: 13px; font-weight: 600; color: #6b8794; }}
.wd.we b {{ color: #c99500; }}
.rows {{ display: flex; flex-direction: column; gap: 6px; }}
.c {{ height: 56px; border-radius: 12px; background: #f3f8fb; position: relative; }}
.c.empty {{ background: transparent; border: 2px dashed #d4e6ee; }}
.c.wk {{ background: #fff; border-top: 6px solid; box-shadow: none; }}
.c.wk {{ border-left: 0; border-right: 0; border-bottom: 0; }}
.c.we {{ background: #fbf6e6; }}
.c.hol {{ background: #e3f1f6; }}
.c .n {{ position: absolute; left: 10px; top: 4px; font-size: 24px; font-weight: 800; color: {NAVY}; }}
.c.wk .n {{ top: -2px; }}
.c.we .n {{ color: #c99500; }}
.c.hol .n {{ color: #5b8aa0; }}
.c .ic {{ position: absolute; right: 8px; bottom: 7px; display: flex; }}
.legend {{ display: flex; justify-content: space-between; margin-top: 12px; font-size: 14px; font-weight: 600; color: #6b8794; }}
.legend span {{ display: flex; align-items: center; gap: 8px; }}
.legend i {{ width: 16px; height: 16px; border-radius: 5px; display: block; }}
.legend b {{ color: {NAVY}; font-weight: 800; }}
.topics {{ margin: 18px 34px 0; flex: none; display: flex; flex-direction: column; gap: 8px; }}
.tp {{ display: flex; align-items: center; gap: 14px; background: #fff; border: 2px solid #d4e6ee; border-radius: 14px; padding: 8px 12px; height: 44px; }}
.tp .chip {{ color: #fff; border-radius: 8px; padding: 3px 6px; font-size: 11px; font-weight: 800; letter-spacing: .3px; width: 124px; white-space: nowrap; text-align: center; flex: none; }}
.tp b {{ font-size: 16px; font-weight: 800; color: {NAVY}; }}
.tp span.nw {{ font-size: 13px; font-weight: 500; font-style: italic; color: #6b8794; }}
.tl {{ position: relative; margin: 18px 34px 0; flex: none; }}
.tl .sec {{ padding: 0 4px; }}
.line {{ position: absolute; left: 141px; top: 60px; bottom: 18px; width: 4px; border-radius: 2px; background: {GOLD}; }}
.ev {{ position: relative; display: flex; align-items: center; height: 50px; }}
.ev + .ev {{ margin-top: 6px; }}
.ev .d {{ width: 118px; text-align: right; font-size: 24px; font-weight: 900; color: {DEEP}; margin-right: 6px; }}
.ev .pin {{ width: 40px; height: 40px; border-radius: 50%; border: 4px solid #f3f8fb; display: flex; align-items: center; justify-content: center; flex: none; }}
.ev .t {{ padding-left: 14px; }}
.ev .t b {{ display: block; font-size: 17px; font-weight: 800; line-height: 1.1; }}
.ev .t span {{ display: block; font-size: 13px; font-weight: 500; color: #6b8794; margin-top: 2px; }}
.foot {{ margin-top: auto; height: 96px; flex: none; background: {NAVY}; color: #fff; text-align: center;
  display: flex; flex-direction: column; justify-content: center; border-radius: 46px 46px 0 0; }}
.foot b {{ display: block; font-size: 23px; font-weight: 800; font-style: italic; color: {GOLD}; }}
.foot span {{ display: block; font-size: 15px; font-weight: 500; font-style: italic; opacity: .85; margin-top: 4px; }}
"""
    body = f"""
<section class="hero">
  <div class="sun">{sun(380, GOLD)}</div>
  {logo("#fff")}
  <div class="month"><b>ЖЕЛТОҚСАН 2026</b><span>ДЕКАБРЬ</span></div>
  <div class="eyebrow">АЙ ҚҰНДЫЛЫҒЫ · ЦЕННОСТЬ МЕСЯЦА</div>
  <div class="title"><div><span>ПАТРИОТИЗМ</span><span class="s g">және</span></div>
    <div><span class="g">ТАБАНДЫЛЫҚ</span><span class="ay">АЙЫ</span></div></div>
  <div class="sub">Месяц патриотизма и упорства</div>
  <div class="orn">{ornament(720, GOLD)}</div>
</section>
<section class="card">
  <div class="sec"><b>ЖЕЛТОҚСАН КҮНТІЗБЕСІ</b><span>Календарь на декабрь</span></div>
  <div class="wds">{wds}</div>
  <div class="rows">{"".join(weeks)}</div>
  <div class="legend"><span><i style="background:{GOLD}"></i><b>15 · 24</b> Іс-шара · Мероприятие</span>
    <span><i style="background:{DEEP}"></i><b>16</b> Тәуелсіздік күні</span>
    <span><i style="background:#e3f1f6"></i><b>25–31</b> Демалыс · Каникулы</span></div>
</section>
<section class="topics">{topics}</section>
<section class="tl">
  <div class="sec"><b>АЙ ІС-ШАРАЛАРЫ</b><span>Мероприятия месяца</span></div>
  <div class="line"></div>{tl}
</section>
<footer class="foot"><b>{PROVERB[0]} · Халық мақалы</b><span>{PROVERB[1]} · Народная пословица</span></footer>
"""
    return page("Патриотизм және табандылық айы — Ұлттық", css, body)


# ---------------------------------------------------------------- v3 «Қысқы түн»
def v3():
    ICE, GOLD = "#9FD8FF", "#FFC94A"
    weeks = []
    for week in ROWS:
        cells = []
        for i, d in enumerate(week):
            k = kind(d, i)
            if k == "empty":
                cells.append('<div class="c empty"></div>')
            elif k == "hit":
                ic, w = HIT[d]
                cells.append(f'<div class="c hit" style="background:{w["color"]}"><span class="n">{d}</span>'
                             f'<span class="ic">{icon(ic, 22)}</span></div>')
            elif k == "hol":
                ic = f'<span class="ic">{icon("snow", 22, ICE)}</span>' if d == 25 else ""
                cells.append(f'<div class="c hol"><span class="n">{d}</span>{ic}</div>')
            elif k == "wk":
                cells.append(f'<div class="c wk" style="border-bottom-color:{WEEK_OF[d]["color"]}">'
                             f'<span class="n">{d}</span></div>')
            else:
                cells.append(f'<div class="c {k}"><span class="n">{d}</span></div>')
        weeks.append(f'<div class="row">{"".join(cells)}</div>')
    wds = "".join(f'<div class="wd{" we" if i >= 5 else ""}"><b>{kz}</b><span>{ru}</span></div>'
                  for i, (kz, ru) in enumerate(WEEKDAYS))
    cards = []
    for w in WEEKS:
        items = []
        for d, ic, kz, ru in WEEK_ITEMS[w["n"]]:
            items.append(f'<div class="it"><div class="dt" style="background:{w["color"]}"><b>{d}</b></div>'
                         f'<div class="tx"><b class="nw">{kz}</b><span class="nw">{ru}</span></div></div>')
        if not items:
            items.append(f'<div class="goal" style="border-color:{w["color"]}"><em style="color:{w["color"]}">'
                         f'АПТА МАҚСАТЫ · ЦЕЛЬ НЕДЕЛИ</em><b>Күнделікті жүйелі еңбекке<br>және жақсы әдетке баулу</b>'
                         f'<span class="nw">{GOAL[1]}</span></div>')
        cards.append(f'<div class="cd" style="border-top-color:{w["color"]}">'
                     f'<div class="hd"><b style="color:{w["color"]}">{w["n"]}-АПТА</b>'
                     f'<span>{w["dates"]} желтоқсан</span></div>'
                     f'<div class="tk">{w["kz"]}</div><div class="tr">{w["ru"]}</div>{"".join(items)}</div>')
    flakes = "".join(f'<div class="fl" style="left:{x}px;top:{y}px">{flake(s, o)}</div>'
                     for x, y, s, o in [(560, 120, 240, .10), (-60, 330, 180, .08), (690, 520, 130, .09),
                                        (20, 1040, 110, .07), (650, 1250, 170, .07), (300, 1600, 90, .08)])
    css = f"""
body {{ font-family: 'Montserrat', sans-serif; color: #fff; }}
.banner {{ background: linear-gradient(180deg, #0B1C3D 0%, #13305F 55%, #1D4683 100%); }}
.fl {{ position: absolute; display: flex; }}
.hero {{ position: relative; height: 490px; flex: none; padding: 50px 56px 0; }}
.logo {{ display: flex; align-items: center; gap: 14px; }}
.logo .wm b {{ display: block; font-size: 42px; font-weight: 900; line-height: 1; letter-spacing: 1px; }}
.logo .wm span {{ display: block; font-size: 15px; font-weight: 600; letter-spacing: 12.3px; margin-top: 4px; }}
.month {{ position: absolute; right: 56px; top: 52px; text-align: right; }}
.month b {{ display: block; font-size: 28px; font-weight: 800; letter-spacing: 3px; }}
.month span {{ display: block; font-size: 18px; font-weight: 600; letter-spacing: 2px; color: {ICE}; margin-top: 2px; }}
.eyebrow {{ display: inline-block; margin-top: 34px; background: rgba(255,255,255,.10); border-radius: 30px;
  padding: 9px 20px; font-size: 16px; font-weight: 800; letter-spacing: 2.4px; color: {ICE}; }}
.title {{ margin-top: 18px; font-weight: 900; letter-spacing: -1.5px; }}
.title div {{ display: flex; align-items: baseline; gap: 14px; font-size: 66px; line-height: 74px; }}
.title .i {{ color: {ICE}; }}
.title .s {{ font-size: 32px; font-weight: 800; letter-spacing: 0; color: {GOLD}; }}
.title .ay {{ font-size: 42px; letter-spacing: 1px; }}
.sub {{ margin-top: 12px; font-size: 24px; font-weight: 600; color: rgba(255,255,255,.85); }}
.cal {{ position: relative; padding: 0 54px; flex: none; }}
.sec {{ display: flex; align-items: baseline; justify-content: space-between; margin-bottom: 12px; }}
.sec b {{ font-size: 26px; font-weight: 900; letter-spacing: 1px; }}
.sec span {{ font-size: 17px; font-weight: 600; color: {ICE}; }}
.wds, .row {{ display: grid; grid-template-columns: repeat(7, 92px); gap: 8px; }}
.wds {{ margin-bottom: 8px; }}
.wd {{ text-align: center; border-bottom: 2px solid rgba(255,255,255,.25); padding-bottom: 6px; }}
.wd b {{ display: block; font-size: 19px; font-weight: 800; line-height: 1.1; }}
.wd span {{ display: block; font-size: 13px; font-weight: 500; color: rgba(255,255,255,.6); }}
.wd.we b {{ color: {ICE}; }}
.rows {{ display: flex; flex-direction: column; gap: 8px; }}
.c {{ height: 72px; border-radius: 14px; background: rgba(255,255,255,.07); position: relative; }}
.c.empty {{ background: transparent; }}
.c.wk {{ border-bottom: 5px solid; }}
.c.we {{ background: rgba(255,255,255,.04); }}
.c.hol {{ background: rgba(159,216,255,.16); }}
.c .n {{ position: absolute; left: 10px; top: 4px; font-size: 25px; font-weight: 800; color: #fff; }}
.c.we .n {{ color: rgba(255,255,255,.5); }}
.c.hol .n {{ color: {ICE}; }}
.c .ic {{ position: absolute; right: 8px; bottom: 8px; display: flex; }}
.legend {{ display: flex; justify-content: space-between; margin-top: 12px; font-size: 14px; font-weight: 600; color: rgba(255,255,255,.75); }}
.legend span {{ display: flex; align-items: center; gap: 8px; }}
.legend i {{ width: 16px; height: 16px; border-radius: 5px; display: block; }}
.legend b {{ color: #fff; font-weight: 800; }}
.list {{ position: relative; padding: 34px 54px 0; flex: none; }}
.cards {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }}
.cd {{ background: rgba(255,255,255,.07); border-top: 6px solid; border-radius: 20px; padding: 14px 16px 16px; }}
.hd {{ display: flex; justify-content: space-between; align-items: baseline; }}
.hd b {{ font-size: 20px; font-weight: 900; letter-spacing: 1.5px; }}
.hd span {{ font-size: 13px; font-weight: 700; color: rgba(255,255,255,.7); }}
.tk {{ margin-top: 8px; font-size: 17px; font-weight: 800; line-height: 21px; }}
.tr {{ margin-top: 4px; font-size: 13px; font-weight: 500; font-style: italic; line-height: 16px; color: {ICE}; }}
.it {{ display: flex; align-items: center; gap: 10px; margin-top: 12px; }}
.dt {{ width: 58px; height: 36px; border-radius: 10px; flex: none; display: flex; align-items: center; justify-content: center; }}
.dt b {{ font-size: 15px; font-weight: 900; }}
.tx b {{ display: block; font-size: 14.5px; font-weight: 800; line-height: 1.15; }}
.tx span {{ display: block; font-size: 12px; font-weight: 500; color: rgba(255,255,255,.7); margin-top: 2px; }}
.goal {{ margin-top: 12px; border-left: 4px solid; padding: 2px 0 2px 10px; }}
.goal em {{ display: block; font-style: normal; font-size: 11px; font-weight: 800; letter-spacing: 1.5px; }}
.goal b {{ display: block; font-size: 15px; font-weight: 700; line-height: 19px; margin-top: 6px; }}
.goal span {{ display: block; font-size: 12.5px; font-weight: 500; font-style: italic; color: {ICE}; margin-top: 6px; }}
.foot {{ position: relative; margin-top: auto; height: 96px; flex: none; text-align: center; display: flex;
  flex-direction: column; justify-content: center; border-top: 2px solid rgba(255,255,255,.18); }}
.foot b {{ display: block; font-size: 23px; font-weight: 800; font-style: italic; }}
.foot b i {{ color: {ICE}; font-style: italic; }}
.foot span {{ display: block; font-size: 15px; font-weight: 500; font-style: italic; color: rgba(255,255,255,.75); margin-top: 4px; }}
"""
    body = f"""
{flakes}
<section class="hero">
  {logo("#fff")}
  <div class="month"><b>ЖЕЛТОҚСАН 2026</b><span>ДЕКАБРЬ</span></div>
  <div class="eyebrow">АЙ ҚҰНДЫЛЫҒЫ · ЦЕННОСТЬ МЕСЯЦА</div>
  <div class="title"><div><span>ПАТРИОТИЗМ</span><span class="s">және</span></div>
    <div><span class="i">ТАБАНДЫЛЫҚ</span><span class="ay">АЙЫ</span></div></div>
  <div class="sub">Месяц патриотизма и упорства</div>
</section>
<section class="cal">
  <div class="sec"><b>ЖЕЛТОҚСАН КҮНТІЗБЕСІ</b><span>Календарь на декабрь</span></div>
  <div class="wds">{wds}</div>
  <div class="rows">{"".join(weeks)}</div>
  <div class="legend"><span><i style="background:{WEEKS[2]["color"]}"></i><b>16</b> Тәуелсіздік күні · День Независимости</span>
    <span><i style="background:rgba(159,216,255,.35)"></i><b>25–31</b> Қысқы демалыс</span></div>
</section>
<section class="list"><div class="cards">{"".join(cards)}</div></section>
<footer class="foot"><b>«Тамшы тамып <i>тас тесер</i>» · Халық мақалы</b><span>{PROVERB[1]} · Народная пословица</span></footer>
"""
    return page("Патриотизм және табандылық айы — Қысқы түн", css, body)


# ---------------------------------------------------------------- v4 «Минимал»
def v4():
    INK, ACC, GREY = "#111111", "#800080", "#8a8a8a"
    labels = {15: "Концерт", 16: "Тәуелсіздік<br>күні", 24: "Жаңа жыл<br>концерті", 25: "Демалыс"}
    weeks = []
    for week in ROWS:
        cells = []
        for i, d in enumerate(week):
            k = kind(d, i)
            if k == "empty":
                cells.append('<div class="c empty"></div>')
                continue
            lab = f'<span class="lb">{labels[d]}</span>' if d in labels else ""
            cells.append(f'<div class="c {k}"><span class="n">{d}</span>{lab}</div>')
        weeks.append(f'<div class="row">{"".join(cells)}</div>')
    wds = "".join(f'<div class="wd{" we" if i >= 5 else ""}"><b>{kz}</b><span>{ru}</span></div>'
                  for i, (kz, ru) in enumerate(WEEKDAYS))
    blocks = []
    for w in WEEKS:
        lines = [f'<div class="ln"><b class="nw">{(d + " · ") if not d.startswith(("1–", "14–")) else ""}{kz}</b>'
                 f'<span class="nw">{ru}</span></div>' for d, ic, kz, ru in WEEK_ITEMS[w["n"]]]
        if not lines:
            lines = [f'<div class="ln"><b class="nw">Мақсат: {GOAL[0][:24]}…</b></div>']
            lines = [f'<div class="ln"><b class="nw">Мақсат — жүйелі еңбек пен жақсы әдет</b>'
                     f'<span class="nw">Цель — привычка трудиться каждый день</span></div>']
        blocks.append(f'<div class="blk"><div class="no"><b>0{w["n"]}</b><span class="nw">{w["dates"]} желтоқсан</span></div>'
                      f'<div class="bd"><div class="tk nw">{one_line(w["kz"])}</div>'
                      f'<div class="tr nw">{one_line(w["ru"])}</div>{"".join(lines)}</div></div>')
    css = f"""
body {{ font-family: 'Inter', sans-serif; color: {INK}; }}
.banner {{ background: #ffffff; padding: 0 54px; }}
.top {{ display: flex; align-items: center; justify-content: space-between; padding-top: 48px; flex: none; }}
.logo {{ display: flex; align-items: center; gap: 12px; }}
.logo .wm b {{ display: block; font-family: 'Montserrat'; font-size: 34px; font-weight: 900; line-height: 1; letter-spacing: 1px; }}
.logo .wm span {{ display: block; font-family: 'Montserrat'; font-size: 12.5px; font-weight: 600; letter-spacing: 10px; margin-top: 3px; }}
.month {{ text-align: right; }}
.month b {{ display: block; font-size: 24px; font-weight: 800; letter-spacing: 1px; }}
.month span {{ display: block; font-size: 16px; font-weight: 500; color: {GREY}; margin-top: 2px; }}
.rule {{ height: 8px; background: {INK}; margin-top: 26px; flex: none; }}
.thin {{ height: 2px; background: {INK}; flex: none; }}
.eyebrow {{ margin-top: 24px; font-size: 15px; font-weight: 700; letter-spacing: 3px; color: {ACC}; flex: none; }}
.title {{ margin-top: 8px; font-weight: 900; letter-spacing: -3px; flex: none; }}
.title div {{ font-size: 76px; line-height: 78px; display: flex; align-items: baseline; gap: 16px; }}
.title .a {{ color: {ACC}; }}
.title .s {{ font-size: 30px; font-weight: 600; letter-spacing: 0; color: {GREY}; }}
.sub {{ margin: 14px 0 24px; font-size: 22px; font-weight: 500; color: {GREY}; flex: none; }}
.sec {{ display: flex; align-items: baseline; justify-content: space-between; margin: 22px 0 12px; flex: none; }}
.sec b {{ font-size: 15px; font-weight: 800; letter-spacing: 3px; }}
.sec span {{ font-size: 15px; font-weight: 500; color: {GREY}; }}
.wds, .row {{ display: grid; grid-template-columns: repeat(7, 92px); gap: 8px; flex: none; }}
.wd b {{ display: block; font-size: 16px; font-weight: 800; }}
.wd span {{ display: block; font-size: 12px; font-weight: 500; color: {GREY}; }}
.wd.we b {{ color: {GREY}; }}
.rows {{ display: flex; flex-direction: column; gap: 5px; margin-top: 8px; flex: none; }}
.c {{ height: 62px; border-top: 2px solid {INK}; position: relative; }}
.c.empty {{ border-top-color: #dddddd; }}
.c.we, .c.hol {{ border-top-color: #cfcfcf; }}
.c .n {{ position: absolute; left: 0; top: 4px; font-size: 26px; font-weight: 700; }}
.c.we .n {{ color: #b5b5b5; }}
.c.hol .n {{ color: #6b8aa6; }}
.c.hit {{ border-top: 6px solid {ACC}; }}
.c.hit .n {{ color: {ACC}; top: 0; font-weight: 900; }}
.c.wk .n {{ font-weight: 800; }}
.c .lb {{ position: absolute; left: 0; top: 34px; font-size: 11px; font-weight: 700; line-height: 13px; color: {ACC}; }}
.c.hol .lb {{ color: #6b8aa6; }}
.note {{ margin-top: 12px; font-size: 14px; font-weight: 500; color: {GREY}; flex: none; }}
.note b {{ color: {INK}; font-weight: 700; }}
.blk {{ display: flex; border-top: 2px solid {INK}; padding: 14px 0 14px; flex: none; }}
.no {{ width: 150px; flex: none; }}
.no b {{ display: block; font-size: 52px; font-weight: 900; line-height: 52px; letter-spacing: -2px; }}
.no span {{ display: block; font-size: 13px; font-weight: 600; color: {GREY}; margin-top: 4px; }}
.bd {{ flex: 1; }}
.tk {{ font-size: 21px; font-weight: 800; letter-spacing: -.3px; }}
.tr {{ font-size: 14px; font-weight: 500; color: {GREY}; margin-top: 2px; }}
.ln {{ margin-top: 8px; display: flex; flex-direction: column; }}
.ln b {{ font-size: 15px; font-weight: 700; color: {ACC}; }}
.ln span {{ font-size: 12.5px; font-weight: 500; color: {GREY}; margin-top: 1px; }}
.foot {{ margin-top: auto; border-top: 8px solid {INK}; padding: 18px 0 34px; display: flex; justify-content: space-between; align-items: baseline; flex: none; }}
.foot b {{ font-size: 24px; font-weight: 800; letter-spacing: -.5px; }}
.foot span {{ font-size: 14px; font-weight: 500; color: {GREY}; }}
"""
    body = f"""
<header class="top">{logo(INK, 56)}<div class="month"><b>ЖЕЛТОҚСАН 2026</b><span>Декабрь</span></div></header>
<div class="rule"></div>
<div class="eyebrow">АЙ ҚҰНДЫЛЫҒЫ — ЦЕННОСТЬ МЕСЯЦА</div>
<div class="title"><div><span>ПАТРИОТИЗМ</span></div><div><span class="s">және</span><span class="a">ТАБАНДЫЛЫҚ</span></div>
  <div><span>АЙЫ</span></div></div>
<div class="sub">Месяц патриотизма и упорства</div>
<div class="thin"></div>
<div class="sec"><b>КҮНТІЗБЕ</b><span>Календарь на декабрь</span></div>
<div class="wds">{wds}</div>
<div class="rows">{"".join(weeks)}</div>
<div class="note"><b>25 желтоқсаннан</b> — қысқы демалыс · <b>с 25 декабря</b> — зимние каникулы</div>
<div class="sec"><b>4 АПТА</b><span>4 недели</span></div>
{"".join(blocks)}
<footer class="foot"><b>{PROVERB[0]}</b><span>{PROVERB[1]} · Халық мақалы</span></footer>
"""
    return page("Патриотизм және табандылық айы — Минимал", css, body)


# ---------------------------------------------------------------- v5 «Плакат»
def v5():
    NAVY, ORANGE, CREAM = "#1D1B4C", "#F26B1D", "#FFF3E4"
    row_meta = [(WEEKS[0], "1-АПТА", "1–4"), (WEEKS[1], "2-АПТА", "7–11"), (WEEKS[2], "3-АПТА", "14–18"),
                (WEEKS[3], "4-АПТА", "21–24"), (None, "ДЕМАЛЫС", "Каникулы")]
    rows = []
    for (w, lab, dates), week in zip(row_meta, ROWS):
        circles = []
        for i, d in enumerate(week):
            k = kind(d, i)
            if k == "empty":
                circles.append('<div class="o empty"></div>')
            else:
                circles.append(f'<div class="o {k}"><span>{d}</span></div>')
        bg = w["color"] if w else "#7FA9D6"
        rows.append(f'<div class="strip" style="background:{bg}"><div class="lab"><b>{lab}</b><span>{dates}</span></div>'
                    f'{"".join(circles)}</div>')
    wds = "".join(f'<div class="wd"><b>{kz}</b></div>' for kz, ru in WEEKDAYS)
    keys = "".join(f'<div class="key"><b>{d}</b><span class="nw">{t}</span></div>'
                   for d, t in [("15", "Концерт"), ("16", "Тәуелсіздік күні"), ("24", "Жаңа жыл · лотерея")])
    blocks = []
    for w in WEEKS:
        lines = [f'<div class="ln"><b class="nw">{kz}</b><span class="nw">{(d + " · ") if len(d) <= 2 else ""}{ru}</span></div>'
                 for d, ic, kz, ru in WEEK_ITEMS[w["n"]]]
        if not lines:
            lines = [f'<div class="ln"><b>Мақсат: күнделікті жүйелі<br>еңбек пен жақсы әдет</b>'
                     f'<span class="nw">Цель: трудиться каждый день</span></div>']
        blocks.append(f'<div class="bk" style="background:{w["color"]}"><div class="bh"><b>{w["n"]}</b>'
                      f'<span>АПТА<br>{w["dates"]} желт.</span></div>'
                      f'<div class="tk">{w["kz"]}</div><div class="tr">{w["ru"]}</div>{"".join(lines)}</div>')
    css = f"""
body {{ font-family: 'Montserrat', sans-serif; color: {NAVY}; }}
.banner {{ background: {CREAM}; }}
.hero {{ height: 500px; flex: none; background: {NAVY}; color: {CREAM}; padding: 46px 56px 0; position: relative; }}
.logo {{ display: flex; align-items: center; gap: 14px; }}
.logo .wm b {{ display: block; font-size: 40px; font-weight: 900; line-height: 1; letter-spacing: 1px; }}
.logo .wm span {{ display: block; font-size: 14.5px; font-weight: 600; letter-spacing: 11.6px; margin-top: 4px; }}
.pill {{ position: absolute; right: 56px; top: 60px; background: {ORANGE}; color: #fff; border-radius: 30px;
  padding: 9px 20px; font-size: 18px; font-weight: 800; letter-spacing: 2px; }}
.eyebrow {{ margin-top: 34px; font-size: 16px; font-weight: 800; letter-spacing: 3px; color: {ORANGE}; }}
.title {{ margin-top: 10px; font-weight: 900; letter-spacing: -3px; }}
.title div {{ font-size: 72px; line-height: 76px; display: flex; align-items: baseline; gap: 16px; white-space: nowrap; }}
.title .or {{ color: {ORANGE}; }}
.title .s {{ font-size: 32px; letter-spacing: 0; font-weight: 800; }}
.title .r {{ font-size: 22px; line-height: 26px; letter-spacing: 0; font-weight: 600; opacity: .85; }}
.cal {{ padding: 30px 54px 0; flex: none; }}
.sec {{ display: flex; align-items: baseline; justify-content: space-between; margin-bottom: 10px; }}
.sec b {{ font-size: 28px; font-weight: 900; letter-spacing: 1px; }}
.sec span {{ font-size: 17px; font-weight: 600; color: #8a7f74; }}
.wds {{ display: grid; grid-template-columns: 150px repeat(7, 77px); margin-bottom: 8px; }}
.wds::before {{ content: ""; }}
.wd {{ text-align: center; }}
.wd b {{ font-size: 16px; font-weight: 800; }}
.strips {{ display: flex; flex-direction: column; gap: 8px; }}
.strip {{ height: 66px; border-radius: 33px; display: grid; grid-template-columns: 150px repeat(7, 77px); align-items: center; }}
.lab {{ padding-left: 24px; color: #fff; }}
.lab b {{ display: block; font-size: 19px; font-weight: 900; letter-spacing: 1px; line-height: 1.1; }}
.lab span {{ display: block; font-size: 13px; font-weight: 700; opacity: .9; }}
.o {{ width: 54px; height: 54px; border-radius: 50%; background: #fff; justify-self: center; display: flex;
  align-items: center; justify-content: center; }}
.o span {{ font-size: 22px; font-weight: 900; }}
.o.empty {{ background: transparent; }}
.o.we {{ background: rgba(255,255,255,.55); }}
.o.hol {{ background: #e4f0fb; }}
.o.hol span {{ color: #4f79a6; }}
.o.hit {{ background: {NAVY}; }}
.o.hit span {{ color: #fff; }}
.keys {{ display: flex; gap: 10px; margin-top: 14px; }}
.key {{ flex: 1; display: flex; align-items: center; gap: 10px; background: {NAVY}; color: #fff; border-radius: 14px; padding: 8px 12px; }}
.key b {{ font-size: 22px; font-weight: 900; color: {ORANGE}; }}
.key span {{ font-size: 14px; font-weight: 700; }}
.list {{ padding: 22px 54px 0; flex: none; }}
.blocks {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }}
.bk {{ border-radius: 24px; padding: 16px 18px 18px; color: #fff; }}
.bh {{ display: flex; align-items: center; gap: 12px; }}
.bh b {{ font-size: 56px; font-weight: 900; line-height: 52px; }}
.bh span {{ font-size: 13px; font-weight: 800; letter-spacing: 1px; line-height: 16px; }}
.tk {{ margin-top: 8px; font-size: 18px; font-weight: 900; line-height: 22px; }}
.tr {{ margin-top: 4px; font-size: 13px; font-weight: 600; font-style: italic; line-height: 16px; opacity: .85; }}
.ln {{ margin-top: 10px; }}
.ln b {{ display: block; font-size: 15px; font-weight: 800; line-height: 18px; }}
.ln span {{ display: block; font-size: 12px; font-weight: 600; opacity: .85; margin-top: 2px; }}
.foot {{ margin-top: auto; height: 100px; flex: none; background: {NAVY}; color: {CREAM}; display: flex;
  align-items: center; justify-content: center; gap: 22px; }}
.foot b {{ font-size: 30px; font-weight: 900; color: {ORANGE}; letter-spacing: -.5px; }}
.foot span {{ font-size: 16px; font-weight: 600; line-height: 20px; }}
"""
    body = f"""
<section class="hero">
  {logo(CREAM, 64)}
  <div class="pill">ЖЕЛТОҚСАН · 2026</div>
  <div class="eyebrow">АЙ ҚҰНДЫЛЫҒЫ · ЦЕННОСТЬ МЕСЯЦА</div>
  <div class="title"><div><span>ПАТРИОТИЗМ</span><span class="s or">және</span></div>
    <div><span class="or">ТАБАНДЫЛЫҚ</span></div>
    <div><span>АЙЫ</span><span class="r">Месяц патриотизма<br>и упорства</span></div></div>
</section>
<section class="cal">
  <div class="sec"><b>ЖЕЛТОҚСАН</b><span>Декабрь 2026</span></div>
  <div class="wds">{wds}</div>
  <div class="strips">{"".join(rows)}</div>
  <div class="keys">{keys}</div>
</section>
<section class="list"><div class="blocks">{"".join(blocks)}</div></section>
<footer class="foot"><b>{PROVERB[0]}</b><span>{PROVERB[1]}<br>Халық мақалы</span></footer>
"""
    return page("Патриотизм және табандылық айы — Плакат", css, body)


# ---------------------------------------------------------------- v6 «Жол картасы»
def v6():
    PU, GOLD, INK, SOFT = "#800080", "#F2A20C", "#241a26", "#7a6a7d"
    weeks = []
    for week in ROWS:
        cells = []
        for i, d in enumerate(week):
            k = kind(d, i)
            if k == "empty":
                cells.append('<div class="c empty"></div>')
            elif k == "hit":
                ic, w = HIT[d]
                cells.append(f'<div class="c hit" style="background:{w["color"]}"><span class="n">{d}</span>'
                             f'<span class="ic">{icon(ic, 18)}</span></div>')
            elif k == "hol":
                cells.append(f'<div class="c hol"><span class="n">{d}</span></div>')
            elif k == "wk":
                w = WEEK_OF[d]
                cells.append(f'<div class="c wk" style="background:{w["tint"]}"><span class="n" style="color:{w["color"]}">{d}</span></div>')
            else:
                cells.append(f'<div class="c {k}"><span class="n">{d}</span></div>')
        weeks.append(f'<div class="row">{"".join(cells)}</div>')
    wds = "".join(f'<div class="wd{" we" if i >= 5 else ""}">{kz}</div>' for i, (kz, ru) in enumerate(WEEKDAYS))
    stops = []
    for w in WEEKS:
        pills = [f'<div class="pl"><span class="pi" style="background:{w["tint"]}">{icon(ic, 18, w["color"])}</span>'
                 f'<b class="nw">{(d + " · ") if len(d) <= 2 else ""}{kz}</b><span class="nw">{ru}</span></div>'
                 for d, ic, kz, ru in WEEK_ITEMS[w["n"]]]
        if not pills:
            pills = [f'<div class="pl"><span class="pi" style="background:{w["tint"]}">{icon("up", 18, w["color"])}</span>'
                     f'<b class="nw">Мақсат: жүйелі еңбек, жақсы әдет</b><span class="nw">трудиться каждый день</span></div>']
        stops.append(f'<div class="st"><div class="dot" style="background:{w["color"]}"><b>{w["n"]}</b></div>'
                     f'<div class="sb"><div class="when" style="color:{w["color"]}">{w["n"]}-АПТА · {w["dates"]} ЖЕЛТОҚСАН</div>'
                     f'<div class="tk nw">{one_line(w["kz"])}</div><div class="tr nw">{one_line(w["ru"])}</div>'
                     f'{"".join(pills)}</div></div>')
    stops.append(f'<div class="st fin"><div class="dot" style="background:{GOLD}">{icon("party", 28)}</div>'
                 f'<div class="sb"><div class="when" style="color:{GOLD}">25 ЖЕЛТОҚСАН · ФИНИШ</div>'
                 f'<div class="tk nw">Қысқы демалыс — Жаңа жылға!</div><div class="tr nw">Зимние каникулы — с Новым годом!</div></div></div>')
    css = f"""
body {{ font-family: 'Montserrat', sans-serif; color: {INK}; }}
.banner {{ background: #F6F2FA; }}
.hero {{ height: 400px; flex: none; background: #fff; border-radius: 0 0 48px 48px; padding: 42px 56px 0; position: relative;
  border-bottom: 8px solid {PU}; }}
.logo {{ display: flex; align-items: center; gap: 14px; }}
.logo .wm b {{ display: block; font-size: 40px; font-weight: 900; line-height: 1; letter-spacing: 1px; color: {PU}; }}
.logo .wm span {{ display: block; font-size: 14.5px; font-weight: 600; letter-spacing: 11.6px; margin-top: 4px; color: {PU}; }}
.month {{ position: absolute; right: 56px; top: 48px; text-align: right; }}
.month b {{ display: block; font-size: 26px; font-weight: 800; letter-spacing: 2px; color: {PU}; }}
.month span {{ display: block; font-size: 17px; font-weight: 600; color: {GOLD}; margin-top: 2px; letter-spacing: 2px; }}
.eyebrow {{ margin-top: 30px; font-size: 15px; font-weight: 800; letter-spacing: 3px; color: {GOLD}; }}
.title {{ margin-top: 8px; font-weight: 900; letter-spacing: -1.5px; }}
.title div {{ display: flex; align-items: baseline; gap: 14px; font-size: 64px; line-height: 70px; color: {PU}; }}
.title .g {{ color: {GOLD}; }}
.title .s {{ font-size: 30px; letter-spacing: 0; font-weight: 800; color: {GOLD}; }}
.title .ay {{ font-size: 40px; letter-spacing: 1px; }}
.sub {{ margin-top: 10px; font-size: 22px; font-weight: 600; color: {SOFT}; }}
.cal {{ padding: 26px 54px 0; flex: none; }}
.sec {{ display: flex; align-items: baseline; justify-content: space-between; margin-bottom: 10px; }}
.sec b {{ font-size: 24px; font-weight: 900; letter-spacing: 1px; color: {PU}; }}
.sec span {{ font-size: 16px; font-weight: 600; color: {SOFT}; }}
.wds, .row {{ display: grid; grid-template-columns: repeat(7, 92px); gap: 8px; }}
.wd {{ text-align: center; font-size: 15px; font-weight: 800; color: {PU}; margin-bottom: 6px; }}
.wd.we {{ color: #b783b7; }}
.rows {{ display: flex; flex-direction: column; gap: 6px; }}
.c {{ height: 52px; border-radius: 10px; background: #fff; position: relative; }}
.c.empty {{ background: transparent; }}
.c.we {{ background: #efe6f2; }}
.c.hol {{ background: #e6eef7; }}
.c .n {{ position: absolute; left: 9px; top: 10px; font-size: 22px; font-weight: 800; color: #3a2a3c; }}
.c.we .n {{ color: #9b7d9d; }}
.c.hol .n {{ color: #5b7fa6; }}
.c.hit .n {{ color: #fff; }}
.c .ic {{ position: absolute; right: 8px; top: 17px; display: flex; }}
.road {{ position: relative; padding: 26px 54px 0 54px; flex: none; }}
.road .line {{ position: absolute; left: 89px; top: 100px; bottom: 30px; width: 6px; border-radius: 3px; background: #dcc7e3; }}
.st {{ position: relative; display: flex; gap: 22px; margin-top: 22px; }}
.dot {{ width: 76px; height: 76px; border-radius: 50%; flex: none; display: flex; align-items: center; justify-content: center;
  border: 6px solid #F6F2FA; }}
.dot b {{ font-size: 34px; font-weight: 900; color: #fff; }}
.sb {{ flex: 1; padding-top: 4px; }}
.when {{ font-size: 13px; font-weight: 800; letter-spacing: 1.5px; }}
.tk {{ font-size: 21px; font-weight: 900; margin-top: 3px; }}
.tr {{ font-size: 13.5px; font-weight: 500; font-style: italic; color: {SOFT}; margin-top: 2px; }}
.pl {{ display: flex; align-items: center; gap: 10px; margin-top: 8px; background: #fff; border-radius: 12px; padding: 5px 12px 5px 5px; height: 38px; }}
.pi {{ width: 28px; height: 28px; border-radius: 8px; display: flex; align-items: center; justify-content: center; flex: none; }}
.pl b {{ font-size: 14px; font-weight: 800; }}
.pl span.nw {{ font-size: 12px; font-weight: 500; color: {SOFT}; }}
.foot {{ margin-top: auto; height: 90px; flex: none; background: {PU}; color: #fff; text-align: center; display: flex;
  flex-direction: column; justify-content: center; border-radius: 44px 44px 0 0; }}
.foot b {{ display: block; font-size: 22px; font-weight: 800; font-style: italic; }}
.foot b i {{ color: #FFC94A; font-style: italic; }}
.foot span {{ display: block; font-size: 14px; font-weight: 500; font-style: italic; opacity: .85; margin-top: 4px; }}
"""
    body = f"""
<section class="hero">
  {logo(PU, 64)}
  <div class="month"><b>ЖЕЛТОҚСАН 2026</b><span>ДЕКАБРЬ</span></div>
  <div class="eyebrow">АЙ ҚҰНДЫЛЫҒЫ · ЦЕННОСТЬ МЕСЯЦА</div>
  <div class="title"><div><span>ПАТРИОТИЗМ</span><span class="s">және</span></div>
    <div><span class="g">ТАБАНДЫЛЫҚ</span><span class="ay">АЙЫ</span></div></div>
  <div class="sub">Месяц патриотизма и упорства</div>
</section>
<section class="cal">
  <div class="sec"><b>ЖЕЛТОҚСАН КҮНТІЗБЕСІ</b><span>Календарь на декабрь</span></div>
  <div class="wds">{wds}</div>
  <div class="rows">{"".join(weeks)}</div>
</section>
<section class="road">
  <div class="sec"><b>АЙ ЖОЛ КАРТАСЫ</b><span>Маршрут месяца</span></div>
  <div class="line"></div>{"".join(stops)}
</section>
<footer class="foot"><b>«Тамшы тамып <i>тас тесер</i>» · Халық мақалы</b><span>{PROVERB[1]} · Народная пословица</span></footer>
"""
    return page("Патриотизм және табандылық айы — Жол картасы", css, body)


VARIANTS = {"v2": v2, "v3": v3, "v4": v4, "v5": v5, "v6": v6}

if __name__ == "__main__":
    for key, fn in VARIANTS.items():
        out = HERE / f"patriotizm-tabandylyq-2026-12-{key}.html"
        out.write_text(fn(), encoding="utf-8")
        print(out)
