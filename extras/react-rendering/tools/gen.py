"""Generates every slide of the 번외 deck "React 번외 2: React 렌더링 원리" and slides/deck.json.

Story: the cafe app as 90-93 left it. One press of 담기 prints 16 render lines in the Console, yet the page changes in one
word. The deck builds the picture that explains it and the riddles students met in 86-93: a render is React calling the
component function again (UI = f(state)), state lives with React and a plain let is born again each call, set asks for
the next render instead of changing this one, JSX is a plain object (the "virtual DOM"), React compares the new objects
with the last ones and touches only what changed in the DOM (same place and type: keep; other type: make new; lists:
match by key), a state change renders that component and everything under it, StrictMode renders twice in dev only,
an effect runs after the screen is drawn (cleanup first, with the last values), a fetch comes back as a set that asks
for the next render, and 93's try around the call closes before the error comes. React DevTools shows the same tree.

Every code box is the file after Prettier 3.8.1 (tools/demo.js). Every browser picture is a real Chromium screenshot of
the project served by `npm run dev` (Vite 8.4.2, React 19.3.1, Tailwind 4.3.5, Node 22.23.5 in this container, the
class uses 26) with `python3 -m http.server 8000` behind 92's Vite proxy. Console rows are the messages Chromium sent
(Chrome folds identical consecutive lines into one row with a count, drawn the same way). DOM changes are what a
MutationObserver injected by demo.js recorded; the component tree in the DevTools pictures is what React kept at the
root (read by demo.js), drawn the way the React DevTools extension shows it.

Layout rules (Stageshow, github.com/benjitaylor/skills: SKILL.md and references/craft, motion, framing, teaching,
annotations read for this deck):
1. one focal object per slide (the code, the tree, the time line); the browser and the Console are satellites
2. terms are labelled on the object with leader tags, not in cards
3. say it once: the notes explain, the slide keeps one line
4. one color per role on every slide: render blue, compare orange, DOM commit green, effect teal, state purple, error red
5. a comparison changes one thing (inside vs outside, index vs id, push vs new array, dev vs build)
6. time is drawn on an axis; things that change move or are marked, never swapped silently
Highlights come from tools/HIGHLIGHT.md, many kinds. No typing effect. New syntax or tools get the "왜 이렇게 쓰나요?"
line at the bottom left (CLAUDE.md 2-3).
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
SHST = {shot: k for k, s in ST.items() for shot in s["shots"]}
SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, CARD = "#1D2330", "#4A5262", "#E1DED6", "#FFFFFF"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
MAG, SLATE = "#A23B72", "#3F5873"
RC = "#087EA4"
RND, CMP, DOMC, FX, STC, ERR = BL, OR, GR, TEAL, PUR, RED   # render, compare, commit, effect, state, error
PRET = " 코드는 저장할 때 Prettier가 정리한 모양 그대로예요."
SHOT = " 브라우저 화면은 이 프로젝트를 npm run dev로 띄우고 실제 Chromium에서 누르고 쳐서 찍은 캡처예요(글꼴은 리눅스의 나눔고딕이라 수강생 화면과 조금 달라요)."
CONS = " Console 줄은 그때 Chromium이 보낸 실제 메시지예요. 같은 줄이 이어지면 Chrome처럼 한 줄에 개수를 붙여 그렸어요."
MUTS = " DOM이 바뀐 곳은 페이지에 MutationObserver를 붙여 실제로 기록한 결과예요(값이 그대로인 기록은 뺐어요)."
CLIP = " 긴 className 줄은 끝을 …로 줄여 보여 줘요."

exec(open(os.path.join(HERE, "base.py")).read())


def L(state, f="App.tsx", a=None, b=None):
    return ST[state]["files"][f].rstrip("\n").split("\n")[a:b]


def ed(state, f="App.tsx", left=96, top=196, w=1100, fs=22, a=None, b=None, **kw):
    lines = L(state, f, a, b)
    name = f.split("/")[-1]
    path = "my-cafe › src › " + " › ".join(f.split("/"))
    kw.setdefault("clip", True)
    kw.setdefault("min_fs", 16)
    return Ed(left, top, w, lines, fname=name, fs=fs, start=(a or 0) + 1, path=kw.pop("path", path), **kw)


def dom(shot):
    return SH[shot]["dom"]


def srcline(state, text):
    """file:line of the console.log that printed text (the first word decides)."""
    word = text.split(" ")[0]
    for f, s in ST[state]["files"].items():
        for k, l in enumerate(s.split("\n")):
            if "console." in l and f'"{word}' in l:
                return f"{f.split('/')[-1]}:{k + 1}"
    return ""


def logs(shot, a=None, b=None, fold=True):
    """Console rows of a shot between message index a and b: (kind, text, source, count). Vite's and React's banners
    are left out; identical consecutive lines fold into one row with a count, as Chrome shows them."""
    st = SHST[shot]
    rows = []
    for c in SH[shot]["console"][a:b]:
        t = c["text"]
        if c["type"] in ("debug", "info", "warning") or "DevTools" in t:
            continue
        if c["type"] == "pageerror":
            row = ["error", "Uncaught (in promise) Error: " + t.split("\n")[0], "", 1]
        elif c["type"] == "error":
            row = ["error", t.split("\n")[0], "" if t.startswith("Failed") else srcline(st, t), 1]
        else:
            row = ["info", t.rstrip(), srcline(st, t), 1]
        if fold and rows and rows[-1][:3] == row[:3]:
            rows[-1][3] += 1
        else:
            rows.append(row)
    return rows


def step_rows(shot, k):
    a, b = SH[shot]["steps"][k]["console"]
    return logs(shot, a, b)


def muts(shot, k):
    return [m for m in SH[shot]["steps"][k]["muts"] if not (m.get("type") == "attr" and m.get("name") == "name")]


def console2(x, y, w, rows, fs=21, rowh=None, attrs="", tid=None, title_tabs=True, hl=None, row_attrs=None):
    """Chrome's Console tab, light. rows: (kind, text, source, count). hl: {row index: color} draws a tinted band."""
    rh = rowh or int(fs * 1.45 + 20)
    out = []
    for k, (kind, text, src, n) in enumerate(rows):
        bg, col, bd = ("#FCEBEB", "#C5221F", "#F5C6C6") if kind == "error" else ("#FFFFFF", "#1F1F1F", "#E8EAED")
        if hl and k in hl:
            c_ = hl[k].lstrip("#")
            bg = f"rgba({int(c_[0:2], 16)},{int(c_[2:4], 16)},{int(c_[4:6], 16)},0.14)"
        ic = ('<span style="display:inline-block;width:22px;height:22px;border-radius:50%;background:#D93025;color:#FFFFFF;font-size:16px;font-weight:900;line-height:22px;text-align:center;margin-right:12px;flex:none">✕</span>' if kind == "error" else "")
        badge = (f'<span style="flex:none;min-width:{fs + 6}px;height:{fs + 4}px;box-sizing:border-box;padding:0 8px;margin-right:12px;border-radius:{fs}px;background:#5F6368;color:#FFFFFF;font-family:{SANS};font-size:{fs - 5}px;font-weight:700;line-height:{fs + 4}px;text-align:center">{n}</span>' if n > 1 else "")
        ra = (row_attrs or {}).get(k, "")
        out.append(f'<div{ra} style="height:{rh}px;box-sizing:border-box;display:flex;flex-direction:row;align-items:center;padding:0 18px;background:{bg};border-bottom:1px solid {bd}">{ic}{badge}'
                   + p(f"flex:1;font-family:{MONO};font-size:{fs}px;color:{col};white-space:nowrap;overflow:hidden;text-overflow:ellipsis", e(text))
                   + (p(f"flex:none;margin-left:16px;font-family:{SANS};font-size:{fs - 4}px;color:#5F6368;text-decoration:underline", e(src)) if src else "") + '</div>')
    tabs = "".join(p(f"font-family:{SANS};font-size:18px;line-height:46px;color:{'#1A73E8' if t == 'Console' else '#5F6368'};border-bottom:{'3px solid #1A73E8' if t == 'Console' else '3px solid transparent'}", t) for t in ("Elements", "Console", "Sources"))
    idt = f' id="{tid}"' if tid else ""
    h = 48 + rh * len(rows)
    return h, (f'<div{idt}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#FFFFFF;border-radius:12px;overflow:hidden;box-shadow:0 2px 0 #D9D6CE, 0 18px 40px rgba(29,35,48,0.12)">'
               f'<div style="height:48px;background:#F1F3F4;border-bottom:1px solid #DADCE0;display:flex;flex-direction:row;gap:26px;padding:0 22px">{tabs}</div>' + "".join(out) + '</div>')


def nbox(x, y, w, h, title, color, sub=None, order=None, tid=None, fs=30, attrs="", fill="#FFFFFF", subc=None, mono=True, subfs=22):
    idt = f' id="{tid}"' if tid else ""
    at = (rise(order) if order else "") + attrs
    s = (f'<div{idt}{at} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;box-sizing:border-box;border-radius:16px;background:{fill};border:4px solid {color};display:flex;flex-direction:column;justify-content:center;align-items:center;gap:6px">'
         + p(f"font-family:{MONO if mono else SANS};font-size:{fs}px;font-weight:700;color:{color};white-space:nowrap", title))
    if sub:
        s += p(f"font-family:{SANS};font-size:{subfs}px;color:{subc or SUB};white-space:nowrap;text-align:center;line-height:1.35", sub)
    return s + '</div>'


def label(x, y, text, color, order=None, size=26, mono=True, attrs="", bg="#F6F5F1"):
    at = (fade(order) if order else "") + attrs
    return p(f"position:absolute;left:{x:.0f}px;top:{y:.0f}px;transform:translate(-50%,-50%);padding:4px 14px;border-radius:10px;background:{bg};font-family:{MONO if mono else SANS};font-size:{size}px;font-weight:700;color:{color};white-space:nowrap", text, at)


def card(x, y, w, h, inner, attrs="", border=LINE, bg="#FFFFFF", pad="22px 28px"):
    return (f'<div{attrs} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;box-sizing:border-box;padding:{pad};border-radius:16px;background:{bg};border:2px solid {border}">'
            + inner + '</div>')


def caption(y, text, order=None, color=None, x=96, w=1728, size=30):
    return p(f"position:absolute;left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;font-weight:700;line-height:1.45;color:{color or INK}", text, fade(order) if order else "")


def mono_block(x, y, w, lines, fs=24, attrs="", lh=1.55, bg="#FFFFFF", border=LINE, pad=22, color=None):
    """A light code card (TSX colors)."""
    body = light("\n".join(lines)) if not color else "<br>".join(e(l).replace(" ", "&#160;") for l in lines)
    h = int(2 * pad + len(lines) * fs * lh)
    return h, (f'<div{attrs} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h}px;box-sizing:border-box;padding:{pad}px {pad + 6}px;border-radius:14px;background:{bg};border:2px solid {border}">'
               + p(f"font-family:{MONO};font-size:{fs}px;line-height:{fs * lh:.0f}px;white-space:pre;color:{color or INK}", body) + '</div>')


def dom_list(x, y, w, items, fs=22, attrs="", title="DOM에서 바뀐 곳", color=DOMC):
    """The MutationObserver's records as a short list: (mark, text, color)."""
    rows = "".join(f'<div style="display:flex;flex-direction:row;align-items:center;gap:14px;height:{fs * 1.9:.0f}px">'
                   + p(f"width:{fs * 1.6:.0f}px;flex:none;font-family:{MONO};font-size:{fs}px;font-weight:900;color:{c};text-align:center", e(mk))
                   + p(f"font-family:{MONO};font-size:{fs}px;color:{INK};white-space:nowrap", t) + '</div>' for mk, t, c in items)
    h = int(64 + len(items) * fs * 1.9 + 16)
    return h, (f'<div{attrs} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h}px;box-sizing:border-box;padding:14px 22px;border-radius:14px;background:#FFFFFF;border:2px solid {LINE};border-top:6px solid {color}">'
               + p(f"font-size:22px;font-weight:700;color:{color};height:40px;line-height:40px", e(title)) + rows + '</div>')


def card_txt(nm, t):
    """A removed or added card's textContent runs together (아메리카노4500원담기): keep the menu name only."""
    if nm == "div":
        import re as _re
        t = _re.split(r"(품절|\d)", t)[0]
        return t + " 카드" if t else t
    return t


def mut_items(shot, k):
    out = []
    for m in muts(shot, k):
        if m["type"] == "text":
            out.append(("~", f'&lt;{m["parent"]}&gt; 글자 <b style="color:{OR}">"{e(m["old"])}"</b> → <b style="color:{DOMC}">"{e(m["now"])}"</b>', DOMC))
        elif m["type"] == "attr":
            nm = m["node"].split("[")[0]
            out.append(("~", f'&lt;{nm}&gt; {m["name"]} <b style="color:{OR}">"{e(m["old"] or "")}"</b> → <b style="color:{DOMC}">"{e(m["now"] or "")}"</b>', DOMC))
        elif m["type"] == "add":
            nm = m["node"].split("[")[0]
            out.append(("+", f'&lt;{nm}&gt; 새로 붙임 <span style="color:{GRAY}">{e(card_txt(nm, m["text"]))}</span>', DOMC))
        else:
            nm = m["node"].split("[")[0]
            out.append(("−", f'&lt;{nm}&gt; 떼어 냄 <span style="color:{GRAY}">{e(card_txt(nm, m["text"]))}</span>', RED))
    return out


exec(open(os.path.join(HERE, "slides.py")).read())
exec(open(os.path.join(HERE, "slides2.py")).read())
