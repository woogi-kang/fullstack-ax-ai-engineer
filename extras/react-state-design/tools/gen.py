"""Generates every slide of the deck "React 번외 3: 상태 관리 설계 (데이터는 어디에 두는가)" and slides/deck.json.

Story: chapters 88 to 93 each put one more value into the cafe app (a card's cups, the cart, the menus from the server,
loading and error, keyword and category, the cart in localStorage). Every value had a home picked for it in class, but
the reason was never put side by side. Part 1 opens on what happens without a rule: a total kept as one more state goes
wrong when a remove forgets it, a category picked on screen is gone after F5 and cannot be sent as a link, and ten
values sit in the app with no way to say where each belongs. Part 2 draws the five homes inside and outside the browser
(a component, its parent, the address, the browser's drawer, the server) plus the values that need no home because they
are computed, and turns them into five questions; the total answers the first one and its bug disappears. Part 3 takes
the homes one by one with the cafe app: a card's cups (local), the cart (lifted to App), keyword not lifted too high,
count, total and shown computed, the menus as a copy of the server's data that goes stale, keyword and category in the
address with URLSearchParams and history.replaceState, the cart in localStorage only in this browser. Part 4 compares
them in one map and one table, and shows the same keyword living in three homes for three needs. Part 5: a prop copied
into a state, server data kept in localStorage, a state put in a sibling. Part 6 names the tools teams reach for when the
app grows (React Router, TanStack Query, Context and Zustand), read-only. Part 7: favorites decided with the five
questions, and a quiz of six new values.

Every code box is the file after Prettier 3.8.1 (tools/demo.js saves each one with prettier --write). Every browser
picture is a real Chromium screenshot of that project served by `npm run dev` (Node 22.23.5, Vite 8.4.2, React 19.3.1,
Tailwind 4.3.5) at localhost:5173 with `python3 -m http.server 8000` serving api/menus.json behind the Vite proxy (92);
demo.js clicks, reloads and changes the price in menus.json while the page is open. The address bar shows page.url()
decoded the way Chrome shows it. The red-underline message is what TypeScript 7.0.2 (tsc) reported (tools/out/res.json).

Layout rules (Stageshow skill, github.com/benjitaylor/skills: SKILL.md and references/craft, framing, annotations,
motion, teaching, verify, review read for this deck):
1. one focal object per slide: the code, the browser map or the tree; a real browser picture is a satellite at an edge
2. one color per home on every slide: local green, lifted blue, computed slate (dashed, no box of its own), address teal,
   localStorage orange, server purple, wrong red
3. terms are labelled on the picture with leader tags, not in cards; say it once, the notes carry the explanation
4. a value that moves to its home travels (magic move and fly), it is not swapped
5. a comparison changes one thing (a prop copied into a state or not; the same keyword in three homes)
6. the payoff (the full map of the app) gets the room
Highlights come from tools/HIGHLIGHT.md, as many kinds as fit. No typing effect.
New syntax gets the "왜 이렇게 쓰나요?" line at the bottom left (CLAUDE.md 2-3).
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
SH = {shot: v for s in ST.values() for shot, v in s.get("shots", {}).items()}
SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, CARD = "#1D2330", "#4A5262", "#E1DED6", "#FFFFFF"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
MAG, SLATE = "#A23B72", "#3F5873"
RC = "#087EA4"     # React chapters' eyebrow color
# one color per home on every slide
LOC, LIFT, CALC, URLC, LSC, SRV, BAD = GR, BL, SLATE, TEAL, OR, PUR, RED
PRET = " 코드는 저장할 때 Prettier가 정리한 모양 그대로예요."
SHOT = " 브라우저 화면은 이 프로젝트를 npm run dev로 띄우고 실제 Chromium에서 누르고 새로고침해서 찍은 캡처예요(글꼴은 리눅스의 나눔고딕이라 수강생 화면과 조금 달라요)."
SRVN = " 가격은 페이지를 연 채로 서버 폴더의 menus.json을 고쳐서 바꿨어요."
TSC = " 빨간 밑줄 메시지는 같은 파일을 TypeScript(tsc)로 검사한 실제 메시지이고, 말풍선 모양은 VS Code를 따라 그린 그림이에요."
CLIP = " 긴 className 줄은 끝을 …로 줄여 보여 줘요."

exec(open(os.path.join(HERE, "base.py")).read())


def L(state, f="App.tsx"):
    return ST[state]["files"][f].rstrip("\n").split("\n")


def rng(state, f, start, end=None, nth=0):
    """(a, b) line range from the first line holding start to the first line after it holding end (inclusive)."""
    lines = L(state, f)
    a = [k for k, l in enumerate(lines) if start in l][nth]
    if end is None:
        return a, a + 1
    b = next(k for k in range(a, len(lines)) if end in lines[k])
    return a, b + 1


def ed(state, f="App.tsx", left=96, top=196, w=1100, fs=22, a=None, b=None, ab=None, **kw):
    if ab:
        a, b = ab
    lines = L(state, f)[a:b]
    name = f.split("/")[-1]
    path = "my-cafe › src › " + " › ".join(f.split("/"))
    kw.setdefault("clip", True)
    kw.setdefault("min_fs", 17)
    return Ed(left, top, w, lines, fname=name, fs=fs, start=(a or 0) + 1, path=kw.pop("path", path), **kw)


def dom(shot):
    return SH[shot]["dom"]


def pr(shot, word, kind="p", nth=0):
    """The rect of the nth element of kind whose text starts with word, in css px of that screenshot."""
    return [x["rect"] for x in dom(shot)[kind] if x["text"].startswith(word)][nth]


def url(shot):
    return SH[shot]["url"].replace("http://", "")


def nbox(x, y, w, h, title, color, sub=None, order=None, tid=None, fs=30, attrs="", fill="#FFFFFF", subc=None, dash=False, mono=True):
    idt = f' id="{tid}"' if tid else ""
    at = (rise(order) if order else "") + attrs
    st = "dashed" if dash else "solid"
    s = (f'<div{idt}{at} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;border-radius:16px;background:{fill};border:4px {st} {color};display:flex;flex-direction:column;justify-content:center;align-items:center;gap:6px">'
         + p(f"font-family:{MONO if mono else SANS};font-size:{fs}px;font-weight:700;color:{color};white-space:nowrap", title))
    if sub:
        s += p(f"font-family:{SANS};font-size:22px;color:{subc or SUB};white-space:nowrap", sub)
    return s + '</div>'


def label(x, y, text, color, order=None, size=26, mono=True, attrs="", bg="#F6F5F1"):
    """A short label sitting on a line (a badge on the stroke, annotations.md)."""
    at = (fade(order) if order else "") + attrs
    return p(f"position:absolute;left:{x:.0f}px;top:{y:.0f}px;transform:translate(-50%,-50%);padding:4px 14px;border-radius:10px;background:{bg};font-family:{MONO if mono else SANS};font-size:{size}px;font-weight:700;color:{color};white-space:nowrap", text, at)


def vchip(x, y, text, color, tid=None, attrs="", fs=26, dash=False, bg="#FFFFFF"):
    """A value chip: a state's name in its home's color. Computed values get a dashed edge (they have no home)."""
    idt = f' id="{tid}"' if tid else ""
    st = "dashed" if dash else "solid"
    return p(f"position:absolute;left:{x:.0f}px;top:{y:.0f}px;padding:6px 16px;border-radius:10px;background:{bg};border:3px {st} {color};font-family:{MONO};font-size:{fs}px;font-weight:700;color:{color};white-space:nowrap", text, idt + attrs)


exec(open(os.path.join(HERE, "slides.py")).read())
exec(open(os.path.join(HERE, "slides2.py")).read())
