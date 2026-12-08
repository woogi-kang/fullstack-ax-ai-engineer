# Slides of deck 89, part 4 to the end, the table of contents and deck.json. Run through gen.py.

# =====================================================================================================================
# Part 4: who keeps the state
# =====================================================================================================================
P4 = "4. state는 누가 갖나요"
o = [sec("owner")] + head(P4, "카드와 장바구니가 같이 보는 값은 둘의 부모가 가져요")
o.append(nbox(560, 200, 800, 150, "App", APPC, "cart · handleAdd · handleRemove", 1, fs=40))
o.append(nbox(160, 620, 560, 150, "MenuCard ×4", CARDC, "담기 → onAdd(id)", 2, fs=34))
o.append(nbox(1200, 620, 560, 150, "Cart", CARTC, "items 보여 주기 · 빼기", 3, fs=34))
o.append(f'<svg{fade(2)} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible"><path d="M760,350 L440,620" fill="none" stroke="{GRAY}" stroke-width="4"/></svg>')
o.append(f'<svg{fade(3)} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible"><path d="M1160,350 L1480,620" fill="none" stroke="{GRAY}" stroke-width="4"/></svg>')
o.append(label(520, 470, "onAdd", FN, 2, 26))
o.append(label(1420, 450, "items={cart}", VAL, 3, 26))
o.append(label(1430, 520, "onRemove", FN, 3, 26))
o.append(arrow(780, 696, 1140, 696, RED, 4, 5, 18, dash=True))
o.append(p(f"position:absolute;left:770px;top:720px;width:380px;text-align:center;font-size:24px;font-weight:700;color:{RED}", "형제끼리는 바로 못 건네요", fade(4)))
o.append(tag(96, 880, "카드가 담은 것을 장바구니가 보여 주려면 cart는 두 컴포넌트를 모두 그리는 App에 있어야 해요", INK, 5, 30, lead=False))
W("owner", o, "6파트에서 장바구니 목록을 따로 보여 주는 Cart 컴포넌트를 만들어요. 담기는 MenuCard에서 누르고, 목록은 Cart가 보여 줘요. 두 컴포넌트는 App 아래에 나란히 있는 형제예요. props는 부모에서 자식으로만 내려가서 MenuCard가 Cart에 바로 값을 건넬 수 없어요. 그래서 cart는 두 컴포넌트를 모두 그리는 App이 가져요. MenuCard에는 onAdd를, Cart에는 cart 배열과 onRemove를 넘겨요. 둘 다 App의 같은 cart를 보니 화면이 어긋나지 않아요.")

o = [sec("rule")] + head(P4, "어디에 둘지 두 가지만 물어봐요")
QS = [("1", "이 값을 보는 컴포넌트가 어디어디인가요?", "그 컴포넌트들을 모두 그리는 가장 가까운 부모에 state를 둬요", APPC),
      ("2", "자식이 이 값을 바꾸고 싶나요?", "부모가 바꾸는 함수를 만들어 넘기고, 자식은 불러서 알리기만 해요", FN)]
for k, (n, q, a_, c) in enumerate(QS):
    y = 230 + k * 210
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:180px;display:flex;flex-direction:row;align-items:center;gap:36px;border-bottom:2px solid {LINE}">'
             + p(f"width:84px;height:84px;flex:none;border-radius:50%;background:{c};color:#FFFFFF;font-size:44px;font-weight:900;line-height:84px;text-align:center", n)
             + '<div style="display:flex;flex-direction:column;gap:14px">' + p(f"font-size:38px;font-weight:700;color:{INK}", e(q)) + p(f"font-size:32px;color:{c};font-weight:700", e(a_)) + '</div></div>')
# 88 vs 89
TB = [("", "88 카드 안의 qty", "89 App의 cart"), ("state를 가진 곳", "MenuCard 네 장이 따로", "App 한 곳"),
      ("모두 몇 잔인지", "아무도 몰라요", "cart.length로 바로 알아요"), ("카드가 하는 일", "setQty로 직접 바꿔요", "onAdd(id)로 알려요")]
rows_ = []
for k, (a_, b_, c_) in enumerate(TB):
    hd = k == 0
    rows_.append(f'<div style="height:{62 if hd else 70}px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:420px;font-size:26px;font-weight:700;color:{SUB}", e(a_))
                 + p(f"width:620px;font-size:28px;{'font-weight:700;' if hd else ''}color:{CARDC if hd else INK}", e(b_))
                 + p(f"flex:1;font-size:28px;{'font-weight:700;' if hd else ''}color:{APPC if hd else INK}", e(c_)) + '</div>')
o.append(f'<div{STAGGER(3, 80)} style="position:absolute;left:96px;top:680px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
W("rule", o, "state를 어디에 둘지 헷갈리면 두 가지를 물어봐요. 첫째, 이 값을 보는 컴포넌트가 어디어디인가요? 하나뿐이면 88처럼 그 컴포넌트 안에 둬도 돼요. 여럿이면 그 컴포넌트들을 모두 그리는 가장 가까운 부모에 둬요. 둘째, 자식이 그 값을 바꾸고 싶나요? 그러면 부모가 바꾸는 함수를 만들어 props로 넘기고, 자식은 그 함수를 불러서 알리기만 해요. 아래 표는 88과 89를 나란히 놓은 거예요. 88의 수량처럼 카드 하나만 보는 값은 카드에 둬도 되고, 장바구니처럼 여럿이 보는 값은 App으로 올려요.")

o = [sec("vs")] + head(P4, "75의 이벤트, 69의 콜백과 나란히 보면")
VS = [("", "69 콜백", "75 이벤트 (DOM)", "89 함수 props"),
      ("함수를 넘기는 곳", "setTimeout(sayDone, 2000)", 'btn.addEventListener("click", addOne)', "<MenuCard onAdd={handleAdd} />"),
      ("부르는 쪽", "2초가 지나면 Node가", "버튼을 누르면 브라우저가", "담기를 누르면 카드가"),
      ("넘길 때 괄호", "없어요", "없어요", "없어요"),
      ("값을 들고 부르기", "", "event 객체를 넣어 줘요", "() => onAdd(id)")]
rows_ = []
for k, r_ in enumerate(VS):
    hd = k == 0
    cells = "".join(p(f"width:{w_}px;box-sizing:border-box;padding-right:20px;font-family:{MONO if ('(' in t or '<' in t) and not hd else SANS};font-size:{23 if ('(' in t or '<' in t) and not hd else 27}px;line-height:1.35;{'font-weight:700;' if hd or j == 0 else ''}color:{(FN if j == 3 else SUB) if hd else (SUB if j == 0 else INK)}",
                      light(t) if ('(' in t or '<' in t) and not hd else e(t)) for j, (t, w_) in enumerate(zip(r_, (330, 380, 520, 498))))
    rows_.append(f'<div style="height:{70 if hd else 120}px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">' + cells + '</div>')
o.append(f'<div{STAGGER(1, 80)} style="position:absolute;left:96px;top:210px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(tag(96, 900, "셋 다 '나중에 불러 줘'라며 함수를 건네요. 89는 부르는 쪽이 내가 만든 컴포넌트예요", INK, 2, 30, lead=False))
W("vs", o, "오늘 배운 모양을 앞 챕터와 나란히 놓아 봐요. 69의 setTimeout은 2초 뒤에 부를 함수를 받았어요. 75의 addEventListener는 버튼을 누르면 부를 함수를 받았어요. 89의 MenuCard는 담기를 누르면 부를 함수를 onAdd로 받아요. 셋 모두 넘길 때는 괄호 없이 이름만 적어요. 다른 점은 부르는 쪽이에요. 69는 Node, 75는 브라우저가 불렀고, 89는 우리가 만든 MenuCard가 불러요. 75에서는 브라우저가 event 객체를 넣어 줬고, 89에서는 카드가 직접 메뉴 번호를 넣어 불러요.")

# =====================================================================================================================
# Part 5: errors
# =====================================================================================================================
P5 = "5. 오류와 함정"
o = [sec("ecall")] + head(P5, "카드에서 onClick={onAdd(id)}라고 쓰면 Console이 멈추지 않아요", RED)
ee = ed("e_call_child", "components/MenuCard.tsx", a=13, b=23, top=196, w=1060, fs=24, squig={5: "onClick"})
o.append(ee.html())
i_e = ee.find("onClick={onAdd(id)}")
o.append(ee.boxw(1, i_e, "onAdd(id)", RED))
msg, code, _, _, _ = tsc_msg("e_call_child")
o.append(hover(96, ee.top + ee.h + 20, 1060, msg, code, 2))
rows = con_rows("e_call_child", "e_call_child", "App.tsx", limit=6)
o.append(console(1200, 196, 624, rows, 19, rise(3)))
tot = SH["e_call_child"]["consoleTotal"]
o.append(note(1200, 196 + 48 + 6 * 64 + 40, 624, f"페이지를 열고 2초 남짓 만에 {tot:,}줄이 찍혔어요. 버튼은 하나도 누르지 않았어요.", RED, 26, rise(3)))
fx = ee.cx(i_e, ee.lines[i_e][:ee.lines[i_e].index("onClick")])
o.append(note(96, ee.top + ee.h + 200, 1060, '<b style="color:#1F8A4C">고치기</b>  onClick={() =&gt; onAdd(id)}처럼 화살표 함수로 감싸요', INK, 30, rise(4)))
W("ecall", o, "카드의 버튼에 onClick={onAdd(id)}라고 적으면 3파트에서 본 대로 그리는 순간 onAdd(id)가 실행돼요. 카드 네 장 중 담기 버튼이 있는 세 장이 그릴 때마다 App의 handleAdd를 불러요. handleAdd가 숫자를 바꾸면 App을 다시 그리고, 카드도 다시 그려지면서 또 불러요. 버튼을 누르지도 않았는데 Console에 담은 메뉴 번호가 끝없이 찍혀요. 맨 앞에는 MenuCard를 그리는 동안 App을 바꿀 수 없다는 빨간 메시지도 있어요. VS Code도 미리 알려 줘요. 버튼의 onClick 자리에 void가 들어간다는 메시지예요. 화살표 함수로 감싸면 고쳐져요." + TSC + CONS + PRET)

o = [sec("emissing")] + head(P5, "onAdd를 넘기지 않으면 눌러도 아무 일이 없어요", RED)
em_ = ed("e_missing", a=19, b=28, top=196, w=1060, fs=24, squig={2: "MenuCard"})
o.append(em_.html())
msg, code, _, _, _ = tsc_msg("e_missing", nth=1)
o.append(hover(96, em_.top + em_.h + 20, 1060, msg, code, 1))
bmm = Browser(1300, 196, 524, "e_missing", h_css=520)
o.append(bmm.html())
b0 = dom("e_missing")["button"][0]
o.append(cursor(2, *[v + bmm.rect(b0["rect"], 0)[i + 2] / 2 for i, v in enumerate(bmm.rect(b0["rect"], 0)[:2])]))
o.append(cursor_off(3))
o.append(ring(3, *bmm.rect(dom("e_missing")["p"][0]["rect"], 2), RED, 5))
o.append(tag(1300, 196 + bmm.h + 40, "담기를 눌러도 0잔, Console도 조용해요", RED, 3, 28, lead=False))
o.append(note(96, em_.top + em_.h + 230, 1060, '<b style="color:#1F8A4C">고치기</b>  빨간 밑줄이 알려 주는 대로 onAdd={handleAdd}를 넣어요', INK, 30, rise(4)))
W("emissing", o, "map 안에서 onAdd={handleAdd} 한 줄을 빠뜨렸어요. 화면은 멀쩡히 나오고, 담기를 눌러도 아무 일이 없어요. Console에도 오류가 없어요. 카드가 받은 onAdd가 비어 있어서 버튼에 붙일 함수가 없기 때문이에요. 이럴 때 VS Code의 빨간 밑줄이 단서예요. onAdd가 MenuCardProps에는 꼭 있어야 하는데 빠졌다는 메시지예요. 2파트에서 타입에 onAdd를 적어 둔 덕분에 이 실수를 잡을 수 있어요." + TSC + SHOT + PRET)

o = [sec("ename")] + head(P5, "MenuCard에 onClick을 붙여도 버튼에 저절로 가지 않아요", RED)
en_ = ed("e_name", a=19, b=28, top=196, w=1060, fs=24, squig={7: "onClick"})
o.append(en_.html())
o.append(en_.boxw(1, en_.find("onClick={handleAdd}"), "onClick", RED))
msg, code, _, _, _ = tsc_msg("e_name")
o.append(hover(96, en_.top + en_.h + 20, 1060, msg, code, 2))
o.append(note(1200, 220, 624, "&lt;button onClick&gt;은 React가 아는 이름이에요.<br><br>&lt;MenuCard onClick&gt;은 MenuCard가 받기로 한 이름이 아니라서 아무도 쓰지 않아요.", INK, 30, rise(3)))
o.append(note(96, en_.top + en_.h + 260, 1600, '<b style="color:#1F8A4C">고치기</b>  MenuCardProps에 적은 이름 그대로 onAdd={handleAdd}로 넘겨요', INK, 30, rise(4)))
W("ename", o, "버튼에 onClick을 붙이니까 카드에도 onClick을 붙이면 될 것 같아요. 그런데 MenuCard는 내가 만든 컴포넌트라서, 받기로 적어 둔 props만 받아요. MenuCardProps에는 onClick이 없고 onAdd가 있어요. VS Code는 onClick이라는 속성이 MenuCardProps에 없다고 알려 줘요. button의 onClick은 React가 정한 이름이고, 내 컴포넌트의 props 이름은 내가 타입에 적은 이름이에요. 넘기는 쪽과 받는 쪽의 이름을 똑같이 맞춰요." + TSC + PRET)

o = [sec("eargs")] + head(P5, "타입은 () => void인데 onAdd(id)로 부르면 밑줄이 두 곳에 생겨요", RED)
eg = ed("e_args", "components/MenuCard.tsx", a=0, b=7, top=196, w=1060, fs=24, squig={5: "onAdd"})
o.append(eg.html())
o.append(eg.boxw(1, 5, "() => void", RED))
eg2 = ed("e_args", "components/MenuCard.tsx", a=16, b=21, top=eg.top + eg.h + 24, w=1060, fs=24, squig={2: "id"})
o.append(eg2.html())
m1, c1, _, _, _ = tsc_msg("e_args", "src/components")
o.append(hover(1200, eg2.top - 10, 624, m1, c1, 2))
m2, c2, _, _, _ = tsc_msg("e_args", "src/App")
o.append(hover(1200, 196, 624, "App.tsx: " + m2, c2, 3))
rows = con_rows("e_args", "e_args")
o.append(console(96, eg2.top + eg2.h + 30, 1060, rows, 22, rise(4)))
o.append(sat_label(96, eg2.top + eg2.h + 30 + 48 + 52 + 14, "모카 담기를 누른 뒤: 실행은 돼요", GRAY, fade(4)))
o.append(note(1200, 740, 624, f'<b style="color:#1F8A4C">고치기</b>  타입 괄호 안에 넘기는 값을 적어요<br><span style="font-family:{MONO};color:#B26A00">onAdd: (id: number) =&gt; void;</span>', INK, 28, rise(5)))
W("eargs", o, "번호를 넘기도록 버튼은 onAdd(id)로 바꿨는데 타입은 예전 그대로 () => void로 두었어요. 이 함수는 아무 값도 받지 않는다고 적었으니, 카드에서는 인자 1개를 넘겼지만 0개를 기다렸다는 밑줄이 생겨요. App에서도 handleAdd는 id를 받는 함수인데 카드는 받는 값이 없는 함수를 원한다는 밑줄이 생겨요. 브라우저에서는 실행이 돼서 Console에 3이 찍혀요. 자바스크립트는 남는 인자를 그냥 넘기기 때문이에요. 그래도 빨간 밑줄은 타입과 쓰는 모양이 어긋났다는 뜻이니 꼭 맞춰 둬요." + TSC + CONS + PRET)

# =====================================================================================================================
# Part 6: real situations
# =====================================================================================================================
P6 = "6. 실제 상황"
o = [sec("xcart")] + head(P6, "장바구니 목록은 Cart 컴포넌트가 받아서 보여 줘요")
ecx = ed("x_cart", "components/Cart.tsx", a=7, b=15, top=196, w=1150, fs=22)
o.append(ecx.html())
o.append(ecx.tint(1, 1, 1, VAL, 0.28))
o.append(tag(ecx.end(1) + 26, ecx.cy(1), "보여 줄 값", VAL, 1, 24))
o.append(ecx.tint(2, 2, 2, FN, 0.28))
o.append(tag(ecx.end(2) + 26, ecx.cy(2) + 18, "빼기, 비우기를 알릴 함수", FN, 2, 24))
eax = ed("x_cart", a=8, b=21, top=ecx.top + ecx.h + 24, w=1150, fs=18)
eax.attrs = rise(3)
o.append(eax.html())
o.append(eax.tint(3, 3, 1, APPC, 0.24))
o.append(tag(1000, eax.cy(4), "같은 메뉴면 qty만 +1", APPC, 3, 22, lead=False))
bx = Browser(1300, 196, 524, "x_cart", y0=560)
o.append(bx.html())
for li in [l for l in dom("x_cart")["li"] if bx.vis(l["rect"])]:
    o.append(box(4, *bx.rect(li["rect"], 4), CARTC, 4, 10))
o.append(sat_label(1300, 196 + bx.h + 12, "아메리카노 두 번, 모카, 녹차를 담은 뒤 (화면 아래쪽)", GRAY))
W("xcart", o, "실제 가게처럼 무엇을 몇 잔 담았는지 목록으로 보여 줘요. Cart.tsx를 만들고 props로 items, onRemove, onClear를 받아요. items는 보여 줄 장바구니 배열이고, onRemove와 onClear는 빼기와 비우기를 눌렀을 때 App에 알릴 함수예요. App의 handleAdd도 조금 바꿨어요. 같은 메뉴가 이미 있으면 88에서 배운 map과 펼치기로 그 줄의 qty만 1 늘리고, 없으면 qty 1로 새 줄을 붙여요. 아메리카노를 두 번 담으니 아메리카노 곱하기 2 한 줄로 묶여요. 오른쪽은 화면을 아래로 내린 모습이에요." + SHOT + PRET + CLIP)

o = [sec("xremove")] + head(P6, "빼기와 비우기도 Cart는 알리기만 하고 App이 바꿔요")
erm = ed("x_cart", a=23, b=30, top=196, w=1060, fs=24)
o.append(erm.html())
o.append(erm.tint(1, 0, 3, FN, 0.22))
o.append(tag(erm.end(1) + 26, erm.cy(1), "filter로 빼요", FN, 1, 24))
o.append(erm.tint(2, 4, 3, FN, 0.22))
o.append(tag(erm.end(5) + 26, erm.cy(5), "빈 배열로", FN, 2, 24))
ecl = ed("x_cart", "components/Cart.tsx", a=26, b=30, top=erm.top + erm.h + 24, w=1060, fs=22)
ecl.attrs = rise(3)
o.append(ecl.html())
o.append(ecl.boxw(3, 2, "() => onRemove(c.id)", FN))
CW = 600
HC = min(Browser(0, 0, CW, st, y0=600).h_css for st in ("x_cart", "x_cart_rm"))
bA = Browser(0, 0, CW, "x_cart", h_css=HC, y0=600)
bB = Browser(0, 0, CW, "x_cart_rm", h_css=HC, y0=600)
o.append(compare("cmp-rm", 1224, 196, CW, bA.h, bA.html(), bB.html(), 50))
o.append(sat_label(1224, 196 + bA.h + 14, "← 모카 빼기 전 | 뺀 뒤 →", GRAY, rise(4)))
o.append(tag(96, 950, "Cart에는 setCart가 없어요. 바꾸는 코드는 모두 App에 있어요", INK, 5, 30, lead=False))
W("xremove", o, "빼기와 비우기도 같은 방법이에요. App에 handleRemove와 handleClear를 만들어요. handleRemove는 70의 filter로 그 번호가 아닌 줄만 남긴 새 배열을 만들고, handleClear는 빈 배열을 넣어요. Cart의 빼기 버튼은 () => onRemove(c.id)로 자기 줄의 번호를 들고 불러요. 카드의 담기와 똑같은 모양이에요. 오른쪽 막대를 끌어 모카를 빼기 전과 뺀 뒤를 비교해 봐요. 모카 줄이 사라지고 합계도 함께 줄었어요. 합계는 Cart가 받은 items로 계산하니 따로 고칠 곳이 없어요." + SHOT + PRET + CLIP)

# the whole mini cafe
o = [sec("xapp")] + head(P6, "86~89를 모아 작은 카페 앱을 완성해요")
o.append(nbox(400, 190, 600, 130, "App", APPC, "cart · keyword", 1, fs=36))
KIDS = [("Header", "count", None, 96, MAG), ("SearchBox", "keyword", "onSearch", 406, TEAL), ("MenuCard", "id · name · price", "onAdd", 716, CARDC), ("Cart", "items", "onRemove · onClear", 1026, CARTC)]
for k, (nm, vals, fns, x, c) in enumerate(KIDS):
    o.append(f'<svg{fade(2)}{DELAY(k * 90)} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible"><path d="M{520 + k * 120},320 L{x + 148},430" fill="none" stroke="{GRAY}" stroke-width="4"/></svg>')
    o.append(f'<div{rise(2)}{DELAY(k * 90)} style="position:absolute;left:{x}px;top:430px;width:296px;height:200px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:4px solid {c};padding:18px 20px;display:flex;flex-direction:column;gap:12px">'
             + p(f"font-family:{MONO};font-size:28px;font-weight:700;color:{c}", nm)
             + p(f"font-family:{MONO};font-size:20px;color:{VAL}", "↓ " + e(vals))
             + (p(f"font-family:{MONO};font-size:20px;color:{FN}", "↑ " + e(fns)) if fns else "") + '</div>')
o.append(p(f"position:absolute;left:96px;top:660px;width:1226px;font-size:26px;line-height:1.5;color:{SUB}", '<span style="color:#0F7C86;font-weight:700">↓ 값</span>은 86의 props로 내려가고, <span style="color:#B26A00;font-weight:700">↑ 함수</span>는 불려서 App의 state를 바꿔요. 메뉴는 87의 map과 filter로, state는 88의 useState로 만들었어요.', fade(3)))
ex_ = ed("x_app", a=39, b=41, top=770, w=1226, fs=22)
ex_.attrs = rise(4)
o.append(ex_.html())
o.append(tag(96, ex_.top + ex_.h + 24, "onSearch={setKeyword}: setKeyword도 함수라 그대로 넘겨요", FN, 4, 26, lead=False))
bxa = Browser(1380, 190, 444, "x_app", h_css=min(900, Browser(0, 0, 444, "x_app").h_css))
o.append(bxa.html())
o.append(sat_label(1380, 190 + bxa.h + 10, "담기를 세 번 누르고 '라' 검색", GRAY))
W("xapp", o, "86부터 오늘까지 배운 것을 모아 작은 카페 앱을 만들었어요. App은 장바구니 cart와 검색어 keyword 두 state를 가져요. Header는 모두 몇 잔인지 count만 받아요. SearchBox는 검색어를 받고, 글자를 칠 때마다 onSearch를 불러요. 여기에는 setKeyword를 그대로 넘겼어요. set 함수도 함수라서 handle 함수를 따로 만들지 않아도 돼요. MenuCard는 메뉴 정보와 onAdd를, Cart는 items와 onRemove, onClear를 받아요. 값은 아래로 내려가고, 바꾸고 싶은 일은 함수를 불러 위로 올려요. 오른쪽은 담기를 세 번 누르고 '라'를 검색한 화면이에요. 장바구니는 그대로 남아 있어요. 전체 코드는 챕터 README에 있어요." + SHOT + PRET)

# =====================================================================================================================
# wrap-up
# =====================================================================================================================
o = [sec("trouble")] + head("막힐 때", "이 메시지가 보이면")
TR = [("Too many re-renders", "그리는 동안 함수를 불렀어요", "onAdd={handleAdd()}의 괄호를 빼요"),
      ("Cannot update a component (`App`) while rendering a different component", "카드가 그리면서 부모 함수를 불렀어요", "onClick={() => onAdd(id)}로 감싸요"),
      ("Property 'onAdd' is missing", "넘겨야 할 함수를 빠뜨렸어요", "onAdd={handleAdd}를 넣어요"),
      ("Property 'onClick' does not exist on type … MenuCardProps", "받는 이름과 넘기는 이름이 달라요", "타입에 적은 이름으로 넘겨요"),
      ("Expected 0 arguments, but got 1", "타입의 괄호 안이 비어 있어요", "(id: number) => void로 고쳐요"),
      ("Cannot find name 'qty'", "자식 안의 state를 부모에서 썼어요", "state를 부모로 올려요")]
rows_ = []
for k, (a_, b_, c_) in enumerate(TR):
    rows_.append(f'<div style="height:110px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:760px;box-sizing:border-box;padding-right:24px;font-family:{MONO};font-size:23px;font-weight:700;line-height:1.35;color:{RED}", e(a_))
                 + p(f"width:470px;box-sizing:border-box;padding-right:24px;font-size:26px;line-height:1.4;color:{SUB}", e(b_))
                 + p(f"flex:1;font-family:{MONO if '(' in c_ or '=' in c_ else SANS};font-size:{23 if '=' in c_ or '(' in c_ else 26}px;line-height:1.4;font-weight:700;color:{GR}", e(c_)) + '</div>')
o.append(f'<div{STAGGER(1, 60)} style="position:absolute;left:96px;top:200px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(note(96, 880, 1728, "오류 없이 눌러도 아무 일이 없으면 onAdd를 넘겼는지, 버튼에 붙였는지부터 봐요.", SUB, 26, rise(2)))
W("trouble", o, "막혔을 때 보는 표예요. 화면이 하얗고 Too many re-renders가 보이면 함수 이름 뒤에 괄호를 붙였는지 봐요. Console이 멈추지 않고 Cannot update a component가 보이면 카드 버튼에서 onAdd(id)를 화살표 함수로 감쌌는지 봐요. 나머지 넷은 VS Code의 빨간 밑줄 메시지예요. 오류 없이 눌러도 아무 일이 없으면 onAdd를 넘겼는지, 버튼의 onClick에 붙였는지부터 확인해요.")

o = [sec("recap")] + head("정리", "이럴 때 이렇게 해요")
RCP = [("여러 컴포넌트가 같은 값을 봐요", "가장 가까운 부모에 state", "const [cart, setCart] = useState<Menu[]>([]);", APPC),
       ("자식이 그 값을 바꾸고 싶어요", "부모가 함수를 넘겨요", "<MenuCard onAdd={handleAdd} />", FN),
       ("자식이 함수를 받아요", "타입에 함수 모양", "onAdd: (id: number) => void;", FN),
       ("값 없이 알려요", "이름만 붙여요", "<button onClick={onAdd}>", CARDC),
       ("번호를 들고 알려요", "화살표 함수로 감싸요", "<button onClick={() => onAdd(id)}>", CARDC)]
rows_ = []
for k, (when, what, code_, c) in enumerate(RCP):
    rows_.append(f'<div style="height:96px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:560px;font-size:28px;color:{INK}", e(when))
                 + p(f"width:400px;font-size:28px;font-weight:700;color:{c}", e(what))
                 + p(f"flex:1;font-family:{MONO};font-size:24px;color:{SUB};white-space:pre", light(code_)) + '</div>')
o.append(f'<div{STAGGER(1, 70)} style="position:absolute;left:96px;top:200px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:740px;width:1728px;height:170px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:28px;padding:0 36px">'
         + p(f"font-size:28px;font-weight:700;color:{RC};white-space:nowrap", "86~89 한 줄로")
         + p(f"font-size:28px;line-height:1.45;color:{INK}", "props로 값을 넘기고(86), map으로 여러 장 그리고(87), useState로 바뀌는 값을 두고(88), 함수를 넘겨 자식이 부모의 값을 바꾸게 해요(89).") + '</div>')
W("recap", o, "오늘 배운 것을 언제 쓰는지로 정리해요. 여러 컴포넌트가 같은 값을 보면 가장 가까운 부모에 state를 둬요. 자식이 그 값을 바꾸고 싶으면 부모가 바꾸는 함수를 props로 넘겨요. 자식은 타입에 함수 모양을 적고, 버튼에 붙여서 불러요. 값 없이 알릴 때는 이름만 붙이고, 번호를 들고 알릴 때는 화살표 함수로 감싸요. 86부터 89까지를 한 줄로 이으면 아래 칸과 같아요. 서버에서 메뉴를 받아 오는 일은 아직 배우지 않았어요. 수업에서 배우면 이 카페 앱에 이어서 붙여요.")

o = [sec("cheatsheet", bg="#FFFFFF")] + head("한 장 요약", "부모 함수를 자식에서 부를 때 쓰는 줄")
CA = [("부모: state", "const [cart, setCart] = useState<Menu[]>([]);"), ("부모: 바꾸는 함수", "function handleAdd(id: number) {\n  setCart([...cart, menu]);\n}"),
      ("부모: 넘기기", "<MenuCard onAdd={handleAdd} />"), ("set 함수 그대로", "<SearchBox onSearch={setKeyword} />")]
CB = [("자식: 타입", "onAdd: (id: number) => void;"), ("자식: 받기", "function MenuCard({ id, onAdd }: MenuCardProps)"), ("값 없이 부르기", "<button onClick={onAdd}>"),
      ("번호 들고 부르기", "<button onClick={() => onAdd(id)}>"), ("이름", "받는 쪽 on~ · 넘기는 함수 handle~"), ("하지 않기", "onAdd={handleAdd()} · onClick={onAdd(id)}")]


def sheet(x, title, color, rows):
    out = [p(f"position:absolute;left:{x}px;top:192px;font-size:32px;font-weight:900;color:{color}", title)]
    y = 250
    for k, (a_, b_) in enumerate(rows):
        hh = 96 + 32 * b_.count("\n")
        code = not ("받는 쪽" in b_)
        body = light(b_) if code else e(b_)
        out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:840px;height:{hh}px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                   + p(f"width:230px;flex:none;font-size:24px;font-weight:700;color:{SUB}", e(a_))
                   + p(f"flex:1;font-family:{MONO if code else SANS};font-size:21px;line-height:32px;color:{RED if a_ == '하지 않기' else INK};white-space:pre", body if a_ != "하지 않기" else e(b_)) + '</div>')
        y += hh
    return out


o += sheet(96, "부모 (App)", APPC, CA)
o += sheet(984, "자식 (MenuCard)", CARDC, CB)
W("cheatsheet", o, "부모 함수를 자식에서 부를 때 쓰는 줄을 한 장에 모았어요. 왼쪽은 부모가 할 일로 state 만들기, 바꾸는 함수 만들기, 함수 넘기기예요. 오른쪽은 자식이 할 일로 타입 적기, 받기, 버튼에 붙여 부르기와 이름 약속, 하지 말아야 할 두 모양이에요. 실습하다 모양이 기억나지 않으면 이 장을 열어 봐요.")

# ---------- order and toc ----------
PARTS = [("Lightbulb", APPC, "왜 부모가 갖나요", "why", "smallest2"), ("PaperPlane", FN, "함수를 props로 넘기기", "ptype", "naming"),
         ("Key", CARDC, "값을 들고 부르기", "needid", "cart"), ("Users", CARTC, "state는 누가 갖나요", "owner", "vs"),
         ("Warning", RED, "오류와 함정", "ecall", "eargs"), ("Star", TEAL, "실제 상황", "xcart", "xapp")]
SECTIONS["p2"] = {"description": "함수를 props로 넘기기", "start": "ptype"}
SECTIONS["p3"] = {"description": "값을 들고 부르기", "start": "needid"}
SECTIONS["p4"] = {"description": "state는 누가 갖나요", "start": "owner"}
SECTIONS["p5"] = {"description": "오류와 함정", "start": "ecall"}
SECTIONS["p6"] = {"description": "실제 상황", "start": "xcart"}
SECTIONS["wrap"] = {"description": "정리", "start": "trouble"}
want = ["cover", "toc", "why", "why2", "big", "smallest", "smallest2", "ptype", "pass", "callvs", "naming", "needid", "arrow", "when", "order", "cart",
        "owner", "rule", "vs", "ecall", "emissing", "ename", "eargs", "xcart", "xremove", "xapp", "trouble", "recap", "cheatsheet"]
if sorted(want) == sorted(ORDER):
    ORDER[:] = want
else:
    print("missing:", [w for w in want if w not in ORDER], "extra:", [w for w in ORDER if w not in want])
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
SECTIONS["intro"] = {"description": "들어가기", "start": "cover"}
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a_, b_) in enumerate(PARTS):
    x, y = 96 + (i // 3) * 884, 230 + (i % 3) * 190
    rng = f"{page.get(a_, 0)}–{page.get(b_, 0)}쪽"
    t.append(f'<div{rise(1)}{DELAY(i * 70)} style="position:absolute;left:{x}px;top:{y}px;width:844px;height:160px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:40px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{rng}</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:880px;font-size:30px;color:{SUB}">{page.get("trouble", 0)}–{page.get("cheatsheet", 0)}쪽은 막힐 때, 정리, 한 장 요약이에요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트는 카드마다 따로 센 잔 수를 App에서 합치려다 막히는 장면에서 시작해서, 숫자를 App으로 올리고 함수를 넘기는 가장 작은 예제를 만들어요. 2파트는 함수 타입 읽기, 괄호 없이 넘기기, 괄호를 붙이면 생기는 일, 이름 약속이에요. 3파트는 메뉴 번호를 들고 부르는 법과 한 번 누를 때의 순서, 장바구니 배열이에요. 4파트는 state를 어디에 둘지 정하는 기준과 앞 챕터 비교, 5파트는 자주 나는 오류, 6파트는 장바구니 목록과 작은 카페 앱 완성이에요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-08T04:00:00Z"}, "lists": "js", "title": "React 10: 부모 함수를 자식에서 부르기", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
