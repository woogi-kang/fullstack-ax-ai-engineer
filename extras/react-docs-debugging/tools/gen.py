"""Generates every slide of the extra deck "React 번외 4: 공식 문서와 디버깅으로 문제 해결하기" and slides/deck.json.

Story: the cafe app of 93 (MenuList fetches /api/menus.json through the Vite proxy, with loading, error and retry) goes
blank one morning. Guessing (undo App.tsx, npm install, restart the server) changes nothing; the browser already holds
the clues. Part 1 names the loop (symptom, clues, understand, fix and look again) and the tools on each step. Part 2
reads error messages: the order in a Console error (kind, message, my file:line, library lines to skip), what common
sentences mean, the three places errors appear (VS Code before saving, Vite's red screen on save, Console while running)
and a red line that does not stop the page. Part 3 collects clues with the browser: the Network tab (rows, one request's
Headers and Response, status codes 200 / 404 / 502, a slow answer), React Developer Tools (props and state of each
component) and a breakpoint (debugger; and the Scope pane). Part 4 reads official docs: which site for which question,
react.dev's Learn and Reference, the order of a Reference page, Pitfall / Deep Dive / Note boxes, Troubleshooting, and
versions. Part 5 searches and asks AI (and the tutor kit) with expected / actual / tried, then checks the answer in the
docs. Part 6 puts it together: a 404, prices that show only "원", and a sort button that does nothing.

Every app picture is a real Chromium screenshot of the project served by `npm run dev` (Vite 8.4.2, React 19.3.1,
Tailwind 4.3.5, Node v22.23.5 here; the class uses Node 26) with `python3 -m http.server 8000` behind the proxy.
Console lines, stack frames mapped through Vite's source maps, Network rows, response bodies, the paused scope and the
component tree are what Chromium reported through the DevTools protocol (tools/demo.js, tools/out/res.json). The F12
panels themselves are drawn: the values in them are real. react.dev pages are drawn from the page sources in
github.com/reactjs/react.dev (CC BY 4.0); the English sentences are quoted as written there.

Layout rules (Stageshow skill, github.com/benjitaylor/skills: SKILL.md and references/craft, framing, motion,
annotations, teaching, verify, review read for this deck):
1. one hero per slide (the panel or page the story happens in); the app screenshot is a satellite at an edge
2. terms are labelled on the panel with leader tags and pen marks, not in cards
3. say it once: notes carry the explanation, the slide keeps one line
4. one color per tool on every slide: Console red, Network teal, React DevTools blue, Sources purple, docs green, AI orange
5. crop to the part of the panel the story is about; real words only on what the story touches
6. a comparison changes one thing (bad question vs good question, sort in place vs copy first)
Highlights come from tools/HIGHLIGHT.md, as many kinds as fit. No typing effect.
New tools get the "왜 이렇게 쓰나요?" line at the bottom left (CLAUDE.md 2-3).
Usage: python3 tools/gen.py slides
"""

import base64, io, json, os, re, sys, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "tools"))
from highlight import *
from PIL import Image

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
RES = json.load(open(os.path.join(HERE, "out", "res.json")))
SHOTS = os.path.join(HERE, "out", "shots")
ST = RES["states"]
SH = {shot: v for s in ST.values() for shot, v in s["shots"].items()}
SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, CARD = "#1D2330", "#4A5262", "#E1DED6", "#FFFFFF"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
MAG, SLATE = "#A23B72", "#3F5873"
RC = "#087EA4"     # React chapters' eyebrow color
# one color per tool on every slide
CON, NET, RDT, SRC, DOC, AIC = RED, TEAL, BL, PUR, GR, OR
SHOT = " 앱 화면은 이 프로젝트를 npm run dev로 띄우고 실제 Chromium에서 찍은 캡처예요(글꼴은 리눅스의 나눔고딕이라 수강생 화면과 조금 달라요)."
PANEL = " F12 칸은 그림이고, 안의 값은 Chromium이 개발자 도구 프로토콜로 알려 준 실제 값이에요."
DOCS = " react.dev 화면은 react.dev 원본 소스(GitHub reactjs/react.dev)의 제목과 문장을 그대로 옮겨 그린 그림이에요."
PRET = " 코드는 저장할 때 Prettier가 정리한 모양 그대로예요."

exec(open(os.path.join(HERE, "base.py")).read())


def L(state, f="components/MenuList.tsx", a=None, b=None):
    return ST[state]["files"][f].rstrip("\n").split("\n")[a:b]


def ed(state, f="components/MenuList.tsx", left=96, top=196, w=1100, fs=22, a=None, b=None, **kw):
    lines = L(state, f, a, b)
    name = f.split("/")[-1]
    path = "my-cafe › src › " + " › ".join(f.split("/"))
    kw.setdefault("clip", True)
    kw.setdefault("min_fs", 17)
    return Ed(left, top, w, lines, fname=name, fs=fs, start=(a or 0) + 1, path=kw.pop("path", path), **kw)


def dom(shot):
    return SH[shot]["dom"]


def short(fr):
    """A stack frame the way the Console prints it: file name only, line and column."""
    f = fr["file"].split("/")[-1]
    return f"{f}:{fr['line']}:{fr['col']}"


def stack_lines(shot, kind="uncaught", n=4):
    c = next(x for x in SH[shot]["console"] if x["type"] == kind)
    first = c["args"][0].split("\n")[0]
    fr = []
    for f in c["textFrames"][:n]:
        loc = short(f) if f["mine"] else f["file"].split("/")[-1] + "?v=d110d8a4:" + f"{f['line']}:{f['col']}"
        fr.append((f["fn"], loc, f["mine"]))
    return first, fr


def net_rows(shot, api_only=True):
    rows = []
    for r in SH[shot]["net"]:
        if api_only and "/api/" not in r["url"]:
            continue
        rows.append(r)
    return rows


def nbox(x, y, w, h, title, color, sub=None, order=None, tid=None, fs=30, attrs="", fill="#FFFFFF", subc=None, mono=False):
    idt = f' id="{tid}"' if tid else ""
    at = (rise(order) if order else "") + attrs
    s = (f'<div{idt}{at} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;border-radius:16px;background:{fill};border:4px solid {color};display:flex;flex-direction:column;justify-content:center;align-items:center;gap:6px">'
         + p(f"font-family:{MONO if mono else SANS};font-size:{fs}px;font-weight:700;color:{color};white-space:nowrap", title))
    if sub:
        s += p(f"font-family:{SANS};font-size:22px;color:{subc or SUB};white-space:nowrap", sub)
    return s + '</div>'


# ---------- F12 window (light) ----------
TABS = ("Elements", "Console", "Sources", "Network", "⚛ Components")


def devtools(x, y, w, h, active, inner, attrs="", tid=None, tabs=TABS):
    """Chrome DevTools frame with its tab bar; inner is drawn inside a relative box below the tabs."""
    idt = f' id="{tid}"' if tid else ""
    tb = "".join(p(f"font-family:{SANS};font-size:19px;line-height:46px;white-space:nowrap;color:{'#1A73E8' if t == active else '#5F6368'};border-bottom:3px solid {'#1A73E8' if t == active else 'transparent'}", e(t)) for t in tabs)
    return (f'<div{idt}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#FFFFFF;border-radius:12px;overflow:hidden;box-shadow:0 2px 0 #D9D6CE, 0 18px 40px rgba(29,35,48,0.12)">'
            f'<div style="height:48px;background:#F1F3F4;border-bottom:1px solid #DADCE0;display:flex;flex-direction:row;gap:24px;padding:0 22px">{tb}</div>'
            f'<div style="position:relative;width:{w}px;height:{h - 49}px">{inner}</div></div>')


def con_rows_html(rows, fs=21):
    """rows: (kind 'error'|'warn'|'info', [lines], source). Lines after the first are indented stack lines; a line
    given as (text, faint) is drawn gray (library frames)."""
    out = []
    for kind, lines, src in rows:
        bg, col, bd = {"error": ("#FCEBEB", "#C5221F", "#F5C6C6"), "warn": ("#FEF7E0", "#5C3C00", "#F5E3A3"), "info": ("#FFFFFF", "#1F1F1F", "#E8EAED")}[kind]
        ic = {"error": ("#D93025", "✕"), "warn": ("#E8A600", "!"), "info": (None, "")}[kind]
        icon = (f'<span style="display:inline-block;width:22px;height:22px;border-radius:50%;background:{ic[0]};color:#FFFFFF;font-size:15px;font-weight:900;line-height:22px;text-align:center;margin-right:12px;flex:none;margin-top:3px">{ic[1]}</span>'
                if ic[0] else '<span style="display:inline-block;width:34px;flex:none"></span>')
        body = ""
        for k, ln in enumerate(lines):
            t, faint = (ln, False) if isinstance(ln, str) else ln
            pad = "padding-left:32px;" if k and t.startswith("at ") else ""
            body += p(f"{pad}font-family:{MONO};font-size:{fs}px;line-height:1.45;color:{'#9AA0A6' if faint else col};white-space:pre-wrap;word-break:break-word", e(t))
        out.append(f'<div style="display:flex;flex-direction:row;align-items:flex-start;padding:10px 18px;background:{bg};border-bottom:1px solid {bd}">{icon}'
                   f'<div style="flex:1;min-width:0">{body}</div>'
                   + (p(f"flex:none;margin-left:16px;font-family:{SANS};font-size:{fs - 3}px;color:#5F6368;text-decoration:underline", e(src)) if src else "") + '</div>')
    return "".join(out)


def netpanel(rows, w, sel=None, filt="Fetch/XHR", throttle="No throttling", fs=20, mark=None):
    """The Network tab: tool bar, filter chips, table. rows: dicts with url, status, statusText, type, ms."""
    chk = lambda on, t: (f'<span style="display:inline-flex;align-items:center;gap:8px;white-space:nowrap"><span style="width:16px;height:16px;border:2px solid {"#1A73E8" if on else "#80868B"};border-radius:3px;background:{"#1A73E8" if on else "#FFFFFF"}"></span>{t}</span>')
    bar = (f'<div style="height:46px;display:flex;flex-direction:row;align-items:center;gap:22px;padding:0 18px;border-bottom:1px solid #DADCE0;font-family:{SANS};font-size:18px;color:#3C4043">'
           + chk(False, "Preserve log") + chk(False, "Disable cache")
           + f'<span id="thr" style="white-space:nowrap;padding:2px 10px;border-radius:6px;background:#F1F3F4">{e(throttle)} ▾</span></div>')
    chips = "".join(f'<span style="padding:3px 12px;border-radius:12px;white-space:nowrap;{"background:#D2E3FC;color:#174EA6;font-weight:700" if c == filt else "color:#3C4043"}">{c}</span>'
                    for c in ("All", "Fetch/XHR", "Doc", "CSS", "JS", "Img"))
    chips = f'<div style="height:42px;display:flex;flex-direction:row;align-items:center;gap:6px;padding:0 14px;border-bottom:1px solid #DADCE0;font-family:{SANS};font-size:17px">{chips}</div>'
    cols = [("Name", 0.40), ("Status", 0.17), ("Type", 0.16), ("Time", 0.13)]
    rest = 1 - sum(c[1] for c in cols)
    hd = "".join(p(f"width:{w * c[1]:.0f}px;flex:none;font-family:{SANS};font-size:{fs - 2}px;color:#5F6368;padding-left:14px;box-sizing:border-box;white-space:nowrap", c[0]) for c in cols)
    hd = f'<div style="height:36px;display:flex;flex-direction:row;align-items:center;background:#F8F9FA;border-bottom:1px solid #DADCE0">{hd}</div>'
    body = ""
    for k, r in enumerate(rows):
        bad = (r.get("status") or 0) >= 400 or r.get("failed")
        bg = "#D2E3FC" if k == sel else ("#FFFFFF" if k % 2 == 0 else "#F8F9FA")
        col = "#C5221F" if bad else "#1F1F1F"
        st = f'{r["status"]}' if r.get("status") else "(failed)"
        cells = [r["url"].split("/")[-1] or r["url"].split("//")[1], st, r["type"].lower().replace("fetch", "fetch"), f'{r.get("ms", "")} ms']
        body += (f'<div style="height:{fs * 2:.0f}px;display:flex;flex-direction:row;align-items:center;background:{bg};border-bottom:1px solid #F1F3F4">'
                 + "".join(p(f"width:{w * c[1]:.0f}px;flex:none;font-family:{MONO};font-size:{fs}px;color:{col};padding-left:14px;box-sizing:border-box;white-space:nowrap;overflow:hidden", e(v)) for c, v in zip(cols, cells)) + '</div>')
    return bar + chips + hd + body


def reqpanel(w, tab, content, fs=20):
    """One request opened: tabs Headers / Preview / Response / Timing, then content html."""
    tb = "".join(p(f"font-family:{SANS};font-size:18px;line-height:40px;white-space:nowrap;color:{'#1A73E8' if t == tab else '#5F6368'};border-bottom:3px solid {'#1A73E8' if t == tab else 'transparent'}", t) for t in ("Headers", "Preview", "Response", "Timing"))
    return (f'<div style="height:42px;display:flex;flex-direction:row;gap:22px;padding:0 18px;border-bottom:1px solid #DADCE0">{tb}</div>'
            f'<div style="padding:16px 22px">{content}</div>')


def kv(rows, fs=20, kw=240):
    return "".join(f'<div style="display:flex;flex-direction:row;padding:5px 0">'
                   + p(f"width:{kw}px;flex:none;font-family:{SANS};font-size:{fs}px;font-weight:700;color:#5F6368;white-space:nowrap", e(a))
                   + p(f"font-family:{MONO};font-size:{fs}px;color:{c or '#1F1F1F'};white-space:nowrap", e(b)) + '</div>' for a, b, c in rows)


def app_img(x, y, w, shot, h_css=None, y0=0, attrs="", url="localhost:5173", tid=None):
    """A real screenshot in a browser window."""
    b = Browser(x, y, w, shot.replace(".png", ""), url=url, h_css=h_css, y0=y0, attrs=attrs, tid=tid)
    return b


# ---------- React Developer Tools (its own dark theme, after react.dev's picture of the extension) ----------
RD_BG, RD_LINE = "#282C34", "#3E4451"


def rdt(x, y, w, h, tree, sel, props, hooks=None, rendered=None, attrs="", fs=22, hooks_title="hooks", tid=None):
    """tree: (depth, name, key). props / hooks: (name, value, color). Drawn like the Components panel."""
    idt = f' id="{tid}"' if tid else ""
    lw = int(w * 0.46)
    tb = "".join(p(f"font-family:{SANS};font-size:19px;line-height:46px;white-space:nowrap;color:{'#FFFFFF' if t == '⚛ Components' else '#9AA0A6'};{'background:#000000;padding:0 14px' if t == '⚛ Components' else ''}", e(t))
                 for t in ("Elements", "Console", "Network", "⚛ Components", "⚛ Profiler"))
    rows = ""
    for k, (d, name, key) in enumerate(tree):
        on = k == sel
        rows += (f'<div style="height:{fs * 1.75:.0f}px;display:flex;flex-direction:row;align-items:center;padding-left:{20 + d * 28}px;background:{"#1A88B4" if on else "transparent"}">'
                 + p(f"font-family:{MONO};font-size:{fs}px;color:{'#FFFFFF' if on else '#61DAFB'};white-space:nowrap", e(name))
                 + (p(f"margin-left:10px;font-family:{MONO};font-size:{fs}px;color:{'#FFFFFF' if on else '#C3A6FF'};white-space:nowrap", f'key="{e(key)}"') if key else "") + '</div>')
    def sect(title, items):
        s = p(f"font-family:{SANS};font-size:{fs - 1}px;font-weight:700;color:#E6E6E6;margin:14px 0 6px 0", title)
        for a, b, c in items:
            s += (f'<div style="display:flex;flex-direction:row;padding:3px 0 3px 16px">'
                  + p(f"font-family:{MONO};font-size:{fs}px;color:#E6E6E6;white-space:nowrap", e(a) + ":&#160;")
                  + p(f"font-family:{MONO};font-size:{fs}px;color:{c or '#E5C07B'};white-space:pre-wrap;word-break:break-all", e(b)) + '</div>')
        return s
    right = (p(f"font-family:{MONO};font-size:{fs + 1}px;color:#61DAFB;margin-bottom:6px", e(tree[sel][1])) + f'<div style="height:1px;background:{RD_LINE}"></div>'
             + sect("props", props) + (sect(hooks_title, hooks) if hooks else "")
             + (sect("rendered by", [(r_, "", "#61DAFB") for r_ in []]) if False else "")
             + (p(f"font-family:{SANS};font-size:{fs - 1}px;font-weight:700;color:#E6E6E6;margin:14px 0 6px 0", "rendered by") + "".join(p(f"padding-left:16px;font-family:{MONO};font-size:{fs}px;color:#61DAFB", e(r_)) for r_ in rendered) if rendered else ""))
    return (f'<div{idt}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{RD_BG};border-radius:12px;overflow:hidden;box-shadow:0 18px 40px rgba(29,35,48,0.18)">'
            f'<div style="height:48px;background:#21252B;border-bottom:1px solid {RD_LINE};display:flex;flex-direction:row;gap:20px;padding:0 22px">{tb}</div>'
            f'<div style="display:flex;flex-direction:row;height:{h - 49}px">'
            f'<div style="width:{lw}px;flex:none;border-right:1px solid {RD_LINE};padding-top:14px;box-sizing:border-box">{rows}</div>'
            f'<div style="flex:1;padding:18px 22px;box-sizing:border-box;overflow:hidden">{right}</div></div></div>')


def rd_rowy(y, k, fs=22):
    return y + 49 + 14 + k * fs * 1.75 + fs * 1.75 / 2


# ---------- react.dev page (drawn) ----------
DOC_INK, DOC_LINK = "#23272F", "#087EA4"


def docpage(x, y, w, h, url, side, body, attrs="", tid=None, sw=330):
    """A browser window showing a react.dev-like page: top bar, left sidebar (side: list of (text, kind)), article."""
    idt = f' id="{tid}"' if tid else ""
    sb = ""
    for it in side:
        t, kind = it[0], it[1]
        st = {"head": f"font-size:16px;font-weight:700;letter-spacing:1px;color:#6B7280;margin:16px 0 6px 0",
              "sec": f"font-size:20px;font-weight:700;color:{DOC_INK};margin:6px 0",
              "item": f"font-size:19px;color:#404756;margin:4px 0 4px 14px",
              "on": f"font-size:19px;font-weight:700;color:{DOC_LINK};background:#E6F7FF;border-radius:8px;padding:4px 10px;margin:4px 0 4px 4px"}[kind]
        chip_ = (f'<span style="margin-left:10px;padding:1px 9px;border-radius:8px;border:2px solid {RC};font-size:16px;font-weight:700;color:{RC}">{it[2]}</span>' if len(it) > 2 else "")
        sb += p(f"font-family:{SANS};{st};white-space:nowrap", e(t) + chip_)
    return (f'<div{idt}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:14px;overflow:hidden;background:#FFFFFF;box-shadow:0 2px 0 #D9D6CE, 0 18px 40px rgba(29,35,48,0.10)">'
            f'<div style="height:{BAR}px;background:#DEE1E6;display:flex;flex-direction:row;align-items:center;gap:10px;padding:0 20px">'
            + "".join(f'<div style="width:16px;height:16px;flex:none;border-radius:50%;background:{c}"></div>' for c in ("#FF5F57", "#FEBC2E", "#28C840"))
            + p(f"margin-left:14px;flex:1;height:36px;border-radius:18px;background:#FFFFFF;font-family:{SANS};font-size:20px;line-height:36px;padding-left:20px;color:#3C4043;white-space:nowrap;overflow:hidden", e(url))
            + '</div>'
            f'<div style="display:flex;flex-direction:row;height:{h - BAR}px">'
            f'<div style="width:{sw}px;flex:none;padding:14px 18px;box-sizing:border-box;border-right:1px solid #E5E7EB;overflow:hidden">{sb}</div>'
            f'<div style="flex:1;position:relative;padding:26px 40px;box-sizing:border-box;overflow:hidden">{body}</div></div></div>')


def dh(t, lvl=1, attrs=""):
    sz = {1: 44, 2: 32, 3: 25, 4: 22}[lvl]
    return p(f"font-family:{SANS};font-size:{sz}px;font-weight:{900 if lvl == 1 else 700};color:{DOC_INK};margin:{6 if lvl == 1 else 14}px 0 8px 0;white-space:nowrap", t, attrs)


def dp(t, fs=20, attrs="", color=None):
    return p(f"font-family:{SANS};font-size:{fs}px;line-height:1.55;color:{color or '#404756'};margin:4px 0", t, attrs)


def dcode(t, fs=19, attrs=""):
    return p(f"font-family:{MONO};font-size:{fs}px;line-height:1.5;color:{DOC_INK};background:#F6F7F9;border-radius:10px;padding:10px 16px;margin:8px 0;white-space:pre", light(t), attrs)


CALLOUT = {"Pitfall": ("#C1554D", "#FDF1F0"), "Deep Dive": ("#6B4FBB", "#F3F0FC"), "Note": ("#2E8B57", "#EEF8F2")}


def callout(kind, title, text, fs=20, attrs="", tid=None, w=None):
    c, bg = CALLOUT[kind]
    idt = f' id="{tid}"' if tid else ""
    ws = f"width:{w}px;" if w else ""
    return (f'<div{idt}{attrs} style="{ws}box-sizing:border-box;border-radius:14px;background:{bg};padding:16px 22px;margin:10px 0">'
            + p(f"font-family:{SANS};font-size:{fs}px;font-weight:900;color:{c};margin-bottom:6px", e(kind))
            + (p(f"font-family:{SANS};font-size:{fs + 1}px;font-weight:700;color:{DOC_INK};margin-bottom:4px", title) if title else "")
            + f'<div style="font-family:{SANS};font-size:{fs}px;line-height:1.5;color:#404756">{text}</div>' + '</div>')


def rlabel(x, y, text, color, order=None, size=26, attrs=""):
    """A numbered reading-order disc with a word next to it."""
    at = (fade(order) if order else "") + attrs
    return p(f"position:absolute;left:{x:.0f}px;top:{y - size * 0.8:.0f}px;font-size:{size}px;font-weight:700;color:{color};white-space:nowrap", text, at)


exec(open(os.path.join(HERE, "slides.py")).read())
exec(open(os.path.join(HERE, "slides2.py")).read())
