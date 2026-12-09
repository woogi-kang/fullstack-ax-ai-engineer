# Slides of the rendering deck, part 5 to the end, the toc and deck.json. Run through gen.py.


def station(x, y, w, h, title, color, lines, order=None, fs=22, tid=None):
    """One step of the cycle filled with what really happened."""
    at = rise(order) if order else ""
    idt = f' id="{tid}"' if tid else ""
    body = "".join(p(f"font-family:{MONO};font-size:{fs}px;line-height:1.5;color:{INK};white-space:nowrap", l) for l in lines)
    return (f'<div{idt}{at} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;box-sizing:border-box;padding:18px 20px;border-radius:16px;background:#FFFFFF;border:3px solid {color};border-top:12px solid {color};display:flex;flex-direction:column;gap:8px">'
            + p(f"font-size:28px;font-weight:900;color:{color};margin-bottom:6px", title) + body + '</div>')


def stations(x, y, w, h, gap, items, order0=1, fs=22):
    out = []
    for k, (t, c, lines) in enumerate(items):
        bx = x + k * (w + gap)
        out.append(station(bx, y, w, h, t, c, lines, order0 + k, fs))
        if k:
            out.append(arrow(bx - gap + 6, y + 60, bx - 8, y + 60, GRAY, order0 + k, 4, 14))
    return out


# =====================================================================================================================
# Part 5: the effect time line
# =====================================================================================================================
o = [sec("e1")] + head(P5, "effect는 화면을 그린 다음에 돌고, 정리가 지난 값으로 먼저 돌아요")
SW, SG = 316, 37
o += stations(96, 210, SW, 200, SG, [
    ("② 렌더", RND, ["MenuList 렌더 모", "MenuCard 렌더 모카"]),
    ("③④ 비교, 반영", DOMC, ["input value \"모\"", "카드 3장 떼어 냄"]),
    ("화면 그리기", GRAY, ["브라우저가", "새 화면을 칠해요"]),
    ("effect 정리", FX, ["지난 effect의", f'keyword <b style="color:{OR}">""</b>']),
    ("⑤ effect 실행", FX, [f'keyword <b style="color:{DOMC}">"모"</b>', "document.title"])], 1, 22)
rows = step_rows("fx_type", 0)
h_, c_ = console2(96, 480, 980, rows, 22, 60, rise(6))
o.append(c_)
o.append(p(f"position:absolute;left:1160px;top:480px;font-size:26px;font-weight:700;color:{FX}", "그 뒤 브라우저 탭 제목", rise(6)))
o.append(f'<div{rise(6)} style="position:absolute;left:1160px;top:530px;width:560px;height:66px;box-sizing:border-box;padding:0 26px;border-radius:14px 14px 0 0;background:#DEE1E6;display:flex;align-items:center">'
         + p(f"font-size:26px;color:#3C4043;white-space:nowrap", e(SH["fx_type"]["title"])) + '</div>')
hh, mb = mono_block(1160, 640, 664, ["useEffect(() => {", '  console.log("effect 실행", keyword);', "  document.title = …;", "  return () => {", '    console.log("effect 정리", keyword);', "  };", "}, [keyword]);"], 20, rise(7), lh=1.45)
o.append(mb)
W("e1", o, "88에서 useEffect는 화면을 그린 다음에 할 일이라고 배웠어요. 시간 순서로 확인해요. MenuList의 effect에 실행과 정리 log를 붙이고 검색칸에 모를 쳤어요. 먼저 렌더가 돌아서 MenuList와 모카 카드가 찍혀요. React는 비교해서 입력칸 값을 고치고 카드 세 장을 떼어 내요. 브라우저가 새 화면을 칠해요. 그다음에 effect 차례인데, 새 effect를 실행하기 전에 지난 effect의 정리 함수를 먼저 불러요. 정리에 찍힌 keyword가 빈 글자인 게 보여요. 정리 함수는 지난 렌더의 사진을 들고 있어요. 그다음 새 effect가 모를 들고 실행돼서 탭 제목을 바꿔요. 화면 그리기 칸은 Console에 찍히지 않아서 순서만 그렸어요." + CONS + PRET)

o = [sec("e2")] + head(P5, "대괄호는 '어느 렌더 뒤에 effect를 돌릴까'를 정해요")
COLS = [("렌더 1", "처음 열 때"), ("렌더 2", "count가 바뀜"), ("렌더 3", "keyword가 바뀜"), ("렌더 4", "count가 또 바뀜")]
ROWS_ = [("useEffect(fn)", "대괄호 없음", [1, 1, 1, 1]), ("useEffect(fn, [])", "빈 대괄호", [1, 0, 0, 0]), ("useEffect(fn, [keyword])", "keyword만", [1, 0, 1, 0])]
GX, GY, CWD, RHT = 620, 250, 300, 170
for j, (a_, b_) in enumerate(COLS):
    o.append(p(f"position:absolute;left:{GX + j * CWD}px;top:{GY}px;width:{CWD}px;text-align:center;font-size:30px;font-weight:700;color:{RND}", a_))
    o.append(p(f"position:absolute;left:{GX + j * CWD}px;top:{GY + 44}px;width:{CWD}px;text-align:center;font-size:24px;color:{SUB}", b_))
for i, (code, nm, marks) in enumerate(ROWS_):
    y = GY + 120 + i * RHT
    o.append(f'<div{rise(1 + i)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:{RHT - 20}px;border-top:2px solid {LINE}"></div>')
    o.append(p(f"position:absolute;left:96px;top:{y + 30}px;font-family:{MONO};font-size:26px;font-weight:700;color:{FX}", e(code), rise(1 + i)))
    o.append(p(f"position:absolute;left:96px;top:{y + 80}px;font-size:24px;color:{SUB}", e(nm), rise(1 + i)))
    for j, m in enumerate(marks):
        cx = GX + j * CWD + CWD / 2
        if m:
            o.append(f'<div{rise(1 + i)}{DELAY(j * 80)} style="position:absolute;left:{cx - 36:.0f}px;top:{y + 38}px;width:72px;height:72px;border-radius:50%;background:{FX};display:flex;align-items:center;justify-content:center">'
                     + p("font-size:30px;font-weight:900;color:#FFFFFF", "실행") .replace("font-size:30px", "font-size:20px") + '</div>')
        else:
            o.append(f'<div{rise(1 + i)} style="position:absolute;left:{cx - 36:.0f}px;top:{y + 38}px;width:72px;height:72px;box-sizing:border-box;border-radius:50%;border:3px dashed #C9CED6"></div>')
o.append(caption(GY + 120 + 3 * RHT + 10, "React는 렌더가 끝날 때마다 대괄호 안의 값을 지난번과 견줘서, 달라졌을 때만 effect를 돌려요", 4, size=28))
W("e2", o, "88에서 본 대괄호 세 가지를 렌더 시간표로 다시 그렸어요. 가로가 렌더 순서예요. 대괄호가 없으면 렌더가 끝날 때마다 effect가 돌아요. 빈 대괄호면 처음 한 번만 돌아요. keyword를 적으면 keyword가 바뀐 렌더 뒤에만 돌아요. 렌더 2와 4처럼 count만 바뀌었을 때는 건너뛰어요. React는 렌더가 끝날 때마다 대괄호 안의 값을 지난번 값과 견줘 봐요. 3파트의 비교와 같은 생각이에요. 92와 93의 fetch가 빈 대괄호였던 까닭이 이거예요. 메뉴는 처음 한 번만 받아 오면 되니까요. 이 장은 규칙을 그린 그림이고, 개발 중 StrictMode가 처음에 한 번 더 돌려 보는 것은 4파트에서 봤어요.")

# fetch on a time line (real milliseconds)
o = [sec("e3")] + head(P5, "fetch는 effect에서 출발하고, 답은 set이 되어 다음 렌더를 불러요")
fl = [c for c in SH["ft_load"]["console"] if c["type"] == "log"]


def tfirst(prefix):
    return next(c["t"] for c in fl if c["text"].startswith(prefix))


t_r1, t_fx, t_ans, t_r2 = tfirst("렌더 loading: true"), tfirst("effect"), tfirst("답이 왔어요"), tfirst("렌더 loading: false")
AX0, AX1, T0, T1 = 300, 1800, 0, 1400
tx = lambda t: AX0 + (t - T0) / (T1 - T0) * (AX1 - AX0)
AY = 860
o.append(f'<div style="position:absolute;left:{AX0}px;top:{AY}px;width:{AX1 - AX0}px;height:4px;background:{GRAY}"></div>')
for t in range(0, 1401, 200):
    o.append(f'<div style="position:absolute;left:{tx(t) - 1:.0f}px;top:{AY - 10}px;width:3px;height:24px;background:{GRAY}"></div>')
    o.append(p(f"position:absolute;left:{tx(t) - 60:.0f}px;top:{AY + 22}px;width:120px;text-align:center;font-family:{MONO};font-size:22px;color:{SUB}", f"{t}ms"))
LANES = [("렌더", RND, 300), ("effect", FX, 460), ("화면", DOMC, 640)]
for nm, c, y in LANES:
    o.append(p(f"position:absolute;left:96px;top:{y}px;width:180px;font-size:28px;font-weight:700;color:{c}", nm))
    o.append(f'<div style="position:absolute;left:{AX0}px;top:{y + 20}px;width:{AX1 - AX0}px;height:2px;background:#E7E3DA"></div>')
o.append(chip(tx(t_r1) - 10, 280, "렌더 1  loading true · menus 0", RND, rise(1), 22))
o.append(chip(tx(t_fx) - 10, 440, "effect: fetch를 보내요", FX, rise(2), 22))
o.append(f'<div{WIPE(3)} style="position:absolute;left:{tx(t_fx):.0f}px;top:520px;width:{tx(t_ans) - tx(t_fx):.0f}px;height:18px;border-radius:9px;background:{OR}"></div>')
o.append(p(f"position:absolute;left:{(tx(t_fx) + tx(t_ans)) / 2 - 200:.0f}px;top:548px;width:400px;text-align:center;font-size:24px;font-weight:700;color:{OR}", "서버를 기다리는 중", fade(3)))
o.append(chip(tx(t_ans) - 380, 440, f"답이 왔어요 200 → setMenus", FX, rise(4), 22))
o.append(chip(tx(t_r2) - 420, 280, "렌더 2  loading false · menus 4", RND, rise(5), 22))
o.append(arrow(tx(t_ans) - 60, 436, tx(t_r2) - 160, 340, STC, 5, 4, 14))
o.append(chip(tx(t_r1) - 10, 620, "불러오는 중이에요…", DOMC, rise(1), 22, mono=False))
o.append(chip(tx(t_r2) - 290, 620, "카드 4장", DOMC, rise(5), 22, mono=False))
o.append(caption(950, f"실제로 잰 시각: 렌더 1 {t_r1}ms, effect {t_fx}ms, 답 {t_ans}ms, 렌더 2 {t_r2}ms", 6, color=SUB, size=26))
W("e3", o, "92의 fetch를 시간 위에 놓아 봐요. 서버가 1초 늦게 답하게 하고 시각을 쟀어요. 페이지를 열면 렌더 1이 loading true, 메뉴 0개로 돌아요. 화면에는 불러오는 중이에요가 그려져요. 그다음 effect가 돌면서 fetch를 보내요. 그 뒤 1초 동안 React는 할 일이 없어요. 기다리는 동안 버튼을 누르면 그 렌더는 따로 잘 돌아요. 답이 오면 setMenus와 setLoading이 불려요. 이건 1파트의 계기와 같아요. 그래서 렌더 2가 돌고 카드 네 장이 그려져요. fetch는 렌더 안에서 기다리는 게 아니라, effect에서 출발하고 답이 set이 되어 다음 렌더를 부르는 거예요. 개발 중에는 effect가 두 번 돌아 fetch도 두 번 나가지만 그림에는 한 번만 그렸어요. 시각은 Playwright가 Console 메시지를 받은 때로 잰 값이에요.")

# 93's issue on the same kind of time line
o = [sec("e4")] + head(P5, "93의 try가 catch를 못 한 까닭: try는 답이 오기 전에 이미 끝났어요")
tl = [c for c in SH["trytl_404"]["console"] if c["type"] in ("log", "pageerror")]
t_s = next(c["t"] for c in tl if c["text"].startswith("1."))
t_e = next(c["t"] for c in tl if c["text"].startswith("2."))
t_a = next(c["t"] for c in tl if c["text"].startswith("3."))
t_x = next(c["t"] for c in tl if c["type"] == "pageerror")
B0, B1 = t_s - 20, t_x + 25
AX0, AX1 = 330, 1800
tx = lambda t: AX0 + (t - B0) / (B1 - B0) * (AX1 - AX0)
AY = 760
o.append(f'<div style="position:absolute;left:{AX0}px;top:{AY}px;width:{AX1 - AX0}px;height:4px;background:{GRAY}"></div>')
for t in range((B0 // 10 + 1) * 10, B1 + 1, 10):
    o.append(f'<div style="position:absolute;left:{tx(t) - 1:.0f}px;top:{AY - 10}px;width:3px;height:24px;background:{GRAY}"></div>')
    o.append(p(f"position:absolute;left:{tx(t) - 60:.0f}px;top:{AY + 22}px;width:120px;text-align:center;font-family:{MONO};font-size:22px;color:{SUB}", f"{t}ms"))
for nm, c, y in (("try 블록", BL, 300), ("loadMenus 안", OR, 470), ("오류", RED, 620)):
    o.append(p(f"position:absolute;left:96px;top:{y}px;width:220px;font-size:28px;font-weight:700;color:{c}", nm))
    o.append(f'<div style="position:absolute;left:{AX0}px;top:{y + 20}px;width:{AX1 - AX0}px;height:2px;background:#E7E3DA"></div>')
o.append(f'<div{rise(1)} style="position:absolute;left:{tx(t_s) - 10:.0f}px;top:286px;width:{max(tx(t_e) - tx(t_s) + 40, 60):.0f}px;height:66px;box-sizing:border-box;border:4px dashed {BL};border-radius:12px"></div>')
o.append(tag(tx(t_s) + 60, 319, (f"1. try 시작 · 2. try 끝 ({t_s}ms)" if t_s == t_e else f"1. try 시작 · 2. try 끝 ({t_s}~{t_e}ms)"), BL, 1, 24, lead=False))
o.append(f'<div{WIPE(2)} style="position:absolute;left:{tx(t_s):.0f}px;top:482px;width:{tx(t_a) - tx(t_s):.0f}px;height:18px;border-radius:9px;background:{OR}"></div>')
o.append(p(f"position:absolute;left:{tx(t_s):.0f}px;top:512px;font-size:24px;font-weight:700;color:{OR}", "await fetch가 서버를 기다려요", fade(2)))
o.append(chip(tx(t_a) - 20, 462, f"3. 답 404 ({t_a}ms)", OR, rise(3), 22))
o.append(f'<div{rise(4)} style="position:absolute;left:{tx(t_x) - 22:.0f}px;top:612px;width:44px;height:44px;border-radius:50%;background:{RED};color:#FFFFFF;font-size:26px;font-weight:900;text-align:center;line-height:44px">✕</div>')
o.append(tag(tx(t_x) - 560, 634, "throw: 받아 줄 try가 이미 없어요", RED, 4, 24, lead=False))
o.append(caption(860, "93처럼 try를 async 함수 안, await 둘레에 두면 try가 답이 올 때까지 열려 있어서 catch가 받아요", 5, size=28))
o.append(caption(920, "Console: Uncaught (in promise) Error: 서버 응답 오류: 404", 5, color=RED, size=24))
W("e4", o, "93에서 풀었던 문제를 이 덱의 시간표로 한 번 더 봐요. useEffect 안에서 try로 loadMenus() 부르기를 감쌌어요. 1. try 시작과 2. try 끝은 거의 같은 순간에 찍혀요. loadMenus는 await에서 멈추고 약속만 돌려주니까 try는 바로 끝나요. 그 뒤 loadMenus 안에서 fetch가 서버를 기다리고, 404 답이 와서 throw가 실행돼요. 그때는 try 블록이 끝난 지 오래라서 받아 줄 catch가 없어요. 그래서 Console에 Uncaught in promise가 남아요. 3파트의 비교, 5파트의 effect처럼 이것도 언제 실행되느냐의 문제예요. 93처럼 try를 함수 안 await 둘레에 두면 서버를 기다리는 동안 try가 열려 있어요." + CONS)

# =====================================================================================================================
# Part 6: React DevTools
# =====================================================================================================================
FB = SH["log_fiber"]["fiber"]


def devtools(x, y, w, h, sel="MenuList", attrs="", hl=None):
    """React DevTools' Components tab, drawn from the tree React kept (tools/out/res.json, log_fiber)."""
    lw = int(w * 0.46)
    rows = []
    for k, n in enumerate(FB):
        on = n["name"] == sel and (n["key"] is None)
        bg = "#DCE7FB" if on else ("#FFF3E0" if hl and n["name"] in hl else "transparent")
        key = f' <span style="color:#9A6E3A">key</span>=<span style="color:#1A1AA6">"{n["key"]}"</span>' if n["key"] else ""
        rows.append(f'<div style="height:46px;display:flex;align-items:center;padding-left:{18 + n["depth"] * 28}px;background:{bg}">'
                    + p(f"font-family:{MONO};font-size:22px;color:#8A3EA8;white-space:nowrap", f'{e(n["name"])}{key}') + '</div>')
    node = next(n for n in FB if n["name"] == sel)

    def show(v):
        if isinstance(v, list):
            return f"[{', '.join('{…}' if isinstance(x_, dict) else json.dumps(x_, ensure_ascii=False) for x_ in v)}]"
        if v is None:
            return "null"
        if isinstance(v, bool):
            return "true" if v else "false"
        if isinstance(v, str) and v.startswith("ƒ"):
            return v + "() {}"
        return json.dumps(v, ensure_ascii=False)
    right = [p(f"font-family:{MONO};font-size:24px;font-weight:700;color:#8A3EA8;margin-bottom:14px", e(sel)),
             p(f"font-size:20px;font-weight:700;color:#5F6368;margin:8px 0", "props")]
    for k_, v in node["props"].items():
        right.append(p(f"font-family:{MONO};font-size:21px;line-height:1.7;color:#1F1F1F;white-space:nowrap", f'<span style="color:#881391">{e(k_)}</span>: {e(show(v))}'))
    right.append(p(f"font-size:20px;font-weight:700;color:#5F6368;margin:14px 0 8px", "hooks"))
    for i, hk in enumerate(node["hooks"]):
        val = e(show(hk["value"])) if hk["kind"] == "State" else ""
        right.append(p(f"font-family:{MONO};font-size:21px;line-height:1.7;color:#1F1F1F;white-space:nowrap", f'<span style="color:#5F6368">{i + 1}</span> <span style="color:#881391">{hk["kind"]}</span>{": " + val if val else ""}'))
    tabs = "".join(p(f"font-family:{SANS};font-size:18px;line-height:46px;color:{'#1A73E8' if t == 'Components' else '#5F6368'};border-bottom:{'3px solid #1A73E8' if t == 'Components' else '3px solid transparent'};white-space:nowrap", t) for t in ("Elements", "Console", "⚛ Components", "⚛ Profiler")).replace("⚛ Components", "⚛ Components")
    tabs = tabs.replace(">⚛ Components<", ' style="color:#1A73E8">⚛ Components<') if False else tabs
    return (f'<div{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#FFFFFF;border-radius:12px;overflow:hidden;box-shadow:0 2px 0 #D9D6CE, 0 18px 40px rgba(29,35,48,0.12)">'
            f'<div style="height:48px;background:#F1F3F4;border-bottom:1px solid #DADCE0;display:flex;flex-direction:row;gap:26px;padding:0 22px">'
            + "".join(p(f"font-family:{SANS};font-size:18px;line-height:46px;color:{'#1A73E8' if t.endswith('Components') else '#5F6368'};border-bottom:{'3px solid #1A73E8' if t.endswith('Components') else '3px solid transparent'};white-space:nowrap", t) for t in ("Elements", "Console", "⚛ Components", "⚛ Profiler"))
            + f'</div><div style="display:flex;flex-direction:row;height:{h - 48}px">'
            f'<div style="width:{lw}px;flex:none;border-right:1px solid #DADCE0;padding-top:10px">' + "".join(rows) + '</div>'
            f'<div style="flex:1;padding:18px 26px;overflow:hidden">' + "".join(right) + '</div></div></div>')


o = [sec("d1")] + head(P6, "React DevTools의 Components 탭에 컴포넌트 나무가 그대로 보여요")
o.append(devtools(96, 196, 1240, 600, "MenuList", rise(1)))
o.append(tag(1380, 260, "4파트의 나무와 같은 모양", RND, 2, 26, lead=False))
o.append(tag(1380, 520, "고르면 props와 state가 보여요", STC, 3, 26, lead=False))
o.append(tag(1380, 580, "State 넷: menus, keyword,", STC, 3, 26, lead=False))
o.append(tag(1380, 625, "loading, error 순서예요", STC, 3, 26, lead=False))
o.append(caption(840, "설치: Chrome 웹 스토어에서 React Developer Tools를 추가하고, F12를 열면 ⚛ Components와 ⚛ Profiler 탭이 생겨요", 4, size=26))
o.append(why("console.log를 컴포넌트마다 붙이지 않아도, 지금 state와 props를 바로 볼 수 있어요.", 5))
W("d1", o, "지금까지는 console.log를 붙여 속을 들여다봤어요. React DevTools라는 Chrome 확장을 깔면 붙이지 않아도 볼 수 있어요. Chrome 웹 스토어에서 React Developer Tools를 찾아 추가하고, 카페 앱에서 F12를 열면 Components 탭이 생겨요. 왼쪽에 4파트에서 그린 컴포넌트 나무가 그대로 나와요. 카드에는 key도 보여요. MenuList를 고르면 오른쪽에 props인 onAdd와 hooks가 나와요. State 넷은 useState를 적은 순서대로 menus, keyword, loading, error예요. Effect 둘은 fetch와 탭 제목이에요. 검색칸에 글자를 치면 State 값이 바로 바뀌는 게 보여요. 그림은 확장의 모양을 따라 그렸고, 나무와 값은 실제 앱에서 React가 가진 값을 읽어 옮겼어요.")

o = [sec("d2")] + head(P6, "렌더될 때 테두리를 그려 주는 설정으로 렌더 범위를 눈으로 봐요")
for k, (shot, ttl, lit) in enumerate([("log_add", "담기를 눌렀을 때", "all"), ("log_type", "검색칸에 '모'를 쳤을 때", "list")]):
    x = 96 + k * 880
    od = 1 + k
    o.append(p(f"position:absolute;left:{x}px;top:200px;font-size:30px;font-weight:700;color:{INK}", e(ttl), rise(od)))
    bb = Browser(x, 256, 700, shot, h_css=470, y0=0)
    o.append(bb.html().replace(f'<div style="position:absolute;left:{x}px', '<div' + rise(od) + f' style="position:absolute;left:{x}px', 1))
    d = dom(shot)
    boxes = []
    if lit == "all":
        boxes = [d["main"][0]["rect"], d["header"][0]["rect"], d["section"][0]["rect"]] + [c["rect"] for c in d["card"]]
    else:
        boxes = [d["section"][0]["rect"]] + [c["rect"] for c in d["card"]]
    for r in boxes:
        if r[1] > 470:
            continue
        rx, ry, rw, rh = bb.rect([r[0], r[1], r[2], min(r[3], 470 - r[1])], 0)
        o.append(f'<div{fade(od + 2)} style="position:absolute;left:{rx:.0f}px;top:{ry:.0f}px;width:{rw:.0f}px;height:{rh:.0f}px;box-sizing:border-box;border:4px solid #37AFA9;border-radius:6px"></div>')
o.append(f'<div{rise(5)} style="position:absolute;left:96px;top:{256 + 56 + 470 * 700 / 560 + 30:.0f}px;display:flex;flex-direction:row;align-items:center;gap:16px">'
         + '<div style="width:30px;height:30px;border-radius:6px;background:#1A73E8;display:flex;align-items:center;justify-content:center;color:#FFFFFF;font-size:22px;font-weight:900">✓</div>'
         + p(f"font-family:{SANS};font-size:28px;color:{INK}", "Highlight updates when components render.")
         + p(f"font-size:26px;color:{SUB}", "⚛ Components 탭의 톱니바퀴 › General") + '</div>')
W("d2", o, "DevTools의 설정에서 Highlight updates when components render를 켜면, 렌더된 컴포넌트에 잠깐 테두리를 그려 줘요. 왼쪽은 담기를 눌렀을 때예요. App이 렌더되니 header, 목록, 카드 모두에 테두리가 생겨요. 오른쪽은 검색칸에 모를 쳤을 때예요. MenuList와 모카 카드에만 생겨요. 4파트의 두 나무 그림과 같은 결과예요. 테두리가 많이 생긴다고 DOM이 그만큼 바뀐 건 아니에요. 렌더 범위와 DOM 변화는 다른 이야기라는 것, 3파트에서 봤어요. 이 테두리는 실제 확장의 깜박임을 찍은 게 아니라, 렌더 로그로 확인한 컴포넌트 자리에 같은 모양으로 그린 그림이에요." + SHOT)

# =====================================================================================================================
# Part 7: pitfalls
# =====================================================================================================================
o = [sec("p1")] + head(P7, "push로 고친 배열을 set에 넣으면 렌더가 안 일어나요")
for k, (st, shot, ttl, col) in enumerate([("push", "push_2", "cart.push(\"라떼\"); setCart(cart);", RED), ("spread", "spread_2", "setCart([...cart, \"라떼\"]);", DOMC)]):
    x = 96 + k * 880
    od = 1 + 2 * k
    src = L(st)
    a_ = next(i for i, l in enumerate(src) if "function addLatte" in l)
    ee = Ed(x, 210, 840, src[a_:a_ + (5 if k == 0 else 4)], fname="App.tsx", fs=24, start=a_ + 1, path="my-cafe › src › App.tsx", attrs=rise(od))
    o.append(ee.html())
    h_, c_ = console2(x, 210 + ee.h + 24, 840, logs(shot), 22, 58, rise(od))
    o.append(c_)
    bb = Browser(x, 210 + ee.h + 24 + h_ + 24, 840, shot, h_css=50, y0=56)
    o.append(bb.html().replace(f'<div style="position:absolute;left:{x}px', '<div' + rise(od + 1) + f' style="position:absolute;left:{x}px', 1))
    o.append(sat_label(x, bb.top + bb.h + 10, "라떼 담기를 두 번 누른 뒤", GRAY, fade(od + 1), 22))
W("p1", o, "88에서 push로 고친 배열은 화면이 그대로라고 배웠어요. 렌더 눈으로 보면 까닭이 보여요. 왼쪽은 장바구니 배열에 push하고 같은 배열을 setCart에 넣었어요. 두 번 눌러도 App 렌더가 찍히지 않고 화면은 0잔이에요. 배열 안의 칸은 늘었는데 말이에요. React는 set에 들어온 값이 지난 값과 같은 것인지부터 봐요. 같은 배열을 다시 넣었으니 바뀐 게 없다고 보고 렌더를 건너뛰어요. 오른쪽처럼 펼치기로 새 배열을 만들어 넣으면 다른 배열이라서 렌더가 돌고 1잔, 2잔이 돼요. 담았어요 다음 숫자가 하나 늦은 건 2파트의 사진 이야기예요." + SHOT + CONS + PRET)

o = [sec("p2")] + head(P7, "렌더 중에 함수 밖의 값을 바꾸면 개발 중에 숫자가 어긋나요")
src = L("impure", "components/MenuCard.tsx")
a_ = next(i for i, l in enumerate(src) if l.startswith("let drawn"))
ee = Ed(96, 210, 1000, src[a_:a_ + 11], fname="MenuCard.tsx", fs=22, start=a_ + 1, path="my-cafe › src › components › MenuCard.tsx", clip=True, min_fs=16)
o.append(ee.html())
i_d = ee.find("drawn = drawn + 1")
o.append(ee.tint(1, i_d, 1, RED, 0.3))
o.append(tag(ee.end(i_d) + 20, ee.cy(i_d), "렌더하면서 바깥 값을 바꿔요", RED, 1, 22))
for k, (shot, ttl, col) in enumerate([("impure_load", "npm run dev", RED), ("impure_prod", "npm run preview", DOMC)]):
    x, y = 1180, 200 + k * 390
    o.append(p(f"position:absolute;left:{x}px;top:{y}px;font-size:26px;font-weight:700;color:{col}", ttl, rise(2 + k)))
    bb = Browser(x, y + 46, 644, shot, h_css=196, y0=60)
    o.append(bb.html().replace(f'<div style="position:absolute;left:{x}px', '<div' + rise(2 + k) + f' style="position:absolute;left:{x}px', 1))
o.append(caption(210 + ee.h + 40, "개발 중에는 카드마다 두 번 그려 봐서 2, 4, 6, 8이 되고, 빌드하면 1, 2, 3, 4예요.<br>렌더는 화면 설계도만 돌려주고, 바깥 값 바꾸기는 이벤트 함수나 effect에서 해요.", 4, w=1000, size=28))
W("p2", o, "StrictMode가 찾아 주는 실수가 이런 거예요. MenuCard 파일 맨 위에 drawn이라는 변수를 두고, 카드를 그릴 때마다 1씩 올려서 몇 번째로 그린 카드인지 적었어요. 기대는 1, 2, 3, 4예요. 개발 서버에서 열면 2, 4, 6, 8이 나와요. StrictMode가 카드마다 한 번 더 렌더해 봤기 때문이에요. 빌드한 페이지에서는 1, 2, 3, 4예요. 렌더할 때마다 함수 밖의 값을 바꾸면, 언제 몇 번 렌더되느냐에 따라 결과가 달라져요. 2파트의 약속, 같은 state면 같은 화면을 어긴 거예요. 렌더는 설계도만 돌려주고, 바깥을 바꾸는 일은 버튼의 이벤트 함수나 effect에서 해요." + SHOT + PRET + CLIP)

o = [sec("p3")] + head(P7, "effect 안의 타이머는 처음 렌더의 값만 기억해요")
for k, (st, shot, col, ttl) in enumerate([("stale", "stale_4s", RED, "setSeconds(seconds + 1)"), ("fresh", "fresh_4s", DOMC, "setSeconds((prev) => prev + 1)")]):
    x = 96 + k * 880
    od = 1 + 2 * k
    src = L(st)
    a_ = next(i for i, l in enumerate(src) if "useEffect(() =>" in l)
    ee = Ed(x, 210, 840, src[a_:a_ + 7], fname="App.tsx", fs=24, start=a_ + 1, path="my-cafe › src › App.tsx", attrs=rise(od))
    o.append(ee.html())
    i_s = ee.find("setSeconds")
    o.append(ee.tint(od, i_s, 1, col, 0.28))
    bb = Browser(x, 210 + ee.h + 24, 840, shot, h_css=72, y0=50)
    o.append(bb.html().replace(f'<div style="position:absolute;left:{x}px', '<div' + rise(od + 1) + f' style="position:absolute;left:{x}px', 1))
    o.append(sat_label(x, bb.top + bb.h + 10, "페이지를 열고 5초쯤 뒤", GRAY, fade(od + 1), 22))
o.append(caption(860, "빈 대괄호라 effect는 렌더 1 뒤에 한 번만 돌았고, 그 타이머는 렌더 1의 사진 seconds = 0만 봐요.<br>그래서 1초마다 0 + 1 = 1을 부탁해요. prev를 받으면 React가 늘 최신 값을 넣어 줘요.", 3, size=28))
W("p3", o, "문 연 지 몇 초인지 세는 타이머예요. 빈 대괄호 effect에서 setInterval로 1초마다 seconds + 1을 넣었어요. 5초가 지나도 화면은 1초에서 멈춰요. effect는 렌더 1 뒤에 한 번만 돌았어요. 그 안의 함수는 렌더 1의 사진을 들고 있어서 seconds가 늘 0이에요. 그래서 1초마다 0 더하기 1, 즉 1로 해 달라고만 부탁해요. 2파트에서 본 set의 사진 이야기와 같아요. 오른쪽처럼 prev를 받는 함수를 넘기면 React가 지금 값을 넣어 줘서 5초가 돼요. 88에서 배운 정리 함수 clearInterval도 그대로 둬요." + SHOT + PRET)

# =====================================================================================================================
# Part 8: real situations
# =====================================================================================================================
o = [sec("s1")] + head(P8, "담기 한 번을 다섯 단계로 따라가요")
SW2, SG2 = 316, 37
o += stations(96, 210, SW2, 214, SG2, [
    ("① 계기", STC, ["handleAdd()", "setCount(0 + 1)"]),
    ("② 렌더", RND, ["App · Header", "MenuList · 카드 4", "Footer: 8개"]),
    ("③ 비교", CMP, ["Header의 글자", "\"0\" 과 \"1\"만 달라요"]),
    ("④ 반영", DOMC, ["&lt;p&gt; 글자", "\"0\" → \"1\""]),
    ("⑤ effect", FX, ["MenuList의 effect:", "대괄호 그대로라 쉼"])], 1, 22)
bw3 = Browser(96, 500, 520, "log_add", h_css=172, y0=36)
o.append(bw3.html().replace('<div style="position:absolute;left:96px', '<div' + rise(6) + ' style="position:absolute;left:96px', 1))
o.append(caption(530, "Console 16줄, DOM 1곳, effect 0번.<br>렌더 범위는 count를 가진 App이 정했어요.", 6, x=680, w=1144, size=30))
o.append(caption(670, "count를 Header 가까이 두면 범위가 줄까요? 그 이야기는 React 번외 3에서 해요.", 7, x=680, w=1144, size=26, color=SUB))
W("s1", o, "배운 것을 모아서 담기 한 번을 처음부터 끝까지 따라가요. 첫째, 버튼의 onClick이 handleAdd를 부르고 setCount로 1을 부탁해요. 둘째, count를 가진 App부터 아래로 함수 여덟 개가 렌더돼요. 셋째, 새 설계도를 지난 설계도와 견주니 Header의 글자 하나만 달라요. 넷째, DOM에는 그 글자만 0에서 1로 고쳐요. 다섯째, MenuList의 effect 둘은 대괄호 안의 값이 그대로라서 쉬어요. 그래서 Console에는 16줄이 찍혔지만 DOM은 한 곳, effect는 0번이에요. 렌더 범위를 정한 건 count를 가진 App이에요. state를 어디에 두면 좋을지는 React 번외 3에서 이어서 봐요." + CONS + MUTS)

o = [sec("s2")] + head(P8, "검색칸에 '모' 한 글자를 다섯 단계로 따라가요")
o += stations(96, 210, SW2, 214, SG2, [
    ("① 계기", STC, ["onChange", 'setKeyword("모")']),
    ("② 렌더", RND, ["MenuList", "MenuCard 모카", "2개"]),
    ("③ 비교", CMP, ["input 값이 달라요", "카드 4장 → 1장"]),
    ("④ 반영", DOMC, ["value \"\" → \"모\"", "카드 3장 떼어 냄"]),
    ("⑤ effect", FX, ['정리 ""', '실행 "모" → 탭 제목'])], 1, 22)
items = [it for it in mut_items("fx_type", 0)]
h_, dl = dom_list(96, 500, 900, items[:4], 22, rise(6), "실제로 기록된 DOM 변화")
o.append(dl)
o.append(caption(520, "담기와 견주면 렌더는 2개로 적고,<br>DOM 변화와 effect는 더 많아요.<br>렌더 수, DOM 변화, effect 횟수는 따로 세요.", 7, x=1060, w=764, size=28))
W("s2", o, "이번엔 검색칸에 모를 칠 때예요. 첫째, onChange가 setKeyword로 모를 부탁해요. 둘째, keyword를 가진 MenuList와 걸러진 모카 카드만 렌더돼요. 셋째, 입력칸의 값이 다르고 카드가 네 장에서 한 장이 됐어요. 넷째, DOM에서는 입력칸 값을 고치고 카드 세 장을 떼어 내요. 다섯째, keyword가 바뀌었으니 탭 제목 effect가 지난 값으로 정리한 뒤 모로 다시 실행돼요. 담기와 견주면 렌더는 두 개로 적은데 DOM 변화와 effect는 더 많아요. 렌더 수, DOM 변화, effect 횟수는 서로 다른 이야기라서 따로 세야 해요." + MUTS)

# =====================================================================================================================
# wrap up
# =====================================================================================================================
o = [sec("recap", bg="#FFFFFF")] + head("정리", "막혔을 때 떠올릴 그림")
RC_ = [("화면이 안 바뀌어요", "set을 불렀나요? 새 배열, 새 객체를 넣었나요?", "2, 7파트"),
       ("값이 한 박자 늦어요", "그 렌더의 사진이에요. 다음 렌더에서 바뀌어요", "2파트"),
       ("입력칸 글자, 커서가 사라져요", "컴포넌트를 안에서 만들었나요? key가 순서 번호인가요?", "3파트"),
       ("렌더가 너무 많이 찍혀요", "부모가 렌더되면 자식도 같이. DOM은 바뀐 곳만", "4파트"),
       ("Console이 두 번씩 찍혀요", "개발 중 StrictMode예요. 빌드하면 한 번", "4파트"),
       ("effect 안의 값이 옛값이에요", "대괄호와 prev를 확인해요", "5, 7파트"),
       ("catch가 안 불려요", "오류가 나는 await 줄이 try 안에 있나요?", "5파트")]
for k, (a_, b_, c_) in enumerate(RC_):
    y = 196 + k * 104
    o.append(f'<div{rise(1)}{DELAY(k * 60)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:96px;display:flex;flex-direction:row;align-items:center;gap:30px;border-bottom:2px solid {LINE}">'
             + p(f"width:520px;flex:none;font-size:32px;font-weight:700;color:{INK}", e(a_))
             + p(f"flex:1;font-size:28px;color:{SUB}", e(b_))
             + p(f"width:160px;flex:none;text-align:right;font-size:26px;font-weight:700;color:{RND}", e(c_)) + '</div>')
o.append(caption(950, "다음: React 번외 3 상태 관리 설계에서 state를 어느 컴포넌트에 둘지 정해요", 2, color=RND, size=28))
W("recap", o, "막혔을 때 떠올릴 그림을 한 장에 모았어요. 화면이 안 바뀌면 set을 불렀는지, 새 배열을 넣었는지 봐요. 값이 한 박자 늦으면 그 렌더의 사진이라는 걸 떠올려요. 입력칸이 리셋되면 컴포넌트를 안에서 만들었는지, key가 순서 번호인지 봐요. 렌더가 많이 찍히는 건 부모를 따라 자식이 렌더되기 때문이고, DOM은 바뀐 곳만 고쳐요. Console이 두 번씩 찍히는 건 개발 중 StrictMode예요. effect 안의 값이 옛값이면 대괄호와 prev를 확인해요. catch가 안 불리면 오류가 나는 await 줄이 try 안에 있는지 봐요. 다음 번외에서는 이 렌더 범위를 생각하며 state를 어디에 둘지 정해요.")

# ---------- order and toc ----------
PARTS = [("Lightbulb", OR, "왜 필요한가", "why", "big"), ("Play", RND, "렌더는 함수를 다시 부르는 일", "r1", "r5"), ("Search", CMP, "비교하고 바뀐 곳만 반영", "c1", "c4"),
         ("Users", PUR, "누가 다시 렌더링되나", "t1", "t3"), ("Clock", FX, "useEffect의 시간표", "e1", "e4"), ("Tool", SLATE, "React DevTools로 보기", "d1", "d2"),
         ("Warning", RED, "오류와 함정", "p1", "p3"), ("Star", GR, "실제 상황", "s1", "s2")]
for sid, name in (("r1", "렌더는 함수 호출"), ("c1", "비교와 반영"), ("t1", "누가 렌더되나"), ("e1", "useEffect 시간표"), ("d1", "React DevTools"), ("p1", "오류와 함정"), ("s1", "실제 상황"), ("recap", "정리")):
    SECTIONS[sid] = {"description": name, "start": sid}
want = ["cover", "toc", "why", "why2", "big", "r1", "r2", "r3", "r4", "r5", "c1", "c2", "c3", "c4", "t1", "t2", "t3", "e1", "e2", "e3", "e4",
        "d1", "d2", "p1", "p2", "p3", "s1", "s2", "recap"]
if sorted(want) == sorted(ORDER):
    ORDER[:] = want
else:
    print("missing:", [w for w in want if w not in ORDER], "extra:", [w for w in ORDER if w not in want])
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
SECTIONS["intro"] = {"description": "들어가기", "start": "cover"}
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a_, b_) in enumerate(PARTS):
    x, y = 96 + (i // 4) * 884, 220 + (i % 4) * 170
    rng = f"{page.get(a_, 0)}–{page.get(b_, 0)}쪽"
    t.append(f'<div{rise(1)}{DELAY(i * 60)} style="position:absolute;left:{x}px;top:{y}px;width:844px;height:146px;display:flex;flex-direction:row;align-items:center;gap:26px;border-bottom:2px solid {LINE}">'
             f'<p style="width:60px;font-size:64px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:48px;height:48px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:36px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:26px;color:{GRAY}">{rng}</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:930px;font-size:28px;color:{SUB}">{page.get("recap", 0)}쪽은 막혔을 때 떠올릴 그림이에요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트에서 담기 한 번에 Console이 16줄 찍히는 장면과 오늘 쓸 큰 그림을 봐요. 2파트는 렌더가 함수를 다시 부르는 일이라는 것, 3파트는 React가 비교해서 바뀐 곳만 DOM에 고친다는 것이에요. 4파트는 누가 다시 렌더링되는지와 StrictMode, 5파트는 useEffect가 언제 도는지 시간표로 봐요. 6파트는 React DevTools로 같은 것을 눈으로 보고, 7파트는 자주 나는 함정 셋, 8파트는 담기와 검색을 다섯 단계로 따라가요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-09T09:00:00Z"}, "lists": "js", "title": "React 번외 2: React 렌더링 원리", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
