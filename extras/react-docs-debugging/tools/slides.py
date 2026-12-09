# Slides of the extra deck, cover to part 3. Run through gen.py, which defines the helpers.
P1, P2, P3, P4, P5, P6 = "1. 왜 필요한가", "2. 오류 메시지 읽기", "3. 브라우저 도구로 단서 모으기", "4. 공식 문서 읽기", "5. 검색과 AI에게 묻기", "6. 실제 상황"
CFS = 24                       # console font size on most slides
CLH = CFS * 1.45


def con(x, y, w, rows, fs=CFS, h=None, attrs="", tid=None, active="Console", tabs=TABS):
    inner = con_rows_html(rows, fs)
    hh = h or (49 + sum(20 + len(r[1]) * fs * 1.45 + 1 for r in rows) + 6)
    return devtools(x, y, w, int(hh), active, inner, attrs, tid, tabs), int(hh)


def cline(y, row_k_lines_before, i, fs=CFS, rows_before=0):
    """Top y of line i of a console row, given how many lines the rows above it have."""
    return y + 49 + 10 + rows_before * 21 + row_k_lines_before * fs * 1.45 + i * fs * 1.45


def cx_(x, chars, stack=False, fs=CFS):
    return x + 18 + 34 + (32 if stack else 0) + chars * fs * 0.6


SHAPE_FIRST, SHAPE_FR = stack_lines("shape")
SHAPE_ERR = ["Uncaught " + SHAPE_FIRST] + [((f"at {fn} ({loc})"), not mine) for fn, loc, mine in SHAPE_FR[:3]]
REACT_WARN = ["An error occurred in the <MenuList> component.", "Consider adding an error boundary to your tree to customize error handling behavior.",
              "Visit https://react.dev/link/error-boundaries to learn more about error boundaries."]
LINE_FILTER = next(k + 1 for k, l in enumerate(L("ok")) if "menus.filter" in l)

# =====================================================================================================================
# cover
# =====================================================================================================================
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#7DD3F0;letter-spacing:2px">풀스택 AI/AX 엔지니어 · React 번외 4</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:84px;font-weight:900;line-height:1.16;color:#F6F5F1">막히면 혼자<br>찾아가는 법</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">공식 문서와 디버깅으로<br>문제 해결하기</p>']
TOOLS = [("Console", "#F08A8A", "오류 문장"), ("Network", "#5CC8D0", "서버와 주고받은 것"), ("⚛ Components", "#7FA8F5", "컴포넌트 안의 값"),
         ("Sources", "#B7A1F0", "멈춰서 보기"), ("react.dev · MDN", "#5BC48A", "공식 문서"), ("AI · 튜터", "#E7A64C", "묻고 확인하기")]
for k, (t, c, sub) in enumerate(TOOLS):
    x, y = 1060 + (k % 2) * 400, 210 + (k // 2) * 220
    cov.append(nbox(x, y, 360, 170, t, c, sub, 2, fs=32, fill="#252C3A", subc="#C9D2E3", attrs=DELAY(k * 80)))
W("cover", cov, "이 번외는 처음 보는 오류를 만났을 때 혼자 원인을 찾아가는 방법을 모았어요. 수업은 진도가 빨라서 문법을 익히는 데 시간을 거의 다 썼어요. 그런데 현업에서 가장 오래 쓰는 기술은 막혔을 때 스스로 단서를 모으고 공식 문서로 확인하는 일이에요. 오른쪽 여섯 칸이 오늘 쓰는 도구예요. 브라우저의 Console, Network, React 개발자 도구의 Components, Sources, 그리고 공식 문서와 AI예요. 소재는 93까지 만든 우리 카페 앱이에요.")
ORDER.append("toc")

# =====================================================================================================================
# Part 1: why
# =====================================================================================================================
o = [sec("why")] + head(P1, "어느 아침, 메뉴판이 하얗게 비었어요")
bw = Browser(96, 196, 700, "shape", h_css=560)
o.append(bw.html())
o.append(p(f"position:absolute;left:96px;top:{196 + bw.h + 22}px;width:700px;font-size:26px;color:{SUB}", "어제까지 잘 뜨던 localhost:5173이에요. 글자 하나 없어요."))
TRY = [("어제 고친 App.tsx를 되돌려요", "그대로예요"), ("npm install을 다시 쳐요", "그대로예요"), ("파이썬 서버를 껐다 켜요", "그대로예요")]
o.append(p(f"position:absolute;left:900px;top:206px;font-size:32px;font-weight:700;color:{INK}", "짐작으로 해 본 것"))
for k, (a_, b_) in enumerate(TRY):
    y = 280 + k * 150
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:900px;top:{y}px;width:924px;height:120px;box-sizing:border-box;display:flex;flex-direction:row;align-items:center;gap:26px;padding:0 34px;border-radius:16px;background:#FFFFFF;border:2px solid {LINE}">'
             + p(f"width:48px;flex:none;font-size:40px;font-weight:900;color:{GRAY}", f"{k + 1}")
             + p(f"flex:1;font-size:32px;color:{INK}", e(a_))
             + p(f"font-size:28px;font-weight:700;color:{RED};white-space:nowrap", "✕ " + b_) + '</div>')
o.append(f'<div{rise(4)} style="position:absolute;left:900px;top:760px;width:924px;box-sizing:border-box;padding:28px 34px;border-left:8px solid {RED};background:#FFFFFF;border-radius:0 16px 16px 0">'
         + p(f"font-size:32px;font-weight:700;line-height:1.45;color:{INK}", "화면만 봐서는 어디가 고장 났는지 몰라요.<br>그래서 짐작으로 고치다 시간만 가요") + '</div>')
W("why", o, "화면만 보고 짐작으로 고치면 원인과 상관없는 곳을 계속 건드리게 돼요. 어느 아침 카페 앱을 열었더니 메뉴판이 통째로 하얗게 비었다고 해 봐요. 어제 고친 App.tsx를 되돌려 보고, npm install을 다시 치고, 파이썬 서버도 껐다 켜 봐요. 셋 다 화면은 그대로예요. 화면에는 단서가 하나도 없어서 어디를 고쳐야 할지 알 수 없어요. 처음 개발을 배울 때 가장 많이 쓰는 시간이 바로 이 짐작이에요. 원인은 다른 곳에 있었어요. 다음 장에서 봐요." + SHOT)

o = [sec("why2")] + head(P1, "단서는 이미 브라우저 안에 있었어요")
bw2 = Browser(96, 196, 470, "shape", h_css=470)
o.append(bw2.html())
o.append(keys(1, 160, 196 + bw2.h + 60, "F12", 34))
cw, chh = con(640, 196, 1184, [("error", SHAPE_ERR, ""), ("warn", REACT_WARN, "")], fs=23, attrs=rise(1), tid="why2-con", h=450)
o.append(cw)
y0 = 196 + 49 + 10
lh = 23 * 1.45
o.append(underline(2, cx_(640, 9, fs=23), cx_(640, len(SHAPE_ERR[0]), fs=23), y0 + lh - 2, RED, 5))
o.append(box(3, cx_(640, 3 + len("MenuList ("), True, 23) - 6, y0 + lh + 2, 24 * 0.6 * 23 / 24 * len(f"MenuList.tsx:{LINE_FILTER}:23") + 12, lh - 2, RED, 4, 8))
o.append(tag(cx_(640, 3 + len(SHAPE_ERR[1][0]) - 3, True, 23) + 30, y0 + lh * 1.5, f"{LINE_FILTER}번째 줄", RED, 3, 26))
wy = y0 + 4 * lh + 21
o.append(box(4, cx_(640, len("An error occurred in the "), fs=23) - 4, wy + 2, len("<MenuList>") * 23 * 0.6 + 8, lh - 2, OR, 4, 8))
o.append(tag(cx_(640, len(REACT_WARN[0]), fs=23) + 24, wy + lh / 2, "어느 컴포넌트인지", OR, 4, 26))
o.append(p(f"position:absolute;left:640px;top:{196 + chh + 40}px;width:1184px;font-size:30px;font-weight:700;line-height:1.45;color:{INK}", "무엇이, 어디서(15번째 줄), 어느 컴포넌트에서 났는지 다 적혀 있어요", fade(4)))
W("why2", o, "F12를 누르면 브라우저가 이미 원인을 적어 두었어요. 같은 하얀 화면에서 F12를 눌러 Console을 열었어요. 맨 위 빨간 줄은 menus.filter is not a function이에요. 바로 아래 줄에 MenuList.tsx의 15번째 줄이라고 자리까지 적혀 있어요. 노란 줄은 React가 덧붙인 안내인데, MenuList 컴포넌트에서 오류가 났다고 알려 줘요. 짐작으로 App.tsx를 되돌릴 필요가 없었던 거예요. 왜 menus에 filter가 없는지는 3파트에서 Network 탭으로 마저 찾아요." + SHOT + PANEL + " 노란 줄은 Console에 실제로는 줄바꿈이 한 번 더 들어가요.")

o = [sec("big")] + head(P1, "문제를 푸는 순서는 늘 같아요: 보고, 모으고, 확인하고, 고쳐요")
STEP = [("1  증상 보기", "화면이 어떻게 이상한가", INK, ["앱 화면"]),
        ("2  단서 모으기", "브라우저가 적어 둔 것", CON, ["Console", "Network", "⚛ Components", "Sources"]),
        ("3  이해하기", "왜 그런지 문서로 확인", DOC, ["react.dev · MDN", "검색", "AI · 튜터"]),
        ("4  고치고 다시 보기", "한 곳만 고치고 1로", GR, ["저장", "새로고침"])]
COLS = {"Console": CON, "Network": NET, "⚛ Components": RDT, "Sources": SRC, "react.dev · MDN": DOC, "검색": DOC, "AI · 튜터": AIC, "앱 화면": SLATE, "저장": GR, "새로고침": GR}
BXW, GAP = 390, 56
for k, (t, sub, c, chips) in enumerate(STEP):
    x = 96 + k * (BXW + GAP)
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:{x}px;top:250px;width:{BXW}px;height:170px;box-sizing:border-box;border-radius:18px;background:#FFFFFF;border:4px solid {c};padding:24px 28px">'
             + p(f"font-size:34px;font-weight:900;color:{c};white-space:nowrap", t) + p(f"margin-top:10px;font-size:25px;color:{SUB};white-space:nowrap", sub) + '</div>')
    for j, ch in enumerate(chips):
        o.append(p(f"position:absolute;left:{x}px;top:{460 + j * 76}px;width:{BXW}px;box-sizing:border-box;padding:12px 22px;border-radius:12px;background:{'#FFFFFF'};border:3px solid {COLS[ch]};font-size:27px;font-weight:700;color:{COLS[ch]};white-space:nowrap", e(ch), fade(k + 1)))
    if k < 3:
        o.append(arrow(x + BXW + 8, 335, x + BXW + GAP - 8, 335, GRAY, k + 2, 5, 16))
# loop back
o.append(f'<svg{WIPE(5)} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none"><path d="M{96 + 3 * (BXW + GAP) + BXW / 2},{460 + 2 * 76 + 20} L{96 + 3 * (BXW + GAP) + BXW / 2},860 L{96 + BXW / 2},860 L{96 + BXW / 2},{480}" fill="none" stroke="{GR}" stroke-width="5" stroke-dasharray="14 10"/></svg>')
o.append(p(f"position:absolute;left:760px;top:822px;width:400px;text-align:center;padding:4px 0;background:#F6F5F1;font-size:26px;font-weight:700;color:{GR}", "안 고쳐졌으면 다시 1부터", fade(5)))
o.append(p(f"position:absolute;left:96px;top:910px;width:1728px;font-size:26px;color:{SUB}", "2파트는 Console 오류 읽기, 3파트는 Network·Components·Sources, 4파트와 5파트는 문서·검색·AI예요", fade(5)))
W("big", o, "막혔을 때 하는 일은 네 단계로 늘 같아요. 1 화면이 어떻게 이상한지 정확히 봐요. 2 브라우저가 적어 둔 단서를 모아요. Console은 오류 문장, Network는 서버와 주고받은 것, React 개발자 도구의 Components는 컴포넌트 안의 값, Sources는 코드를 멈춰서 보는 곳이에요. 3 단서가 왜 그런지 공식 문서, 검색, AI로 확인해요. 4 한 곳만 고치고 다시 1로 가서 화면을 봐요. 여러 곳을 한꺼번에 고치면 무엇이 효과가 있었는지 몰라요. 오늘 덱은 이 순서를 따라가요.")

# =====================================================================================================================
# Part 2: reading an error
# =====================================================================================================================
o = [sec("e1")] + head(P2, "Console 오류는 첫 줄, 내 파일 줄 순서로 읽고, React 안쪽 줄은 건너뛰어요")
EFS = 26
cw, chh = con(96, 196, 1728, [("error", SHAPE_ERR, "")], fs=EFS, tid="e1-con")
o.append(cw)
y0, lh = 196 + 49 + 10, EFS * 1.45
w_type = len("Uncaught TypeError")
o.append(underline(1, cx_(96, 9, fs=EFS), cx_(96, w_type, fs=EFS), y0 + lh - 3, RED, 5))
o.append(underline(1, cx_(96, w_type + 2, fs=EFS), cx_(96, len(SHAPE_ERR[0]), fs=EFS), y0 + lh - 3, OR, 5))
LX = 1420
o.append(tag(LX, y0 + lh / 2, "① 종류와 내용", RED, 1, 25))
loc = f"MenuList.tsx:{LINE_FILTER}:23"
o.append(box(2, cx_(96, len("at MenuList ("), True, EFS) - 5, y0 + lh + 3, len(loc) * EFS * 0.6 + 10, lh - 4, BL, 4, 8))
o.append(tag(LX, y0 + lh * 1.5, "② 내 파일 : 줄 : 칸", BL, 2, 25))
o.append(f'<svg{fade(3)} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none"><path d="M{LX - 30},{y0 + lh * 2 + 6} L{LX - 18},{y0 + lh * 2 + 6} L{LX - 18},{y0 + lh * 4 - 6} L{LX - 30},{y0 + lh * 4 - 6}" fill="none" stroke="{GRAY}" stroke-width="4"/></svg>')
o.append(tag(LX, y0 + lh * 3, "③ 안쪽 줄은 건너뛰기", GRAY, 3, 28))
ew = ed("ok", a=9, b=16, left=96, top=196 + chh + 50, w=1100, fs=26)
o.append(ew.html())
o.append(ew.lsp(4, LINE_FILTER - 10))
o.append(arrow(cx_(96, len("at MenuList (") + 6, True, EFS), y0 + lh * 2 - 2, cx_(96, len("at MenuList (") + 6, True, EFS), ew.top - 8, BL, 4, 5, 16, dash=True))
o.append(f'<div{rise(5)} style="position:absolute;left:1250px;top:{ew.top}px;width:574px;box-sizing:border-box;padding:26px 30px;border-radius:16px;background:#FFFFFF;border:2px solid {LINE}">'
         + p(f"font-size:27px;line-height:1.6;color:{INK}", f'<span style="font-family:{MONO};color:{OR}">menus.filter</span>가 함수가 아니래요.<br>배열이라면 filter가 있어야 해요.<br><b>menus에 배열 아닌 것이 들었어요</b>') + '</div>')
o.append(why("오류 줄 수십 개를 다 읽지 않고, 내가 쓴 파일이 나오는 첫 줄로 바로 가요", 5))
W("e1", o, "Console 오류는 세 칸만 골라 읽으면 돼요. ① 첫 줄은 오류의 종류와 내용이에요. TypeError는 값의 종류가 맞지 않는다는 뜻이고, 뒤의 문장이 무엇이 맞지 않는지 알려 줘요. ② 그 아래 at으로 시작하는 줄 중 내가 만든 파일이 나오는 첫 줄을 찾아요. MenuList.tsx 15번째 줄 23번째 칸이에요. Console에서는 이 글자를 누르면 그 줄로 바로 가요. ③ 그 아래 react-dom이 붙은 줄은 React 안쪽이라 읽지 않아도 돼요. 15번째 줄을 열어 보면 menus.filter가 있어요. filter는 배열에 있는 함수라서, menus에 배열이 아닌 무언가가 들었다는 것까지 알아낼 수 있어요." + PANEL + " 회색 줄은 실제 Console에서 더 길게 이어져요.")

o = [sec("e2")] + head(P2, "자주 보는 오류 문장 다섯, '무엇이'와 '어떻게 됐다'로 나눠 읽어요")
ERRS = [("menus.filter", " is not a function", "menus에 filter 함수가 없어요. 배열이 아니에요", "그 값을 console.log, Network의 답", "이 덱"),
        ("undefined", " (reading 'city')", "Cannot read properties of … : undefined에서 city를 꺼내려 했어요", "점 앞의 값이 비었는지", "77"),
        ("useState", " is not defined", "이 이름을 몰라요", "import 줄, 철자", "88"),
        ("Unexpected token '<'", ', "<!DOCTYPE "... is not valid JSON', "JSON 자리에 HTML 페이지가 왔어요", "Network의 주소와 Response", "92"),
        ("Too many re-renders", "", "그리는 도중 set을 불러 끝없이 다시 그려요", "함수 몸통의 set, onClick={f()}", "88, 89")]
o.append(f'<div style="position:absolute;left:96px;top:200px;width:1728px;height:50px;display:flex;flex-direction:row;align-items:center;border-bottom:3px solid {INK}">'
         + p(f"width:760px;font-size:24px;font-weight:700;color:{SUB}", "오류 문장") + p(f"width:520px;font-size:24px;font-weight:700;color:{SUB}", "뜻")
         + p(f"width:340px;font-size:24px;font-weight:700;color:{SUB}", "먼저 볼 곳") + p(f"font-size:24px;font-weight:700;color:{SUB}", "챕터") + '</div>')
for k, (a_, b_, m_, w_, c_) in enumerate(ERRS):
    y = 262 + k * 136
    o.append(f'<div{rise(1)}{DELAY(k * 80)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:124px;display:flex;flex-direction:row;align-items:center;border-bottom:2px solid {LINE}">'
             + p(f"width:760px;flex:none;box-sizing:border-box;padding-right:24px;font-family:{MONO};font-size:25px;line-height:1.4;word-break:keep-all;overflow-wrap:anywhere", f'<span style="color:{BL};font-weight:700">{e(a_)}</span><span style="color:{RED}">{e(b_)}</span>')
             + p(f"width:520px;flex:none;box-sizing:border-box;padding-right:24px;font-size:24px;line-height:1.4;color:{INK};word-break:keep-all", e(m_))
             + p(f"width:340px;flex:none;box-sizing:border-box;padding-right:20px;font-size:23px;line-height:1.4;color:{SUB};word-break:keep-all", e(w_))
             + p(f"font-size:24px;font-weight:700;color:{GRAY};white-space:nowrap", e(c_)) + '</div>')
o.append(p(f"position:absolute;left:96px;top:{262 + 5 * 136 + 26}px;width:1728px;font-size:26px;color:{SUB}", f'<span style="color:{BL};font-weight:700">파랑</span>은 내 코드의 이름이나 값, <span style="color:{RED}">빨강</span>은 JavaScript가 알려 준 상태예요. 검색할 때는 빨간 쪽을 써요(5파트)', fade(2)))
W("e2", o, "오류 문장은 무엇이와 어떻게 됐다 두 조각으로 나눠 읽으면 뜻이 보여요. 파랑으로 칠한 앞쪽은 내 코드에 나오는 이름이나 값이고, 빨강으로 칠한 뒤쪽은 JavaScript가 알려 주는 상태예요. menus.filter is not a function은 menus.filter가 함수가 아니라는 뜻이에요. 둘째 줄은 77에서 본 오류로, undefined에서 city를 꺼내려 했다는 뜻이라 점 앞의 값이 비었는지 봐요. useState is not defined는 88에서 import를 빼먹었을 때 봤어요. Unexpected token은 92에서 없는 주소를 불렀을 때 HTML 페이지가 와서 났어요. Too many re-renders는 88과 89에서 그리는 도중 set을 불렀을 때 났어요. 표의 문장은 각 챕터에서 실제로 실행해 옮긴 메시지예요. 둘째 줄은 앞부분 Cannot read properties of를 뜻 칸으로 옮겨 적었어요.")

o = [sec("e3")] + head(P2, "오류는 세 곳에 나와요: 쓰는 중, 저장한 순간, 브라우저에서 돌 때")
TL = [("쓰는 중", "VS Code 빨간 밑줄", BL, "타입이 안 맞아요"), ("저장한 순간", "Vite 빨간 화면", OR, "문법이 깨졌어요"), ("브라우저에서 돌 때", "Console 빨간 줄", RED, "실행해 보니 값이 이상해요")]
CW3, CG3 = 548, 42
o.append(f'<div style="position:absolute;left:96px;top:236px;width:1728px;height:8px;border-radius:4px;background:#E7E3DA"></div>')
for k, (t, sub, c, why_) in enumerate(TL):
    x = 96 + k * (CW3 + CG3)
    o.append(f'<div{fade(k + 1)} style="position:absolute;left:{x + CW3 / 2 - 14}px;top:226px;width:28px;height:28px;border-radius:50%;background:{c}"></div>')
    o.append(p(f"position:absolute;left:{x}px;top:270px;width:{CW3}px;text-align:center;font-size:32px;font-weight:900;color:{c}", t, fade(k + 1)))
    o.append(p(f"position:absolute;left:{x}px;top:318px;width:{CW3}px;text-align:center;font-size:25px;color:{SUB}", sub, fade(k + 1)))
    o.append(p(f"position:absolute;left:{x}px;top:720px;width:{CW3}px;text-align:center;font-size:28px;font-weight:700;color:{INK}", why_, fade(k + 1)))
# 1. VS Code: m.prise
msg, code, fpath, ln_, col_ = tsc_msg("e_prise")
lines_p = L("e_prise")
ip = next(k for k, l in enumerate(lines_p) if "m.prise" in l)
ev = Ed(96, 380, CW3, [lines_p[ip].strip()], fname="MenuList.tsx", fs=21, start=ip + 1, squig={0: "prise"}, path="src › components", min_fs=15, clip=True)
o.append(f'<div{rise(1)}>' + ev.html() + hover(96, ev.top + ev.h + 14, CW3, msg, code, fs=21) + '</div>')
# 2. Vite overlay
_op, (_l, _t, _r, _b) = overlay_crop("syntax")
_cb = (_l, _t, _l + 1000, _t + 440)
_oh = int(CW3 * 440 / 1000)
o.append(f'<div{rise(2)} style="position:absolute;left:{96 + CW3 + CG3}px;top:380px;width:{CW3}px;height:{_oh}px;border-radius:10px;overflow:hidden;box-shadow:0 18px 40px rgba(29,35,48,0.18)">'
         f'<img src="{img_uri(_op, _cb)}" style="position:absolute;left:0;top:0;width:{CW3}px;height:{_oh}px">'
         f'<div style="position:absolute;right:0;top:0;width:90px;height:{_oh}px;background:linear-gradient(90deg, rgba(24,24,24,0), #181818)"></div></div>')
# 3. Console
cw3, ch3 = con(96 + 2 * (CW3 + CG3), 380, CW3, [("error", ["Uncaught " + SHAPE_FIRST, f"at MenuList (MenuList.tsx:{LINE_FILTER}:23)"], "")], fs=21, attrs=rise(3), h=250, tabs=("Elements", "Console", "Sources", "Network"))
o.append(cw3)
o.append(why("앞 단계에서 잡힐수록 빨리 고쳐요. 밑줄이 있으면 저장하기 전에 먼저 봐요", 4))
W("e3", o, "오류는 언제 알아채느냐에 따라 세 곳에 나와요. 첫째는 코드를 쓰는 중이에요. VS Code가 TypeScript로 검사해서 빨간 밑줄을 긋고, 마우스를 올리면 Property prise does not exist on type Menu, Did you mean price처럼 알려 줘요. 둘째는 저장한 순간이에요. JSX 괄호나 태그가 깨지면 Vite가 브라우저에 빨간 화면을 띄우고 몇 번째 줄인지 알려 줘요. 셋째는 브라우저에서 코드가 돌 때예요. 서버가 보낸 값처럼 실행해 봐야 아는 문제는 Console에 빨간 줄로 나와요. 앞 단계에서 잡을수록 빨리 고쳐요. 그래서 밑줄이 보이면 저장하기 전에 먼저 해결해요." + " 밑줄 메시지는 같은 파일을 tsc로 검사한 실제 메시지이고, 말풍선 모양은 VS Code를 따라 그린 그림이에요. Vite 빨간 화면은 실제 캡처예요." + PANEL)

o = [sec("e4")] + head(P2, "빨간 줄이라고 다 멈추지는 않아요. 화면이 멀쩡해도 경고는 고쳐요")
KEY_MSG = ['Each child in a list should have a unique "key" prop.', "Check the render method of `section`. It was passed a child from MenuList.", "See https://react.dev/link/warning-keys for more information."]
HW = 840
bl = Browser(96, 196, 400, "nokey", h_css=360)
o.append(bl.html())
o.append(p(f"position:absolute;left:520px;top:226px;width:416px;font-size:30px;font-weight:900;color:{GR}", "화면은 멀쩡해요"))
o.append(p(f"position:absolute;left:520px;top:276px;width:416px;font-size:25px;line-height:1.5;color:{SUB}", "87에서 본 key 경고예요. 목록이 바뀌면 엉뚱한 카드가 움직일 수 있어요"))
ck, chk_ = con(96, 196 + bl.h + 30, HW, [("error", KEY_MSG, "")], fs=21, attrs=rise(1), h=236)
o.append(ck)
br = Browser(984, 196, 400, "shape", h_css=360)
o.append(br.html())
o.append(p(f"position:absolute;left:1408px;top:226px;width:416px;font-size:30px;font-weight:900;color:{RED}", "화면이 멈췄어요"))
o.append(p(f"position:absolute;left:1408px;top:276px;width:416px;font-size:25px;line-height:1.5;color:{SUB}", "Uncaught가 붙은 오류는 그 컴포넌트를 그리지 못해요"))
cs, chs = con(984, 196 + br.h + 30, HW, [("error", ["Uncaught " + SHAPE_FIRST], ""), ("warn", REACT_WARN[:1], "")], fs=21, attrs=rise(2), h=236)
o.append(cs)
uy = 196 + br.h + 30 + 49 + 10
o.append(underline(3, cx_(984, 0, fs=21), cx_(984, len("Uncaught"), fs=21), uy + 21 * 1.45 - 2, RED, 5))
o.append(underline(3, cx_(96, 0, fs=21), cx_(96, len("Each child in a list should have a unique \"key\" prop."), fs=21), 196 + bl.h + 30 + 59 + 21 * 1.45 - 2, OR, 5))
o.append(p(f"position:absolute;left:96px;top:{max(196 + bl.h + 30 + chk_, 196 + br.h + 30 + chs) + 40}px;width:1728px;font-size:28px;font-weight:700;color:{INK}", "Uncaught가 있으면 멈춘 오류, 없으면 React가 알려 주는 경고예요. 둘 다 Console에서 지워질 때까지 고쳐요", fade(3)))
W("e4", o, "Console의 빨간 줄이 모두 화면을 멈추게 하지는 않아요. 왼쪽은 87에서 본 key 경고예요. React 19는 이 경고를 빨간 줄로 찍지만 화면은 멀쩡히 돌아가요. 그래도 목록 순서가 바뀌면 엉뚱한 카드에 입력이 붙는 문제가 생기니 고쳐야 해요. 오른쪽은 앞에서 본 TypeError예요. 앞에 Uncaught가 붙어 있고, 이 오류가 난 MenuList를 그리지 못해서 화면이 비었어요. Uncaught는 아무도 잡지 않은 오류라는 뜻이에요. 구별하는 법은 하나예요. Uncaught가 있으면 멈춘 오류, 없으면 알려 주는 경고예요. 둘 다 Console에서 사라질 때까지 고치는 습관을 들여요." + SHOT + PANEL)

# =====================================================================================================================
# Part 3: browser tools
# =====================================================================================================================
OKN = net_rows("ok")
o = [sec("n1")] + head(P3, "Network 탭은 브라우저와 서버가 주고받은 요청 목록이에요", NET)
NW = 1150
inner = netpanel(OKN, NW, filt="Fetch/XHR", fs=24) + p(f"position:absolute;left:18px;bottom:14px;font-family:{SANS};font-size:19px;color:#5F6368", f"{len(OKN)} / {len(SH['ok']['net'])} requests")
o.append(devtools(96, 196, NW, 460, "Network", inner, tid="n1-net"))
TY = 196 + 49 + 46 + 42
cols_x = [96, 96 + NW * 0.40, 96 + NW * 0.57, 96 + NW * 0.73]
for k, (cx0, t, c) in enumerate(zip(cols_x, ["주소의 끝", "상태 번호", "보낸 곳", "걸린 시간"], [INK, NET, SUB, SUB])):
    o.append(p(f"position:absolute;left:{cx0 + 14:.0f}px;top:{196 + 460 + 26}px;font-size:25px;font-weight:700;color:{c};white-space:nowrap", "↑ " + t, fade(2)))
o.append(spot(1, 96 + 14 + NW * 0.40 * 0 + 380, TY - 4 + 0, 300, 44, pad=8, dim=0.45))
o.append(spot_off(2))
o.append(box(3, 96 + 6, TY + 36 + 2, NW - 12, 24 * 2 * 2 - 4, NET, 4, 8))
o.append(tag(96 + 30, TY + 36 + 4 * 24 + 50, "↑ 개발 중엔 두 번 가요 (88의 StrictMode)", NET, 3, 26, lead=False))
ba = Browser(1300, 196, 524, "ok", h_css=430)
o.append(ba.html())
o.append(p(f"position:absolute;left:1300px;top:{196 + ba.h + 30}px;width:524px;font-size:25px;line-height:1.5;color:{SUB}", "F12, Network 탭을 연 다음 새로고침해야 목록이 채워져요", fade(3)))
o.append(why("화면이 이상할 때 서버 쪽 문제인지 내 코드 문제인지 여기서 갈라요", 4))
W("n1", o, "Network 탭에는 페이지가 서버와 주고받은 요청이 한 줄씩 쌓여요. F12를 누르고 Network 탭을 연 다음 새로고침해요. 탭을 열기 전에 오간 요청은 기록되지 않아서, 처음엔 목록이 비어 있어요. 우리 앱은 파일까지 18개를 요청해요. 위의 Fetch/XHR을 누르면 fetch로 보낸 요청만 남아요. 열은 넷만 보면 돼요. Name은 요청한 주소의 끝, Status는 서버가 보낸 번호, Type은 누가 보냈는지, Time은 걸린 시간이에요. menus.json이 두 줄인 건 개발 중에 StrictMode가 effect를 한 번 더 실행해서예요. 88에서 본 것과 같아요." + SHOT + PANEL + " 이 화면에서 menus.json 두 줄은 둘 다 200이었어요.")

SHN = net_rows("shape")
body = SHN[0]["body"]
o = [sec("n2")] + head(P3, "요청 한 줄을 누르면 서버가 보낸 답이 그대로 보여요", NET)
o.append(devtools(96, 196, 640, 330, "Network", netpanel(SHN, 640, sel=0, fs=21), tid="n2-list"))
o.append(cursor(1, 96 + 120, 196 + 49 + 46 + 42 + 36 + 21))
hdr = kv([("Request URL", SHN[0]["url"], None), ("Request Method", SHN[0]["method"], None), ("Status Code", f'{SHN[0]["status"]} {SHN[0]["statusText"]}', "#188038")], fs=21, kw=230)
o.append(devtools(800, 196, 1024, 290, "Network", reqpanel(1024, "Headers", hdr), attrs=rise(1), tabs=("Network",)))
blines = body.rstrip("\n").split("\n")[:9]
resp = p(f"font-family:{MONO};font-size:22px;line-height:1.45;color:#1F1F1F;white-space:pre", e("\n".join(blines)) + "\n  …")
o.append(devtools(800, 520, 1024, 430, "Network", reqpanel(1024, "Response", resp), attrs=rise(2), tabs=("Network",)))
o.append(ring(3, 800 + 22, 520 + 49 + 42 + 16 + 22 * 1.45 * 1, 13 * 22 * 0.6, 22 * 1.45, RED, 5))
o.append(tag(800 + 22 + 13 * 22 * 0.6 + 60, 520 + 49 + 42 + 16 + 22 * 1.45 * 1.5, '배열 [ ] 이 아니라 객체 { "menus": [ … ] }', RED, 3, 26))
o.append(f'<div{rise(4)} style="position:absolute;left:96px;top:570px;width:640px;box-sizing:border-box;padding:24px 28px;border-left:8px solid {NET};background:#FFFFFF;border-radius:0 16px 16px 0">'
         + p(f"font-size:26px;line-height:1.55;color:{INK}", f"200이라 서버는 잘 답했어요.<br>서버가 답의 모양을 바꿔서<br><span style='font-family:{MONO}'>menus</span>에 객체가 들어갔어요.<br>고칠 곳은 둘 중 하나예요.") + '</div>')
o.append(p(f"position:absolute;left:96px;top:830px;width:640px;font-family:{MONO};font-size:24px;line-height:1.6;color:{INK}", light("setMenus(data.menus);") + f'<br><span style="font-family:{SANS};font-size:22px;color:{SUB}">또는 서버 답을 배열로 되돌리기</span>', fade(4)))
W("n2", o, "목록에서 menus.json 줄을 누르면 오른쪽에 그 요청의 자세한 내용이 열려요. Headers 칸에는 요청한 주소, 방법(GET), 상태 번호가 있어요. 200 OK니까 서버는 문제없이 답했어요. Response 칸을 누르면 서버가 보낸 글자가 그대로 보여요. 첫 장의 하얀 화면 원인이 여기 있었어요. 92에서 정한 답은 대괄호로 시작하는 배열인데, 서버 쪽에서 menus라는 이름으로 한 번 감싼 객체로 바꿔 버렸어요. 그래서 menus state에 객체가 들어갔고 filter가 없다는 오류가 났어요. 고칠 곳은 둘 중 하나예요. 앱에서 data.menus를 꺼내 담거나, 서버 답을 배열로 되돌려요. 어느 쪽이 맞는지는 서버를 만드는 사람과 정해요." + PANEL + " Response 글자는 그때 받은 답의 앞 9줄이에요.")

o = [sec("n3")] + head(P3, "상태 번호 하나로 어디를 볼지 갈라요", NET)
SC_ = [("ok", 200, "서버가 답했어요", "답의 내용: Response 칸", "ok"), ("e404", 404, "그 주소에 파일이 없어요", "fetch 주소의 철자, 서버 폴더", "e404"),
       ("ok_down", 502, "Vite가 뒤의 서버(8000)에 못 닿았어요", "파이썬 서버가 켜져 있는지", "ok_down")]
o.append(f'<div style="position:absolute;left:96px;top:200px;width:1728px;height:50px;display:flex;flex-direction:row;align-items:center;border-bottom:3px solid {INK}">'
         + p(f"width:640px;font-size:24px;font-weight:700;color:{SUB}", "Network 줄 (실제)") + p(f"width:500px;font-size:24px;font-weight:700;color:{SUB}", "뜻")
         + p(f"font-size:24px;font-weight:700;color:{SUB}", "다음에 볼 곳") + '</div>')
for k, (shot, code_, mean, nxt, _) in enumerate(SC_):
    r = net_rows(shot)[0]
    y = 266 + k * 170
    col = "#188038" if code_ < 400 else "#C5221F"
    strip_ = (f'<div style="width:600px;flex:none;height:64px;border-radius:10px;background:#FFFFFF;border:2px solid #DADCE0;display:flex;flex-direction:row;align-items:center;gap:0;font-family:{MONO};font-size:23px">'
              + p(f"width:200px;flex:none;padding-left:18px;box-sizing:border-box;font-family:{MONO};font-size:23px;white-space:nowrap;color:{'#C5221F' if code_ >= 400 else '#1F1F1F'}", e(r["url"].split("/")[-1]))
              + p(f"width:290px;flex:none;font-family:{MONO};font-size:23px;color:{col};font-weight:700;white-space:nowrap", f'{r["status"]} {e(r["statusText"])}')
              + p(f"font-family:{MONO};font-size:23px;color:#5F6368;white-space:nowrap", f'{r["ms"]} ms') + '</div>')
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:150px;display:flex;flex-direction:row;align-items:center;border-bottom:2px solid {LINE}">'
             + strip_ + '<div style="width:40px;flex:none"></div>'
             + p(f"width:500px;flex:none;font-size:28px;font-weight:700;line-height:1.4;color:{col};word-break:keep-all;padding-right:20px;box-sizing:border-box", e(mean))
             + p(f"flex:1;font-size:26px;line-height:1.4;color:{INK};word-break:keep-all", e(nxt)) + '</div>')
o.append(f'<div{rise(4)} style="position:absolute;left:96px;top:{266 + 3 * 170 + 10}px;width:1728px;height:110px;display:flex;flex-direction:row;align-items:center;border-bottom:2px solid {LINE}">'
         + p(f"width:600px;flex:none;font-size:28px;font-weight:700;color:{GRAY};padding-left:18px;box-sizing:border-box", "500번대 (500, 503 …)") + '<div style="width:40px;flex:none"></div>'
         + p(f"width:500px;flex:none;font-size:28px;font-weight:700;color:{GRAY}", "서버 코드 안에서 오류가 났어요") + p(f"flex:1;font-size:26px;color:{GRAY}", "서버 쪽 로그 (백엔드 수업에서 다뤄요)") + '</div>')
W("n3", o, "Network의 상태 번호 하나만 봐도 고칠 곳이 갈려요. 200은 서버가 잘 답했다는 뜻이라, 문제가 있다면 답의 내용이나 내 코드에 있어요. 404는 그 주소에 파일이 없다는 뜻이에요. 표의 줄은 fetch 주소를 menu.json으로 잘못 적었을 때예요. 파이썬 서버는 File not found라는 글을 붙여 보내요. 502는 우리 앱처럼 Vite proxy를 쓸 때, Vite가 뒤에 있는 8000번 서버에 닿지 못했다는 뜻이에요. 파이썬 서버를 끄고 열면 이렇게 나와요. 500번대는 서버 코드 안에서 오류가 났다는 뜻이고 서버 쪽 기록을 봐야 해서 백엔드 수업에서 다뤄요. 위의 세 줄은 실제로 실행해서 받은 번호와 글, 시간이에요." + PANEL)

o = [sec("n4")] + head(P3, "느린 서버는 Throttling으로 흉내 내서 미리 확인해요", NET)
SLN = net_rows("ok_slow")
menu_ = "".join(p(f"padding:8px 18px;font-family:{SANS};font-size:20px;color:{'#174EA6' if t == '3G' else '#3C4043'};background:{'#D2E3FC' if t == '3G' else '#FFFFFF'};white-space:nowrap", t)
                for t in ("No throttling", "Fast 4G", "Slow 4G", "3G", "Offline"))
inner = netpanel(SLN, 1000, filt="Fetch/XHR", throttle="3G", fs=24)
o.append(devtools(96, 196, 1000, 420, "Network", inner))
o.append(f'<div{rise(1)} style="position:absolute;left:{96 + 236}px;top:{196 + 49 + 44}px;width:170px;padding:8px 0;border-radius:8px;background:#FFFFFF;box-shadow:0 6px 18px rgba(0,0,0,.22)">{menu_}</div>')
o.append(box(2, 96 + 1000 * 0.73 + 4, 196 + 49 + 46 + 42 + 36 + 2, 1000 * 0.13 + 4, 24 * 4 - 4, NET, 4, 8))
o.append(tag(96 + 1000 + 24, 196 + 49 + 46 + 42 + 36 + 48, "2초씩 걸렸어요", NET, 2, 26))
be = Browser(96, 660, 460, "ok_slow-early", h_css=250, y0=170)
o.append(be.html())
o.append(p(f"position:absolute;left:96px;top:{660 + be.h + 14}px;font-size:24px;font-weight:700;color:{OR}", "0.9초: 93의 loading 화면", fade(3)))
bl_ = Browser(636, 660, 460, "ok_slow", h_css=250, y0=170)
o.append(bl_.html(), ) if False else o.append(bl_.html())
o.append(p(f"position:absolute;left:636px;top:{660 + bl_.h + 14}px;font-size:24px;font-weight:700;color:{GR}", "2초 뒤: 카드가 나와요", fade(3)))
o.append(f'<div{rise(4)} style="position:absolute;left:1180px;top:660px;width:644px;box-sizing:border-box;padding:26px 30px;border-left:8px solid {NET};background:#FFFFFF;border-radius:0 16px 16px 0">'
         + p(f"font-size:26px;line-height:1.6;color:{INK}", "같은 줄의 두 칸도 같이 써요<br><b>Preserve log</b>: 새로고침해도 목록 남기기<br><b>Disable cache</b>: 저장해 둔 답 쓰지 않기<br>다 보면 No throttling으로 꼭 되돌려요") + '</div>')
W("n4", o, "내 컴퓨터의 서버는 너무 빨라서 93에서 만든 loading 화면을 보기 어려워요. Network 탭 위쪽의 No throttling을 눌러 느린 속도를 고르면 브라우저가 일부러 천천히 받아요. 이렇게 2초씩 늦추니 처음 0.9초에는 메뉴를 불러오는 중이에요가 보이고, 2초 뒤 카드가 나왔어요. Time 칸에도 2초씩 걸렸다고 적혀요. 같은 줄의 Preserve log는 새로고침해도 목록을 지우지 않고, Disable cache는 브라우저가 저장해 둔 답을 쓰지 않게 해요. 다 보고 나면 No throttling으로 꼭 되돌려요. 안 그러면 계속 느린 채로 개발하게 돼요. 이 화면은 개발자 도구 프로토콜로 요청마다 2초를 늦춰서 찍었어요. 메뉴의 이름은 Chrome 버전마다 조금 달라요." + SHOT + PANEL)

# ---------- React Developer Tools ----------
FB = SH["ok"]["fiber"]
TREE = [(f["depth"], f["name"], f["key"]) for f in FB]
SEL_CARD = next(k for k, f in enumerate(FB) if f["name"] == "MenuCard" and f["key"] == "2")


def pv(v):
    if isinstance(v, str):
        return ('ƒ ' + v[2:] + '() {}', "#C3A6FF") if v.startswith("ƒ ") else (f'"{v}"', "#98C379")
    if isinstance(v, bool):
        return ("true" if v else "false", "#D19A66")
    if v is None:
        return ("null", "#D19A66")
    if isinstance(v, list):
        return ("[" + ", ".join("{…}" for _ in v) + "]", "#E6E6E6")
    return (str(v), "#D19A66")


o = [sec("d1")] + head(P3, "React Developer Tools를 깔면 F12에 ⚛ Components 탭이 생겨요", RDT)
ci, chi = con(96, 196, 760, [("info", ["Download the React DevTools for a better development experience: https://react.dev/link/react-devtools"], "")], fs=21, h=156)
o.append(ci)
o.append(p(f"position:absolute;left:96px;top:{196 + chi + 16}px;width:760px;font-size:24px;color:{SUB}", "개발 서버를 켜면 Console에 늘 나오던 이 줄이 설치 안내예요"))
STEPS_ = ["Chrome 웹 스토어에서 React Developer Tools 설치 (만든 곳 Meta)", "앱을 열고 F12", "⚛ Components 탭에서 컴포넌트를 눌러요"]
for k, t in enumerate(STEPS_):
    y = 196 + chi + 100 + k * 110
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:96px;top:{y}px;width:760px;height:90px;display:flex;flex-direction:row;align-items:center;gap:22px;border-bottom:2px solid {LINE}">'
             + p(f"width:44px;flex:none;font-size:40px;font-weight:900;color:{RDT}", str(k + 1)) + p(f"flex:1;font-size:27px;line-height:1.35;color:{INK};word-break:keep-all", e(t)) + '</div>')
card = FB[SEL_CARD]
props = [(k_, *pv(v)) for k_, v in card["props"].items()]
o.append(rdt(940, 196, 884, 560, TREE, SEL_CARD, props, rendered=["MenuList", "App"], attrs=rise(3), tid="d1-rdt"))
o.append(box(4, 940 + 884 * 0.46 + 22, 196 + 49 + 18 + 26 + 14 + 26 + 22, 884 * 0.54 - 44, 4 * 22 * 1.45 + 30, RDT, 4, 8))
o.append(p(f"position:absolute;left:940px;top:790px;width:884px;font-size:27px;font-weight:700;line-height:1.45;color:{INK}", "왼쪽은 컴포넌트 나무, 오른쪽은 고른 컴포넌트가 받은 props예요. 86에서 넘긴 값이 그대로 보여요", fade(4)))
o.append(why("화면에 안 보이는 props와 state를 console.log 없이 바로 봐요", 4))
W("d1", o, "React Developer Tools는 컴포넌트마다 받은 props와 가진 state를 보여 주는 브라우저 확장 프로그램이에요. 개발 서버를 켜면 Console에 늘 나오던 Download the React DevTools 줄이 바로 이 확장을 깔라는 안내였어요. Chrome 웹 스토어에서 React Developer Tools를 찾아 설치해요. 만든 곳이 Meta인지 확인해요. 설치한 뒤 앱을 열고 F12를 누르면 Components 탭이 생겨요. 왼쪽은 App 아래 Header, MenuList, MenuCard 네 장, Footer로 이어지는 컴포넌트 나무예요. 라떼 카드를 누르면 오른쪽에 86에서 넘긴 name, price, soldOut, onAdd가 그대로 보여요. Firefox와 Edge용도 있어요." + PANEL + " 나무와 props는 React가 들고 있는 실제 값을 읽어서 react.dev에 실린 확장 화면 모양으로 그렸어요.")

SEL_LIST = next(k for k, f in enumerate(FB) if f["name"] == "MenuList")
ml = FB[SEL_LIST]
HOOK_NAMES = ["menus", "keyword", "loading", "error", "tryCount"]
hooks = [("State", *pv(v)) for v in ml["hooks"]]
o = [sec("d2")] + head(P3, "state도 보여요. 위에서부터 useState를 적은 순서예요", RDT)
RW, RH = 820, 560
o.append(rdt(96, 196, RW, RH, TREE, SEL_LIST, [(k_, *pv(v)) for k_, v in ml["props"].items()], hooks=hooks, rendered=["App"], tid="d2-rdt"))
ed2 = ed("ok", a=9, b=14, left=1000, top=196, w=824, fs=22)
o.append(ed2.html())
hy0 = 196 + 49 + 18 + 26 + 6 + 1 + 14 + 22 + 8 + 22 * 1.45 + 14 + 22 + 8   # top of the first hook row
for k in range(5):
    hy = hy0 + k * (22 * 1.45 + 6) + 22 * 0.75
    o.append(link(1 + (k > 0), 96 + RW - 18, hy, ed2.left + 6, ed2.cy(k), RDT, 3))
o.append(p(f"position:absolute;left:1000px;top:{ed2.top + ed2.h + 40}px;width:824px;font-size:27px;line-height:1.5;color:{INK}", "이름 대신 State라고만 나와요.<br>몇 번째 useState인지로 짝을 지어요", fade(2)))
o.append(p(f"position:absolute;left:1000px;top:{ed2.top + ed2.h + 160}px;width:824px;font-size:25px;line-height:1.5;color:{SUB}", "값을 눌러 바꾸면 화면도 바로 바뀌어요.<br>이 값이면 어떻게 될지 시험해 볼 때 써요", fade(3)))
W("d2", o, "Components 탭에서 MenuList를 누르면 hooks 아래에 state가 차례로 보여요. 이름은 나오지 않고 State라고만 적혀요. 그래서 코드에서 useState를 적은 순서로 짝을 지어요. 첫째가 menus로 카드 네 개의 배열, 둘째가 검색어 keyword로 빈 글자, 셋째가 loading으로 false, 넷째가 error로 null, 다섯째가 tryCount로 0이에요. 지금 화면이 정상이라 값도 정상이에요. 화면이 이상할 때 여기서 값이 예상과 다른 칸을 찾으면 고칠 곳이 좁혀져요. 값을 눌러 직접 바꿀 수도 있어서, 이 값이면 화면이 어떻게 될지 시험해 볼 때 써요. 실제 패널에는 State 사이에 useEffect를 뜻하는 Effect 줄도 같이 나와요." + PANEL + PRET)

o = [sec("d3")] + head(P3, "중단점을 걸면 그 줄에서 멈추고 그때의 값을 다 보여 줘요", SRC)
DL = L("debug")
i_dbg = next(k for k, l in enumerate(DL) if "debugger" in l)
PZ = SH["debug"]["paused"]
code_rows = ""
SFS = 22
for k in range(i_dbg - 6, i_dbg + 4):
    on = k == i_dbg
    code_rows += (f'<div style="height:{SFS * 1.6:.0f}px;display:flex;flex-direction:row;align-items:center;background:{"#E8F0FE" if on else "transparent"}">'
                  + p(f"width:62px;flex:none;text-align:right;padding-right:12px;box-sizing:border-box;font-family:{MONO};font-size:{SFS - 3}px;color:{'#FFFFFF' if on else '#9AA0A6'};{'background:#1A73E8;border-radius:0 6px 6px 0' if on else ''}", str(k + 1))
                  + p(f"padding-left:16px;font-family:{MONO};font-size:{SFS}px;white-space:pre;color:{INK}", light(DL[k]) if DL[k] else "&#160;") + '</div>')
SW_ = 1100
scope = PZ["scope"]
blk = next(s for s in scope if s["type"] == "block")
scope_html = (p(f"font-family:{SANS};font-size:19px;font-weight:700;color:#3C4043;margin:4px 0 8px 0", "Scope")
              + p(f"font-family:{SANS};font-size:19px;color:#5F6368;margin:4px 0", "▾ Block") + "".join(
    f'<div style="display:flex;flex-direction:row;padding:4px 0 4px 22px">' + p(f"font-family:{MONO};font-size:22px;color:#881391", e(v["name"]) + ":&#160;") + p(f"font-family:{MONO};font-size:22px;color:#1F1F1F", e(v["value"])) + '</div>'
    for v in sorted(blk["vars"], key=lambda v: v["name"] != "res")) + p(f"font-family:{SANS};font-size:19px;color:#5F6368;margin:8px 0 4px 0", "▸ Local") + p(f"font-family:{SANS};font-size:19px;color:#5F6368;margin:4px 0", "▸ Closure"))
btns = "".join(f'<div style="display:flex;flex-direction:row;align-items:center;gap:8px;padding:6px 12px;border-radius:8px;background:#F1F3F4">' + p(f"font-size:20px;color:#1A73E8", g) + p(f"font-family:{SANS};font-size:17px;color:#3C4043;white-space:nowrap", t) + '</div>'
               for g, t in (("▶", "Resume F8"), ("↷", "Step over F10")))
side = (f'<div style="position:absolute;left:{SW_ * 0.62:.0f}px;top:0;width:{SW_ * 0.38:.0f}px;height:100%;border-left:1px solid #DADCE0;padding:16px 18px;box-sizing:border-box">'
        f'<div style="display:flex;flex-direction:row;gap:10px;margin-bottom:16px">{btns}</div>{scope_html}</div>')
tabf = p(f"height:40px;line-height:40px;padding-left:18px;font-family:{SANS};font-size:18px;color:#3C4043;border-bottom:1px solid #DADCE0", "MenuList.tsx ×")
src_inner = f'<div style="position:absolute;left:0;top:0;width:{SW_ * 0.62:.0f}px;height:100%;overflow:hidden">{tabf}<div style="padding-top:8px">{code_rows}</div></div>' + side
o.append(devtools(96, 196, SW_, 470, "Sources", src_inner, tid="d3-src"))
yl = 196 + 49 + 40 + 8 + 6 * SFS * 1.6
o.append(spot(1, 96, yl - 2, SW_ * 0.62, SFS * 1.6 + 4, pad=4, dim=0.4))
o.append(spot(2, 96 + SW_ * 0.62 + 8, 196 + 49 + 70, SW_ * 0.38 - 16, 190, pad=6, dim=0.4))
o.append(spot_off(3))
o.append(tag(96 + 340, yl + SFS * 0.8, "여기서 멈췄어요", SRC, 1, 24))
o.append(p(f"position:absolute;left:1250px;top:196px;width:574px;font-size:30px;font-weight:900;color:{SRC}", "거는 법 두 가지", fade(3)))
for k, (t, d_) in enumerate([("줄 번호 누르기", "Sources에서 MenuList.tsx를 열고 줄 번호를 눌러 파란 표시를 만든 뒤 새로고침"), ("debugger; 한 줄", "코드에 적고 저장. F12가 열려 있을 때만 멈춰요. 다 보면 꼭 지워요")]):
    o.append(f'<div{rise(3)}{DELAY(k * 100)} style="position:absolute;left:1250px;top:{256 + k * 200}px;width:574px;height:180px;box-sizing:border-box;padding:22px 26px;border-radius:16px;background:#FFFFFF;border:2px solid {LINE}">'
             + p(f"font-size:28px;font-weight:700;color:{INK}", e(t)) + p(f"margin-top:10px;font-size:23px;line-height:1.5;color:{SUB};word-break:keep-all", e(d_)) + '</div>')
o.append(p(f"position:absolute;left:96px;top:700px;width:1100px;font-size:27px;line-height:1.55;color:{INK}", f"서버 답을 받은 직후에 멈추니 <span style='font-family:{MONO};color:#881391'>res</span>는 Response, <span style='font-family:{MONO};color:#881391'>data</span>는 4개짜리 배열이에요. 마우스를 변수에 올려도 값이 보여요", fade(2)))
o.append(p(f"position:absolute;left:96px;top:820px;width:1100px;font-size:25px;line-height:1.5;color:{SUB}", "멈춘 동안 화면은 그대로 서 있어요. ▶ Resume을 누르면 이어서 돌아요", fade(3)))
o.append(why("console.log를 여러 번 넣었다 지우지 않고, 멈춘 자리의 값을 한 번에 봐요", 4))
W("d3", o, "중단점은 코드가 그 줄에 오면 멈추게 하는 표시예요. 멈춘 동안 그 자리의 변수 값을 모두 볼 수 있어요. 걸어 보는 쉬운 방법은 코드에 debugger 한 줄을 적는 거예요. 서버 답을 받은 바로 다음 줄에 적고 F12를 연 채 새로고침하면 그 줄이 파랗게 칠해지며 멈춰요. 오른쪽 Scope 칸에 res는 Response, data는 4개짜리 배열이라고 나와요. Sources에서 파일을 열어 줄 번호를 눌러도 같은 표시가 생겨요. Resume은 F8로 이어서 돌리고, Step over는 F10으로 한 줄만 넘겨요. debugger 줄은 다 본 뒤 꼭 지워요. F12가 닫혀 있으면 멈추지 않아요." + PANEL + " 멈춘 줄과 Scope의 값은 실제로 debugger 줄에서 멈췄을 때 받은 값이에요.")
