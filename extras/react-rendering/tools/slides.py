# Slides of the rendering deck, cover to part 4. Run through gen.py, which defines the helpers.
P1, P2, P3, P4, P5, P6, P7, P8 = ("1. 왜 필요한가", "2. 렌더는 함수를 다시 부르는 일", "3. 비교하고 바뀐 곳만 반영", "4. 누가 다시 렌더링되나",
                                  "5. useEffect의 시간표", "6. React DevTools로 보기", "7. 오류와 함정", "8. 실제 상황")
CYC = [("① 계기", "set 함수가 불려요", STC), ("② 렌더", "컴포넌트 함수를\n다시 불러요", RND), ("③ 비교", "지난 JSX와\n견줘요", CMP),
       ("④ 반영", "바뀐 DOM만\n고쳐요", DOMC), ("⑤ effect", "그린 다음에\n할 일", FX)]


def cycle_row(x, y, bw, bh, gap, items, order0=None, fs=34, subfs=24, back=True, back_label="다음 클릭, 서버의 답", back_order=None, ids=None, step=1):
    out = []
    for k, (t, s, c) in enumerate(items):
        bx = x + k * (bw + gap)
        od = (order0 + k * step) if order0 else None
        out.append(nbox(bx, y, bw, bh, t, c, s.replace("\n", "<br>") if s else None, od, fs=fs, mono=False, subfs=subfs,
                        tid=(ids[k] if ids else None)))
        if k:
            out.append(arrow(bx - gap + 10, y + bh / 2, bx - 12, y + bh / 2, GRAY, od, 5, 16))
    if back:
        x1, x2, yb = x + (len(items) - 1) * (bw + gap) + bw / 2, x + bw / 2, y + bh + 70
        od = back_order or ((order0 + len(items) * step) if order0 else None)
        at = WIPE(od) if od else ""
        out.append(f'<svg{at} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none">'
                   f'<g fill="none" stroke="{STC}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="12 10">'
                   f'<path d="M{x1:.0f},{y + bh + 8:.0f} L{x1:.0f},{yb - 20:.0f} Q{x1:.0f},{yb:.0f} {x1 - 20:.0f},{yb:.0f} L{x2 + 20:.0f},{yb:.0f} Q{x2:.0f},{yb:.0f} {x2:.0f},{yb - 20:.0f} L{x2:.0f},{y + bh + 14:.0f}"/></g>'
                   f'<path d="M{x2 - 12:.0f},{y + bh + 30:.0f} L{x2:.0f},{y + bh + 10:.0f} L{x2 + 12:.0f},{y + bh + 30:.0f}" fill="none" stroke="{STC}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
        if back_label:
            out.append(label((x1 + x2) / 2, yb, back_label, STC, od, 24, mono=False))
    return out


# =====================================================================================================================
# cover
# =====================================================================================================================
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#7DD3F0;letter-spacing:2px">풀스택 AI/AX 엔지니어 · React 번외 2</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">React는 화면을<br>어떻게 다시 그릴까</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">렌더, 비교, 반영, effect를<br>그림 하나로 이어 봐요</p>']
CX = 1240
for k, (t, s, c) in enumerate([("렌더", "함수를 다시 불러요", "#7FA6F0"), ("비교", "지난 JSX와 견줘요", "#E79A2C"), ("반영", "바뀐 DOM만 고쳐요", "#5BC48A"), ("effect", "그린 다음에 할 일", "#4FC1CB")]):
    y = 170 + k * 190
    cov.append(nbox(CX, y, 520, 130, t, c, s, 2 + k, fs=40, fill="#252C3A", subc="#C9D2E3", mono=False, subfs=24))
    if k:
        cov.append(arrow(CX + 260, y - 54, CX + 260, y - 8, "#8D97AA", 2 + k, 4, 14))
W("cover", cov, "이 번외는 React가 화면을 다시 그리는 원리를 그림 하나로 정리해요. 수업은 props, map, useState, useEffect, fetch까지 빠르게 지나왔어요. 그러다 보니 왜 이렇게 되는지 묻고 넘어갈 시간이 없었어요. 오늘은 버튼을 한 번 눌렀을 때 React 안에서 일어나는 일을 렌더, 비교, 반영, effect 네 단계로 나눠 봐요. 소재는 90에서 93까지 만든 카페 앱이에요. 새로 칠 코드는 거의 없고, 지금까지 쓴 코드에 console.log를 붙여 속을 들여다봐요.")
ORDER.append("toc")

# =====================================================================================================================
# Part 1: why
# =====================================================================================================================
o = [sec("why")] + head(P1, "담기를 한 번 눌렀더니 Console에 렌더가 16줄 찍혀요")
bw = Browser(96, 196, 700, "log_add", h_css=470, tid="why-b")
o.append(bw.html())
btn = dom("log_add")["button"][0]["rect"]
o.append(cursor(1, *[v + 0 for v in bw.pt(btn[0] + btn[2] * 0.75, btn[1] + btn[3] * 0.65)]))
o.append(cursor_off(2))
rows = step_rows("log_add", 0)
h_, ch = console2(900, 196, 924, rows, 23, 64, rise(2))
o.append(ch)
o.append(tag(900, 196 + h_ + 40, f"8줄 × 2 = 16번 실행", RND, 2, 28, lead=False))
cart = [x for x in dom("log_add")["p"] if x["text"].startswith("장바구니")][0]["rect"]
o.append(ring(3, *bw.rect(cart, 4), RED, 6))
o.append(caption(196 + bw.h + 40, "바뀐 건 '장바구니 1잔' 글자 하나예요.<br>그런데 함수는 8개나 다시 돌았어요.<br>화면 전체를 새로 만드는 걸까요?", 3, x=96, w=760, size=28))
W("why", o, "90에서 93까지 만든 카페 앱이에요. 컴포넌트마다 맨 위에 console.log를 한 줄씩 붙였어요. 누가 언제 실행되는지 보려고요. 이제 첫 카드의 담기를 한 번 눌러요. Console에 App, Header, MenuList, 메뉴 카드 네 장, Footer가 찍혀요. 줄 앞의 회색 숫자 2는 같은 줄이 두 번 찍혔다는 Chrome 표시라서, 모두 16번 실행됐어요. 그런데 화면에서 바뀐 건 장바구니 0잔이 1잔이 된 글자 하나예요. 담기 한 번에 화면 전체를 지우고 새로 만드는 걸까요? 그러면 느리지 않을까요? 오늘은 이 질문에 답할 그림을 만들어요." + SHOT + CONS)

o = [sec("why2")] + head(P1, "지금까지 만난 수수께끼 넷이 같은 그림으로 풀려요")
RIDDLES = [("88", "let으로 센 숫자는 화면에 안 올라가요", "let qty = 0;  qty = qty + 1;", "2파트"),
           ("88 · 90", "set 바로 다음 줄은 아직 옛값이에요", "setCount(count + 1);  console.log(count);", "2파트"),
           ("86 · 88", "Console 줄이 두 번씩 찍혀요", "MenuCard 렌더 아메리카노   ②", "4파트"),
           ("93", "try로 감쌌는데 catch가 안 불려요", "try { loadMenus(); } catch (err) { … }", "5파트")]
for k, (ch_, q, code, part) in enumerate(RIDDLES):
    y = 220 + k * 172
    o.append(f'<div{rise(1 + k)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:148px;display:flex;flex-direction:row;align-items:center;gap:30px;border-bottom:2px solid {LINE}">'
             + p(f"width:64px;flex:none;font-size:64px;font-weight:900;color:{RND}", str(k + 1))
             + '<div style="flex:1;display:flex;flex-direction:column;gap:10px">'
             + p(f"font-size:36px;font-weight:700;color:{INK}", e(q))
             + p(f"font-family:{MONO};font-size:24px;color:{SUB};white-space:pre", e(code)) + '</div>'
             + p(f"flex:none;font-size:24px;color:{GRAY}", f"{ch_} 챕터")
             + p(f"flex:none;width:130px;text-align:center;padding:8px 0;border-radius:12px;background:#EAF0FB;font-size:26px;font-weight:700;color:{RND}", part) + '</div>')
o.append(caption(930, "넷 다 '렌더가 언제, 어떻게 도는가'를 알면 설명이 돼요", 5, color=RND))
W("why2", o, "수업에서 이런 일을 겪었어요. 88에서 let으로 잔 수를 세었더니 Console 숫자는 늘어도 카드는 0잔 그대로였어요. set을 부른 바로 다음 줄에서 값을 찍으면 옛값이 나왔어요. 86부터 Console 줄이 두 번씩 찍혔어요. 93에서는 try로 감쌌는데 catch가 불리지 않았어요. 그때마다 이렇게 쓰면 된다고 고치는 법만 배웠어요. 넷 다 렌더가 언제 어떻게 도는지를 알면 왜 그런지 설명돼요. 오른쪽에 적은 파트에서 하나씩 풀어요.")

o = [sec("big")] + head(P1, "버튼 하나를 누르면 React 안에서 다섯 단계가 돌아요")
BW_, BH_, GAP_ = 300, 190, 57
X0_ = (1920 - (5 * BW_ + 4 * GAP_)) // 2
o += cycle_row(X0_, 300, BW_, BH_, GAP_, CYC, 1, 38, 25, back_order=6)
for k, part in enumerate(["2파트", "2파트", "3파트", "3파트", "5파트"]):
    o.append(label(X0_ + k * (BW_ + GAP_) + BW_ / 2, 270, part, GRAY, 1 + k, 22, mono=False))
o.append(caption(700, "②에서 함수가 8개 다시 돌아도, ④에서 DOM은 바뀐 한 곳만 고쳐요.<br>그래서 렌더가 많아 보여도 화면 전체를 새로 만들지는 않아요.", 7, x=X0_, w=1500))
o.append(caption(860, "누가 다시 렌더링되는지는 4파트, DevTools로 직접 보는 법은 6파트예요.", 7, color=SUB, x=X0_, w=1500, size=26))
W("big", o, "오늘 계속 쓸 그림이에요. 첫째 계기예요. 버튼을 눌러서 set 함수가 불리면 React가 다시 그릴 준비를 해요. 둘째 렌더예요. React가 컴포넌트 함수를 처음부터 다시 불러서 JSX를 돌려받아요. 셋째 비교예요. 새 JSX를 지난번 JSX와 견줘 봐요. 넷째 반영이에요. 달라진 곳만 실제 DOM에 고쳐 써요. 다섯째 effect예요. 브라우저가 화면을 그린 다음에 useEffect에 맡겨 둔 일을 해요. 그리고 다음 클릭이나 서버의 답이 다시 set을 부르면 같은 바퀴가 또 돌아요. 앞 장의 16줄은 둘째 단계에서 찍힌 거예요. 넷째 단계에서 실제로 바뀐 건 글자 하나예요.")

# =====================================================================================================================
# Part 2: a render is a function call
# =====================================================================================================================
o = [sec("r1")] + head(P2, "누를 때마다 App 함수가 처음부터 다시 돌아요")
e1 = ed("counter", left=96, top=196, w=1060, fs=24, a=0, b=19)
o.append(e1.html())
i_l = e1.find("console.log")
o.append(e1.lsp(1, i_l))
o.append(tag(e1.end(i_l) + 20, e1.cy(i_l), "함수가 돌 때마다 찍혀요", RND, 1, 24))
i_c = e1.find("onClick")
o.append(e1.lsp(2, i_c))
o.append(lspot_off(3))
h_, c_ = console2(1240, 196, 584, logs("counter_3"), 24, 64, rise(2))
o.append(c_)
bc = Browser(1240, 196 + h_ + 40, 584, "counter_3", h_css=200, y0=28)
o.append(bc.html().replace('<div style="position:absolute;left:1240px', '<div' + rise(2) + ' style="position:absolute;left:1240px', 1))
o.append(sat_label(1240, bc.top + bc.h + 14, "한 잔 더를 세 번 누른 뒤", GRAY, fade(2), 22))
o.append(caption(196 + e1.h + 36, "App 렌더 0, 1, 2, 3: 함수가 네 번 불렸고, 그때마다 count가 달랐어요", 3, color=RND, w=1100))
W("r1", o, "가장 작은 예제로 시작해요. App 하나에 count state와 버튼 하나만 있어요. 함수 맨 위에 console.log를 붙였어요. 페이지를 열면 App 렌더 0이 찍혀요. 한 잔 더를 누르면 App 렌더 1, 또 누르면 2, 3이 찍혀요. 버튼을 누를 때마다 React가 App 함수를 처음부터 다시 불렀다는 뜻이에요. React에서는 이걸 렌더링, 줄여서 렌더라고 불러요. 줄마다 2가 붙은 건 개발 중에만 두 번씩 부르기 때문인데, 4파트에서 봐요." + SHOT + CONS + PRET)

o = [sec("r2")] + head(P2, "렌더 한 번은 사진 한 장: 그때의 state로 화면 설계도를 만들어요")
o.append(p(f"position:absolute;left:96px;top:200px;font-family:{MONO};font-size:44px;font-weight:700;color:{INK}", f'화면 = <span style="color:{RND}">App</span>(<span style="color:{STC}">state</span>)'))
FR = [("처음 열었을 때", 0, "counter_0"), ("한 번 누른 뒤", 1, "counter_1"), ("세 번 누른 뒤", 3, "counter_3")]
FW, FX0, FG = 530, 96, 69
for k, (t, v, shot) in enumerate(FR):
    x = FX0 + k * (FW + FG)
    od = 1 + k
    o.append(p(f"position:absolute;left:{x}px;top:300px;font-size:28px;font-weight:700;color:{SUB}", e(t), rise(od)))
    o.append(chip(x, 352, f"count: {v}", STC, rise(od), 28))
    o.append(arrow(x + 70, 420, x + 70, 456, GRAY, od, 4, 14))
    o.append(nbox(x, 466, FW, 84, "App()", RND, None, od, fs=32))
    o.append(arrow(x + 70, 560, x + 70, 596, GRAY, od, 4, 14))
    hh, mb = mono_block(x, 606, FW, [f"<p>아메리카노 {v}잔</p>"], 26, rise(od))
    o.append(mb)
    bb = Browser(x, 606 + hh + 30, FW, shot, h_css=110, y0=88 if shot != "counter_0" else 88)
    o.append(bb.html().replace(f'<div style="position:absolute;left:{x}px', '<div' + rise(od) + f' style="position:absolute;left:{x}px', 1))
    if k:
        o.append(arrow(x - FG + 12, 392, x - 12, 392, STC, od, 4, 14))
o.append(tag(1340, 222, "같은 state면 언제 불러도 같은 화면", RND, 4, 28, lead=False))
W("r2", o, "렌더 한 번을 사진 한 장이라고 생각해요. React는 그 순간의 state를 함수에 넣고 불러요. 함수는 그 값으로 JSX, 즉 화면 설계도를 만들어 돌려줘요. 처음 열면 count가 0이라 아메리카노 0잔이라는 설계도가 나와요. 한 번 누르면 count가 1인 새 사진을 찍어요. 그래서 화면은 state를 넣으면 나오는 함수의 결과라고 적어요. 같은 state를 넣으면 언제 불러도 같은 화면이 나와야 해요. 이 약속이 오늘 나오는 모든 규칙의 바탕이에요." + SHOT)

o = [sec("r3")] + head(P2, "함수 안의 let은 렌더마다 새로 태어나고, state는 React가 맡아 둬요")
e3 = ed("letvar", left=96, top=196, w=1000, fs=22, a=0, b=13)
o.append(e3.html())
i_s = e3.find("useState(0)")
o.append(e3.tint(1, i_s, 1, STC, 0.25))
o.append(tag(e3.end(i_s) + 18, e3.cy(i_s), "React가 서랍에 맡아요", STC, 1, 24))
i_v = e3.find("let clicks")
o.append(e3.tint(2, i_v, 1, OR, 0.28))
o.append(tag(e3.end(i_v) + 18, e3.cy(i_v), "부를 때마다 0부터", OR, 2, 24))
rows = logs("let_count")
h_, c_ = console2(1180, 196, 644, rows, 22, 60, rise(3), hl={len(rows) - 1: OR})
o.append(c_)
bl = Browser(1180, 196 + h_ + 36, 644, "let_count", h_css=190, y0=56)
o.append(bl.html().replace('<div style="position:absolute;left:1180px', '<div' + rise(4) + ' style="position:absolute;left:1180px', 1))
o.append(sat_label(1180, bl.top + bl.h + 12, "clicks + 1 세 번, 그다음 count + 1 한 번", GRAY, fade(4), 22))
o.append(caption(196 + e3.h + 40, "clicks를 3까지 올려도 렌더가 없어서 화면은 0이에요.<br>count를 올리면 렌더가 돌고, 그때 let clicks = 0이 다시 실행돼요.", 4, w=1000, size=28))
W("r3", o, "88에서 let으로 잔 수를 세다 막혔던 장면을 다시 봐요. count는 state이고 clicks는 그냥 let 변수예요. clicks + 1을 세 번 누르면 Console에는 1, 2, 3이 찍혀요. 하지만 화면은 0 그대로예요. 변수를 바꾸는 건 React에 다시 그려 달라고 말하는 게 아니라서 렌더가 일어나지 않아요. 이번엔 count + 1을 눌러요. set이 불렸으니 렌더가 돌아요. 함수를 처음부터 다시 부르니까 let clicks = 0 줄도 다시 실행돼서 clicks는 0으로 돌아가요. state는 React가 함수 밖의 서랍에 맡아 두었다가, 다음에 부를 때 useState 자리에 꺼내 줘요. 그래서 함수가 다시 돌아도 값이 남아요." + SHOT + CONS + PRET)

o = [sec("r4")] + head(P2, "set은 지금 값을 바꾸지 않고, 다음 렌더를 부탁해요")
e4 = ed("snap", left=96, top=196, w=1060, fs=24, a=0, b=13)
o.append(e4.html())
i_set = e4.find("setCount(count + 1)")
for k in range(3):
    o.append(e4.tint(1, i_set + k, 1, STC, 0.22))
o.append(tag(e4.end(i_set + 1) + 22, e4.cy(i_set + 1), "셋 다 0 + 1 = 1을 부탁", STC, 1, 24))
i_lg = e4.find("set 세 번 뒤")
o.append(e4.boxw(2, i_lg, "count", RED))
o.append(tag(e4.end(i_lg) + 22, e4.cy(i_lg), "이 렌더의 사진: 0", RED, 2, 24))
h_, c_ = console2(1240, 196, 584, logs("snap_1"), 23, 62, rise(2), hl={1: RED})
o.append(c_)
bs = Browser(1240, 196 + h_ + 36, 584, "snap_1", h_css=150, y0=48)
o.append(bs.html().replace('<div style="position:absolute;left:1240px', '<div' + rise(3) + ' style="position:absolute;left:1240px', 1))
o.append(sat_label(1240, bs.top + bs.h + 12, "세 잔 더를 한 번 누른 뒤", GRAY, fade(3), 22))
o.append(caption(196 + e4.h + 40, "count는 이번 렌더가 찍힌 순간의 값으로 정해져 있어요.<br>바뀐 값은 다음 렌더의 함수가 받아요.<br>88의 setQty((prev) => prev + 1)이 그래서 필요했어요.", 3, w=1060, size=28))
W("r4", o, "88과 90에서 set 바로 다음 줄의 값이 한 박자 늦었던 일이에요. 버튼 하나에 setCount(count + 1)을 세 번 적었어요. 눌러 보면 3잔이 아니라 1잔이 돼요. 그리고 Console에는 set 세 번 뒤 count 0이 찍혀요. 이 렌더에서 count는 사진처럼 0으로 정해져 있어요. 그래서 세 줄 모두 0 더하기 1, 즉 1로 해 달라고 부탁해요. set은 지금 값을 바꾸는 명령이 아니라 다음 렌더에서 이 값을 써 달라는 부탁이에요. 부탁을 다 모은 뒤에 렌더가 한 번 돌고, 그 렌더의 함수가 count 1을 받아요. 앞 값에 더하고 싶을 때 88에서 prev를 받는 함수를 넘긴 까닭이 이거예요." + SHOT + CONS + PRET)

o = [sec("r5")] + head(P2, "JSX는 화면이 아니라 화면을 적은 객체예요")
e5 = ed("jsx", left=96, top=196, w=1000, fs=26)
o.append(e5.html())
i_t = e5.find("const title")
o.append(e5.lsp(1, i_t))
o.append(lspot_off(2))
obj = SH["jsx_obj"]["console"][3]["obj"]
CL = [("▼ {$$typeof: Symbol(react.transitional.element), type: 'h2', …}", "#1F1F1F", 0),
      ("type: \"h2\"", "#881391", 1), ("key: null", "#881391", 1), ("▼ props:", "#881391", 1),
      (f"className: \"{obj['props']['className']}\"", "#881391", 2), (f"children: \"{obj['props']['children']}\"", "#881391", 2),
      ("_owner: FiberNode {…}", "#881391", 1)]
rowsh = "".join(f'<div style="height:46px;display:flex;align-items:center;padding-left:{22 + ind * 30}px;border-bottom:1px solid #F1F3F4">'
                + p(f"font-family:{MONO};font-size:22px;color:{c};white-space:nowrap", e(t)) + '</div>' for t, c, ind in CL)
CY = 196 + e5.h + 40
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:{CY}px;width:1000px;height:{48 + 46 * len(CL)}px;background:#FFFFFF;border-radius:12px;overflow:hidden;box-shadow:0 2px 0 #D9D6CE, 0 18px 40px rgba(29,35,48,0.12)">'
         f'<div style="height:48px;background:#F1F3F4;border-bottom:1px solid #DADCE0;display:flex;flex-direction:row;gap:26px;padding:0 22px">'
         + "".join(p(f"font-family:{SANS};font-size:18px;line-height:46px;color:{'#1A73E8' if t == 'Console' else '#5F6368'};border-bottom:{'3px solid #1A73E8' if t == 'Console' else '3px solid transparent'}", t) for t in ("Elements", "Console", "Sources"))
         + '</div>' + rowsh + '</div>')
# right: the object as a box diagram turning into the DOM
DX = 1200
o.append(nbox(DX, 220, 624, 230, "{ type: \"h2\" }", CMP, "props: className, children: \"라떼\"", 3, fs=34, subfs=24))
o.append(tag(DX, 500, "React가 받는 건 이런 객체예요", CMP, 3, 26, lead=False))
o.append(arrow(DX + 312, 540, DX + 312, 620, GRAY, 4, 5, 18))
o.append(label(DX + 312, 580, "④ 반영", DOMC, 4, 24, mono=False))
o.append(nbox(DX, 640, 624, 150, "<h2>라떼</h2>", DOMC, "브라우저의 실제 DOM", 4, fs=34))
o.append(caption(820, "이런 객체를 이어 붙인 나무를<br>흔히 '가상 DOM'이라고 불러요", 5, x=DX, w=624, size=28, color=CMP))
o.append(why("화면을 바로 고치지 않고 객체로 받아 두니, 지난번 객체와 견줘 볼 수 있어요.", 6))
W("r5", o, "렌더가 돌려주는 JSX는 정확히 무엇일까요. JSX 한 덩어리를 변수에 담고 console.log로 찍어 봤어요. Console에 화면이 아니라 객체가 나와요. type은 h2, props 안에 className과 children 라떼가 들어 있어요. JSX는 이런 객체를 짧게 적는 문법이에요. React는 렌더가 돌려준 객체를 보고 실제 DOM을 만들거나 고쳐요. 컴포넌트 전체의 객체를 이어 붙이면 나무 모양이 되는데, 이걸 흔히 가상 DOM이라고 불러요. 화면을 바로 고치지 않고 객체로 받아 두니까, 다음 렌더에서 지난번 객체와 견줘 볼 수 있어요. 그게 3파트예요. 객체 펼친 모양은 Chrome Console의 표시를 따라 그렸고, 안의 값은 실제로 찍힌 값이에요." + PRET)

# =====================================================================================================================
# Part 3: compare and commit only what changed
# =====================================================================================================================
o = [sec("c1")] + head(P3, "함수는 8개가 다시 돌았지만, DOM은 글자 하나만 바뀌었어요")
bw2 = Browser(96, 196, 640, "log_add", h_css=212, tid="c1-b")
o.append(bw2.html())
o.append(box(3, *bw2.rect(cart, 4), DOMC, 5, 12))
NX = 840
o.append(p(f"position:absolute;left:{NX}px;top:204px;font-size:30px;font-weight:700;color:{RND}", "② 렌더된 함수", fade(1)))
o.append(p(f"position:absolute;left:{NX}px;top:250px;font-size:120px;font-weight:900;line-height:1;color:{RND}", "8개", COUNT(1)))
o.append(p(f"position:absolute;left:{NX + 330}px;top:204px;font-size:30px;font-weight:700;color:{DOMC}", "④ DOM에서 바뀐 곳", fade(2)))
o.append(p(f"position:absolute;left:{NX + 330}px;top:250px;font-size:120px;font-weight:900;line-height:1;color:{DOMC}", "1곳", COUNT(2)))
h_, dl = dom_list(NX, 430, 984, mut_items("log_add", 0), 26, rise(3))
o.append(dl)
# an Elements panel excerpt with the changed text flashing
EL = [(0, '<header>', None), (1, '<h1 class="…">우리 카페 메뉴</h1>', None), (1, '<p class="…">매일 9시부터 21시까지 열어요</p>', None),
      (1, '<p class="…">장바구니 "1" 잔</p>', "1"), (0, '</header>', None), (0, '<section>…</section>', None), (0, '<footer>…</footer>', None)]
ER = []
for ind, t, mark in EL:
    s = e(t)
    if mark:
        s = s.replace('"1"', f'<span{MARK(3)} style="background:#E3D3F7;color:#5A1E9E;padding:0 4px;border-radius:4px">"1"</span>')
    ER.append(f'<div style="height:44px;display:flex;align-items:center;padding-left:{24 + ind * 30}px">' + p(f"font-family:{MONO};font-size:22px;color:#881280;white-space:nowrap", s) + '</div>')
EY = 196 + bw2.h + 40
o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:{EY}px;width:640px;height:{48 + 44 * len(EL) + 16}px;background:#FFFFFF;border-radius:12px;overflow:hidden;box-shadow:0 2px 0 #D9D6CE, 0 18px 40px rgba(29,35,48,0.12)">'
         f'<div style="height:48px;background:#F1F3F4;border-bottom:1px solid #DADCE0;display:flex;flex-direction:row;gap:26px;padding:0 22px">'
         + "".join(p(f"font-family:{SANS};font-size:18px;line-height:46px;color:{'#1A73E8' if t == 'Elements' else '#5F6368'};border-bottom:{'3px solid #1A73E8' if t == 'Elements' else '3px solid transparent'}", t) for t in ("Elements", "Console", "Sources"))
         + '</div><div style="padding-top:8px">' + "".join(ER) + '</div></div>')
o.append(caption(430 + h_ + 40, "Elements 탭을 열어 두고 누르면 바뀐 곳만 보라색으로 깜박여요.<br>나머지 태그는 그대로 두고 글자 하나만 고쳐 써요.", 4, x=NX, w=984, size=28))
W("c1", o, "1파트의 질문에 답해요. 담기를 누르면 함수 여덟 개가 다시 돌았어요. 그러면 실제 DOM은 얼마나 바뀌었을까요. 페이지의 모든 변화를 기록하는 MutationObserver를 붙이고 다시 눌러 봤어요. 기록된 변화는 하나예요. 장바구니 문단 안의 글자가 0에서 1로 바뀐 것뿐이에요. header, 카드, 버튼, footer는 하나도 다시 만들지 않았어요. Chrome F12의 Elements 탭을 열어 두고 담기를 눌러도 같은 걸 볼 수 있어요. 바뀐 글자만 보라색으로 잠깐 깜박여요. 렌더는 설계도를 다시 그리는 일이고, DOM을 고치는 건 바뀐 곳만이에요." + SHOT + MUTS + " Elements 탭 모양은 Chrome을 따라 그린 그림이에요.")

o = [sec("c2")] + head(P3, "React는 새 설계도를 지난 설계도와 한 칸씩 견줘요")
TREE = [(0, "main", None), (1, "header", None), (2, "h1  우리 카페 메뉴", None), (2, "p  매일 9시부터…", None), (2, "p  장바구니 {count}잔", "count"),
        (1, "section", None), (2, "input", None), (2, "div 카드 × 4", None), (1, "footer", None)]


def tree_col(x, y, w, val, od, diff=False):
    out = []
    for k, (ind, t, mark) in enumerate(TREE):
        yy = y + k * 66
        tt = t.replace("{count}", str(val))
        hot = diff and mark
        col = CMP if hot else (INK if not diff else GRAY)
        bg = "#FFF3E0" if hot else "#FFFFFF"
        bd = CMP if hot else LINE
        out.append(f'<div style="position:absolute;left:{x + ind * 40}px;top:{yy}px;width:{w - ind * 40}px;height:54px;box-sizing:border-box;padding:0 18px;border-radius:10px;background:{bg};border:{3 if hot else 2}px solid {bd};display:flex;align-items:center">'
                   + p(f"font-family:{MONO};font-size:24px;font-weight:{700 if hot else 400};color:{col};white-space:nowrap", e(tt)) + '</div>')
    return f'<div{rise(od)}>' + "".join(out) + '</div>'


TX1, TX2, TY = 96, 760, 280
o.append(p(f"position:absolute;left:{TX1}px;top:210px;font-size:30px;font-weight:700;color:{GRAY}", "지난 렌더 (count 0)"))
o.append(tree_col(TX1, TY, 560, 0, None))
o.append(p(f"position:absolute;left:{TX2}px;top:210px;font-size:30px;font-weight:700;color:{RND}", "새 렌더 (count 1)", fade(1)))
o.append(tree_col(TX2, TY, 560, 1, 1))
o.append(f'<div{fade(2)}>' + tree_col(TX2, TY, 560, 1, None, diff=True).replace(f'<div{rise(None)}>', '<div>') + '</div>')
for k, (ind, t, mark) in enumerate(TREE):
    yy = TY + k * 66 + 27
    if mark:
        o.append(arrow(TX1 + 560 + 14, yy, TX2 + ind * 40 - 14, yy, CMP, 2, 5, 16))
    else:
        o.append(p(f"position:absolute;left:{TX1 + 580}px;top:{yy - 16}px;width:{TX2 - TX1 - 600}px;text-align:center;font-size:24px;font-weight:700;color:{GRAY}", "=", fade(2)))
RX_ = 1440
o.append(nbox(RX_, TY + 4 * 66 - 50, 384, 154, '"0" → "1"', DOMC, "DOM에는 이것만 고쳐요", 3, fs=36))
o.append(arrow(TX2 + 560 + 14, TY + 4 * 66 + 27, RX_ - 14, TY + 4 * 66 + 27, DOMC, 3, 5, 16))
o.append(caption(TY + len(TREE) * 66 + 30, "같은 자리, 같은 태그면 그대로 두고 다른 값만 고쳐요. 이 견주기가 ③ 비교, 고쳐 쓰기가 ④ 반영이에요.", 4, size=28))
W("c2", o, "어떻게 바뀐 곳만 찾을까요. React는 렌더가 돌려준 새 설계도를 지난 설계도 옆에 놓고 위에서부터 한 칸씩 견줘요. main은 main, header는 header, h1의 글자도 같아요. 장바구니 문단에 오면 글자가 0에서 1로 달라요. section과 카드, footer는 다시 같아요. 그래서 실제 DOM에는 그 글자 하나만 고쳐 써요. 이 견주기가 큰 그림의 셋째 단계 비교이고, 고쳐 쓰기가 넷째 단계 반영이에요. 설계도는 객체라서 견주기가 빨라요. 실제 DOM을 고치고 화면을 다시 그리는 쪽이 훨씬 무거워서 React는 그걸 아껴요. 그림은 설명하려고 태그를 줄여 그렸어요.")

o = [sec("c3")] + head(P3, "같은 자리에 다른 종류가 오면 지우고 새로 만들어요")
CW = 840
for k, (st, shot, ttl, col) in enumerate([("inside", "inside_type", "컴포넌트를 App 안에서 만들면", RED), ("outside", "outside_type", "App 밖에서 만들면", DOMC)]):
    x = 96 + k * (CW + 48)
    od = 1 + 2 * k
    o.append(p(f"position:absolute;left:{x}px;top:200px;font-size:30px;font-weight:700;color:{col}", e(ttl), rise(od)))
    src = L(st)
    if k == 0:
        lines = src[2:15]
    else:
        a_ = next(i for i, l in enumerate(src) if l.startswith("function SearchBox"))
        lines = src[a_:a_ + 10]
    ee = Ed(x, 250, CW, lines, fname="App.tsx", fs=20, start=1, path="my-cafe › src › App.tsx", clip=True, min_fs=16, attrs=rise(od))
    o.append(ee.html())
    if k == 0:
        i_f = ee.find("function SearchBox")
        o.append(ee.tint(od, i_f, 1, RED, 0.3))
        o.append(tag(ee.end(i_f) + 16, ee.cy(i_f), "렌더마다 새 함수", RED, od, 22))
    bb = Browser(x, 250 + ee.h + 24, 400, shot, h_css=120, y0=52)
    o.append(bb.html().replace(f'<div style="position:absolute;left:{x}px', '<div' + rise(od + 1) + f' style="position:absolute;left:{x}px', 1))
    o.append(sat_label(x, bb.top + bb.h + 10, "'모카'를 쳤을 때", GRAY, fade(od + 1), 22))
    hh, dl = dom_list(x + 424, 250 + ee.h + 24, CW - 424, mut_items(shot, 0)[:4], 19, rise(od + 1), "DOM에서 바뀐 곳")
    o.append(dl)
o.append(why("컴포넌트를 파일 맨 위에 두면 렌더가 돌아도 같은 종류로 남아서, 입력칸과 커서가 그대로예요.", 5))
W("c3", o, "비교에는 규칙이 하나 더 있어요. 같은 자리에 다른 종류의 컴포넌트가 오면 React는 고쳐 쓰지 않고 지운 다음 새로 만들어요. 왼쪽은 SearchBox 컴포넌트를 App 함수 안에서 만들었어요. 그러면 App이 렌더될 때마다 SearchBox 함수가 새로 만들어져요. 이름은 같아도 React 눈에는 지난번과 다른 종류예요. 모카를 치면 첫 글자 모에서 렌더가 돌고, 입력칸을 떼어 내고 새 입력칸을 붙여요. 커서가 사라져서 카는 들어가지 않았어요. 오른쪽처럼 SearchBox를 App 밖에 두고 props로 값과 함수를 넘기면 같은 종류로 남아요. 그래서 value만 고쳐 쓰고 모카가 다 들어가요." + SHOT + MUTS + PRET)

o = [sec("c4")] + head(P3, "목록은 key로 짝을 지어요: 번호를 key로 쓰면 메모가 다른 메뉴로 가요")
for k, (shot, ttl, col, code) in enumerate([("keyidx_added", "key={i} (순서 번호)", RED, "menus.map((m, i) => <div key={i}>"), ("keyid_added", "key={m.id}", DOMC, "menus.map((m) => <div key={m.id}>")]):
    x = 96 + k * (CW + 48)
    od = 1 + 2 * k
    o.append(p(f"position:absolute;left:{x}px;top:200px;font-family:{MONO};font-size:30px;font-weight:700;color:{col}", e(ttl), rise(od)))
    hh, mb = mono_block(x, 250, CW, [code], 22, rise(od))
    o.append(mb)
    bb = Browser(x, 250 + hh + 24, CW, shot, h_css=178, y0=80)
    o.append(bb.html().replace(f'<div style="position:absolute;left:{x}px', '<div' + rise(od) + f' style="position:absolute;left:{x}px', 1))
    vals = dom(shot)["values"]
    idx = vals.index("샷 추가")
    inp = dom(shot)["input"][idx]["rect"]
    o.append(ring(od + 1, *bb.rect(dom(shot)["card"][idx]["rect"], 2), col, 5))
    items = mut_items(shot, 1)
    hh2, dl = dom_list(x, bb.top + bb.h + 20, CW, items, 19, rise(od + 1), "새 메뉴를 넣은 뒤 DOM에서 바뀐 곳")
    o.append(dl)
W("c4", o, "87에서 본 key를 비교의 눈으로 다시 봐요. 카드마다 메모 칸을 두고, 아메리카노 메모에 샷 추가를 적은 뒤 새 메뉴 딸기라떼를 맨 앞에 넣었어요. 왼쪽은 순서 번호를 key로 썼어요. React는 key 0끼리, 1끼리 짝을 지어요. 0번 자리는 원래 아메리카노였는데 이제 딸기라떼라서 이름 글자만 고쳐 써요. 메모 칸은 그 자리에 그대로 남아서 샷 추가가 딸기라떼에 붙었어요. DOM 기록을 보면 이름 글자 세 개를 고치고 맨 끝에 카드 하나를 붙였어요. 오른쪽은 메뉴 id를 key로 썼어요. 아메리카노는 어디로 가도 key 1이라서 짝이 그대로예요. 그래서 맨 앞에 카드 하나만 새로 붙이고 메모도 아메리카노를 따라가요." + SHOT + MUTS)

# =====================================================================================================================
# Part 4: who renders
# =====================================================================================================================
TN = [("App", 0, None), ("Header", 1, None), ("MenuList", 1, None), ("MenuCard 아메리카노", 2, "아메리카노"), ("MenuCard 라떼", 2, "라떼"),
      ("MenuCard 모카", 2, "모카"), ("MenuCard 녹차", 2, "녹차"), ("Footer", 1, None)]


def comp_tree(x, y, lit, order=None, state_at=None, rowh=78, w=500, tid_prefix="t"):
    out = []
    for k, (name, d, _) in enumerate(TN):
        yy = y + k * rowh
        on = name in lit
        col = RND if on else "#B8BDC7"
        fill = "#EAF0FB" if on else "#FFFFFF"
        at = fade(order) if (order and on) else ""
        out.append(f'<div style="position:absolute;left:{x + d * 56}px;top:{yy}px;width:{w - d * 56}px;height:{rowh - 16}px;box-sizing:border-box;padding:0 20px;border-radius:12px;background:#FFFFFF;border:3px solid #D5D9E0;display:flex;align-items:center">'
                   + p(f"font-family:{MONO};font-size:26px;color:#9AA1AD;white-space:nowrap", e(name)) + '</div>')
        if on:
            out.append(f'<div{at} style="position:absolute;left:{x + d * 56}px;top:{yy}px;width:{w - d * 56}px;height:{rowh - 16}px;box-sizing:border-box;padding:0 20px;border-radius:12px;background:{fill};border:3px solid {col};display:flex;align-items:center;justify-content:space-between">'
                       + p(f"font-family:{MONO};font-size:26px;font-weight:700;color:{col};white-space:nowrap", e(name))
                       + p(f"font-size:22px;font-weight:700;color:{col}", "렌더") + '</div>')
        if d:
            px = x + (d - 1) * 56 + 26
            out.append(f'<div style="position:absolute;left:{px}px;top:{yy - rowh // 2 + 8}px;width:28px;height:{rowh // 2 + 2}px;border-left:3px solid #C9CED6;border-bottom:3px solid #C9CED6;border-radius:0 0 0 10px"></div>')
        if state_at and name in state_at:
            out.append(chip(x + w + 24, yy + 10, state_at[name], STC, fade(order) if order else "", 22))
    return out


o = [sec("t1")] + head(P4, "App의 state가 바뀌면 App 아래 컴포넌트가 모두 다시 렌더링돼요")
ALL = {n for n, _, _ in TN}
o += comp_tree(96, 210, ALL, 1, {"App": "count 0 → 1"}, 84, 560)
rows = step_rows("log_add", 0)
h_, c_ = console2(1080, 210, 744, rows, 22, 62, rise(2))
o.append(c_)
o.append(caption(210 + h_ + 40, "Footer는 props가 하나도 없는데도 다시 불렸어요.<br>부모가 렌더되면 자식은 묻지 않고 같이 렌더돼요.", 3, x=1080, w=744, size=28))
W("t1", o, "누가 다시 렌더링되는지 규칙을 봐요. 담기를 누르면 App의 count가 바뀌어요. 그러면 App이 렌더되고, App이 돌려준 JSX 안의 Header, MenuList, Footer도 렌더돼요. MenuList 안의 카드 네 장도요. 왼쪽 나무에서 파랗게 칠한 칸이 이번에 다시 불린 컴포넌트이고, 오른쪽이 그때 찍힌 Console이에요. Footer는 props가 하나도 없고 바뀐 것도 없는데 다시 불렸어요. React는 부모가 렌더되면 자식에게 바뀐 게 있는지 묻지 않고 같이 불러요. 대신 3파트에서 본 비교 덕분에 DOM은 장바구니 글자 하나만 바뀌어요." + CONS)

o = [sec("t2")] + head(P4, "MenuList의 state가 바뀌면 MenuList와 그 아래만 렌더링돼요")
LIT2 = {"MenuList", "MenuCard 모카"}
o += comp_tree(96, 210, LIT2, 1, {"MenuList": 'keyword "" → "모"'}, 84, 560)
rows = step_rows("log_type", 0)
h_, c_ = console2(1080, 210, 744, rows, 22, 62, rise(2))
o.append(c_)
o.append(caption(210 + h_ + 40, "App, Header, Footer는 불리지 않았어요. 카드는 걸러진 모카 한 장만 그렸어요.", 3, x=1080, w=744, size=28))
o.append(f'<div{rise(4)} style="position:absolute;left:1080px;top:{210 + h_ + 170}px;width:744px;box-sizing:border-box;padding:24px 30px;border-left:8px solid {RND};background:#FFFFFF;border-radius:0 16px 16px 0">'
         + p(f"font-size:26px;line-height:1.5;color:{INK}", "렌더가 많아 보여도 대부분 괜찮아요. 함수를 부르는 건 빠르고, 무거운 DOM은 바뀐 곳만 고쳐요.<br><span style=\"color:" + SUB + "\">정말 느려질 때 쓰는 memo는 이름만 알아 둬요.</span>") + '</div>')
W("t2", o, "이번에는 검색칸에 모를 쳤어요. keyword는 MenuList의 state라서 MenuList부터 렌더가 시작돼요. MenuList의 부모인 App과 옆의 Header, Footer는 불리지 않았어요. state가 바뀐 컴포넌트와 그 아래만 다시 렌더링돼요. 카드는 모카 하나만 걸러졌으니 모카 카드만 불렸고, 나머지 세 장은 DOM에서 떼어 냈어요. 그러니 state를 어느 컴포넌트에 두느냐에 따라 렌더되는 범위가 달라져요. 이 이야기는 React 번외 3 상태 관리 설계에서 이어서 해요. 렌더가 많다고 겁먹을 필요는 없어요. 함수를 부르는 건 빠르고, 무거운 DOM 작업은 바뀐 곳만 해요. 정말 느릴 때 쓰는 memo라는 도구가 있다는 것만 알아 둬요." + CONS)

o = [sec("t3")] + head(P4, "Console이 두 번씩 찍히는 건 개발 중에만 켜지는 StrictMode 때문이에요")
e6 = Ed(96, 196, 820, L("log", "App.tsx")[:0] or ["createRoot(document.getElementById(\"root\")!).render(", "  <StrictMode>", "    <App />", "  </StrictMode>,", ");"],
        fname="main.tsx", fs=26, path="my-cafe › src › main.tsx")
o.append(e6.html())
o.append(e6.tint(1, 1, 1, OR, 0.3))
o.append(e6.tint(1, 3, 1, OR, 0.3))
o.append(tag(e6.end(1) + 24, e6.cy(1), "81의 템플릿에 처음부터 있어요", OR, 1, 24))
dev_rows = logs("log_load", 0, 12)
prod_rows = logs("log_prod", 0, 4)
YY = 196 + e6.h + 50
o.append(p(f"position:absolute;left:96px;top:{YY}px;font-size:28px;font-weight:700;color:{OR}", "npm run dev", rise(2)))
h_, c_ = console2(96, YY + 50, 820, dev_rows, 22, 60, rise(2))
o.append(c_)
o.append(p(f"position:absolute;left:1004px;top:{YY}px;font-size:28px;font-weight:700;color:{DOMC}", "npm run build 뒤 npm run preview", rise(3)))
h2_, c2_ = console2(1004, YY + 50, 820, prod_rows, 22, 60, rise(3))
o.append(c2_)
fx_rows = [r for r in logs("fx_load") if r[1].startswith("effect")][:3]
o.append(p(f"position:absolute;left:1004px;top:196px;font-size:28px;font-weight:700;color:{FX}", "effect는 붙였다, 떼었다, 다시 붙여 봐요", rise(4)))
h3_, c3_ = console2(1004, 246, 820, fx_rows, 22, 56, rise(4))
o.append(c3_)
W("t3", o, "86부터 Console 줄이 두 번씩 찍혔던 까닭이에요. main.tsx를 열면 App을 StrictMode로 감싸 두었어요. 81에서 템플릿을 만들 때부터 있던 줄이에요. StrictMode는 개발 중에만 켜지는 검사 도구예요. 컴포넌트를 한 번 더 렌더해 보고, effect도 붙였다 떼었다 다시 붙여 봐요. 2파트에서 본 약속, 같은 state면 같은 화면이라는 약속을 어기는 코드가 있으면 두 번 부를 때 티가 나서 일찍 찾을 수 있어요. 오른쪽 아래는 npm run build로 배포용 파일을 만들고 npm run preview로 연 Console이에요. 한 번씩만 찍혀요. 그러니 두 번 찍혀도 고장이 아니에요. 빌드와 미리보기는 React 번외 1에서 자세히 봐요." + CONS)
