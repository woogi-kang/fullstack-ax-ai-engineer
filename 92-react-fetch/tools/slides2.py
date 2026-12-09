# Slides of deck 92, part 3 to the end, the table of contents and deck.json. Run through gen.py.

def stage(lines_, kinds=None):
    return [(k, l) for k, l in zip(kinds or ["out"] * len(lines_), lines_)]


# =====================================================================================================================
# Part 3: in React
# =====================================================================================================================
P3 = "3. React에서 불러오기"
o = [sec("state")] + head(P3, "처음에는 빈 배열이에요. 답이 오면 채워요")
es = ed("ok", "components/MenuList.tsx", a=8, b=12, top=196, w=1150, fs=26)
o.append(es.html())
i_m = es.find("useState<Menu[]>([])")
o.append(es.boxw(1, i_m, "useState<Menu[]>([])", BRW))
o.append(tag(es.end(i_m) + 24, es.cy(i_m), "처음 값은 빈 배열", BRW, 1, 24, w=300))
o.append(es.tint(2, es.find("menus.filter"), 1, FILEC, 0.26))
o.append(note(96, es.top + es.h + 36, 1150, "이전에는 menus가 menu.ts에서 import한 배열이었어요. 이제는 서버에서 받은 값을 담을 state예요.", INK, 28, rise(3)))
o.append(note(96, es.top + es.h + 150, 1150, "타입은 그대로 쓰려고 data/menu.ts에는 Menu 타입만 남겨요.", SUB, 28, rise(3)))
bb = Browser(1260, 470, 270, "e_off", h_css=420, y0=120, url=":5173")
ba = Browser(1554, 470, 270, "ok", h_css=420, y0=120, url=":5173")
o.append(bb.html().replace('<div style="position:absolute', f'<div{fade(4)} style="position:absolute', 1))
o.append(ba.html().replace('<div style="position:absolute', f'<div{fade(5)} style="position:absolute', 1))
o.append(sat_label(1260, 470 + bb.h + 14, "답이 오기 전", GRAY, fade(4), 22))
o.append(sat_label(1554, 470 + ba.h + 14, "답이 온 뒤", PYC, fade(5), 22))
o.append(why("서버 답은 나중에 오니까, 먼저 빈 배열로 그리고 답이 오면 state를 바꿔서 다시 그려요(88).", 6))
W("state", o, "서버의 답은 나중에 와요. 그래서 menus를 state로 만들고 처음 값은 빈 배열로 둬요. 배열이 비어 있으면 처음에는 카드가 하나도 안 그려져요. 답이 오면 setMenus로 채우고, 88에서 배운 대로 React가 화면을 다시 그려요. 이전에 menu.ts에서 import하던 menus 자리를 이 state가 대신해요. menu.ts에는 Menu 타입만 남겨 두고 그대로 써요." + SRV)

o = [sec("effect")] + head(P3, "useEffect 안에 async 함수를 만들어 바로 불러요")
ee = ed("ok", "components/MenuList.tsx", a=13, b=22, top=196, w=1150, fs=28)
o.append(ee.html())
i1, i2, i3, i4, i5 = ee.find("async function"), ee.find("await fetch"), ee.find("await res.json"), ee.find("setMenus(data)"), ee.find("loadMenus();")
o.append(ee.tint(1, i1, 1, FETC, 0.26))
o.append(tag(ee.end(i1) + 24, ee.cy(i1), "effect 안에서 async 함수를 만들어요", FETC, 1, 24, w=560))
o.append(ee.tint(2, i2, 2, PYC, 0.24))
o.append(tag(ee.end(i3) + 24, ee.cy(i3), "서버 답을 기다려 JSON으로 읽어요", PYC, 2, 24, w=560))
o.append(ee.tint(3, i4, 1, BRW, 0.26))
o.append(tag(ee.end(i4) + 24, ee.cy(i4), "state에 담으면 다시 그려요", BRW, 3, 24, w=560))
o.append(ee.boxw(4, i5, "loadMenus();", FETC))
o.append(tag(ee.end(i5) + 24, ee.cy(i5), "만든 함수를 바로 불러요", FETC, 4, 24, w=560))
last = ee.find("}, []);")
o.append(ee.boxw(5, last, "[]", BRW))
o.append(tag(ee.end(last) + 24, ee.cy(last), "처음 한 번만 실행해요", BRW, 5, 24, w=560))
flow = ["처음 그려요 (menus는 [])", "effect가 실행돼요", "fetch로 서버에 물어요", "setMenus로 채워요", "다시 그려요 (카드 4장)"]
for k, t_ in enumerate(flow):
    y = 196 + k * 118
    o.append(p(f"position:absolute;left:1380px;top:{y}px;width:440px;height:88px;box-sizing:border-box;border-radius:14px;background:#FFFFFF;border:3px solid {[BRW, BRW, PYC, BRW, BRW][k]};display:flex;align-items:center;padding:0 20px;font-size:26px;font-weight:700;color:{INK}", f"{k + 1}. {t_}", fade(6 + k)))
o.append(why("effect 함수 자체는 async로 못 만들어요(다음 장). 그래서 안에 async 함수를 만들어 부르는 모양을 늘 써요.", 11))
W("effect", o, "useEffect 안에서 서버에 물어요. effect 함수 안에 async 함수를 하나 만들고, 만들자마자 loadMenus()로 불러요. 그 안에서 fetch로 답을 기다리고, res.json()으로 읽고, setMenus로 state에 담아요. 담으면 88에서 배운 대로 화면이 다시 그려져요. 대괄호가 빈 배열이라서 처음 그릴 때 한 번만 실행돼요. 아래 useEffect는 88에서 만든 탭 제목 effect예요. effect는 이렇게 여러 개 둘 수 있어요." + PRET)

o = [sec("asyncfx")] + head(P3, "useEffect(async () => ...)는 안 돼요")
ea = ed("e_asyncfx", "components/MenuList.tsx", a=13, b=19, top=196, w=1150, fs=28, squig={0: "async"})
o.append(ea.html())
msg, code, _, ln, col = tsc_msg("e_asyncfx")
o.append(hover(96, ea.top + ea.h + 20, 1150, msg, code, 1, 22))
o.append(tag(ea.end(0) + 24, ea.cy(0), "async를 붙이면 Promise를 돌려줘요", RED, 2, 24, w=500))
rows_a = [("error", "useEffect must not return anything besides a function, which is used for clean-up. It looks like you wrote useEffect(async () => ...) or returned a Promise. Instead, write the async function inside your effect and call it immediately:", ""),
          ("error", "Uncaught TypeError: destroy is not a function", "")]
o.append(console(1290, 196, 530, rows_a, 20, rise(3)))
o.append(note(1290, 196 + con_h(rows_a, 530, 20) + 24, 530, "화면도 하얗게 비어요.", SUB, 26, rise(4)))
o.append(note(96, 940, 1400, "effect 함수는 아무것도 안 돌려주거나 정리 함수만 돌려줘야 해요. async 함수는 늘 Promise를 돌려줘요.", INK, 28, rise(5)))
W("asyncfx", o, "effect 함수 앞에는 async를 붙일 수 없어요. async 함수는 늘 Promise를 돌려주는데, useEffect는 돌려주는 값을 정리 함수로 알고 부르려 하기 때문이에요. VS Code는 async 줄에 빨간 밑줄을 긋고, 저장하면 화면이 하얗게 비면서 Console에 useEffect must not return anything이 떠요. 그래서 앞 장처럼 effect 안에 async 함수를 따로 만들어 불러요." + TSC + CONS + SRV)

o = [sec("strict")] + head(P3, "개발 중에는 서버 터미널에 요청이 두 번 찍혀요")
sl = SH["ok"]["server"][:2]
tm, th, tly = term(96, 196, 1330, [("cmd", "uv run python -m http.server 8000"), ("out", "Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ..."), ("out", sl[0]), ("out", sl[1])], 25, "터미널 · cafe-server")
o.append(tm)
o.append(box(1, 108, tly(2) - 18, 1300, 36, FETC, 4, 8))
o.append(box(2, 108, tly(3) - 18, 1300, 36, FETC, 4, 8))
o.append(tag(1450, tly(2), "처음 받았어요", PYC, 1, 24, w=360))
o.append(tag(1450, tly(3), "바뀐 게 없어요", GRAY, 2, 24, w=360))
o.append(note(96, 196 + th + 40, 1500, "88에서 본 StrictMode가 개발 중에 effect를 한 번 더 실행해 봐요. 배포한 앱에서는 한 번만 가요.", INK, 30, rise(3)))
o.append(note(96, 196 + th + 130, 1500, "두 번째 줄의 304는 \"지난번과 같아요\"라는 뜻이라, 내용은 다시 보내지 않아요.", SUB, 28, rise(4)))
o.append(note(96, 196 + th + 210, 1500, "두 번 불러도 setMenus에 같은 배열이 담기니 화면은 그대로예요.", SUB, 28, rise(4)))
W("strict", o, "서버 터미널을 보면 요청 줄이 두 줄이에요. 개발 중에는 StrictMode가 effect를 한 번 더 실행해서 요청이 두 번 가요. 88에서 본 그 동작이에요. 첫 줄 200은 내용을 받았다는 뜻이고, 둘째 줄 304는 지난번과 같다는 뜻이라 내용은 다시 보내지 않아요. 같은 메뉴가 두 번 담겨도 화면은 그대로예요. 배포한 앱에서는 한 번만 가요." + SRV)

o = [sec("result")] + head(P3, "서버에서 받은 메뉴로 그려지고, 89의 담기도 그대로예요")
br = Browser(96, 196, 640, "ok_add", h_css=600, y0=30)
o.append(br.html())
btn = dom("ok_add")["button"]
adds = [b_ for b_ in btn if b_["text"] == "담기"]
for b_ in adds:
    if br.vis(b_["rect"]):
        o.append(box(1, *br.rect(b_["rect"], 6), PYC, 4, 24))
bar_r = next(x for x in dom("ok_add")["p"] if x["text"].startswith("장바구니"))
o.append(box(2, *br.rect(bar_r["rect"], 6), BRW, 4, 16))
o.append(tag(820, 300, "메뉴 네 장은 menus.json에서 왔어요", FILEC, 1, 28, w=900, lead=False))
o.append(tag(820, 400, "라떼의 품절도 JSON의 soldOut에서 와요", FILEC, 1, 28, w=900, lead=False))
o.append(tag(820, 500, "두 번 눌러서 장바구니 2잔", BRW, 2, 28, w=900, lead=False))
o.append(tag(820, 640, "App, MenuList, MenuCard의 onAdd는 한 글자도 안 고쳤어요", INK, 3, 28, w=1000, lead=False))
W("result", o, "받아 온 메뉴로 화면이 그려져요. 카드 네 장과 라떼의 품절 표시는 모두 menus.json 안의 값에서 왔어요. 담기 버튼을 두 번 누르면 장바구니가 2잔이 돼요. 89에서 만든 App, MenuList, MenuCard의 onAdd 부분은 한 글자도 고치지 않았어요. 바뀐 것은 menus가 어디서 오는지뿐이에요." + SHOT + SRV)

# =====================================================================================================================
# Part 4: CORS and proxy
# =====================================================================================================================
P4 = "4. CORS와 proxy"
o = [sec("cors")] + head(P4, "앱에서 8000번 주소를 바로 부르면 브라우저가 막아요")
ec = ed("e_cors", "components/MenuList.tsx", a=14, b=18, top=196, w=1150, fs=26)
o.append(ec.html())
i_u = ec.find("await fetch")
o.append(ec.boxw(1, i_u, '"http://localhost:8000/api/menus.json"', RED))
cons = [("error", "Access to fetch at 'http://localhost:8000/api/menus.json' from origin 'http://localhost:5173' has been blocked by CORS policy: No 'Access-Control-Allow-Origin' header is present on the requested resource.", ""),
        ("error", "Uncaught (in promise) TypeError: Failed to fetch", "")]
o.append(console(96, ec.top + ec.h + 30, 1150, cons, 22, rise(2)))
tm, th, tly = term(96, ec.top + ec.h + 30 + con_h(cons, 1150, 22) + 24, 1150, [("out", SH["e_cors"]["server"][0])], 21, "터미널 · cafe-server", fade(3))
o.append(tm)
o.append(tag(100, tly(0) + 66, "서버는 200으로 답을 줬어요. 막은 건 브라우저예요", PYC, 3, 24, lead=False, w=1100))
o.append(nbox(1380, 196, 440, 120, "앱", BRW, "localhost:5173", 4, fs=32))
o.append(nbox(1380, 560, 440, 120, "파이썬 서버", PYC, "localhost:8000", 4, fs=30))
o.append(arrow(1600, 320, 1600, 556, FETC, 5, 5, 20))
o.append(label(1600, 438, "✕ 막힘", RED, 6, 28, mono=False))
o.append(note(1380, 730, 440, "주소의 포트가 달라서 \"다른 곳\"이라고 봐요.", INK, 26, rise(7)))
W("cors", o, "앱에서 8000번 주소를 바로 부르면 브라우저가 막아요. Console에 blocked by CORS policy가 나와요. 서버 터미널을 보면 요청은 도착했고 200으로 답도 줬어요. 막은 건 서버가 아니라 브라우저예요. 앱은 5173번에서 열렸는데 8000번은 포트가 다른, 다른 곳의 서버라서 허락 표시가 없으면 답을 앱에 넘겨주지 않아요. 이 규칙이 CORS예요. 서버에 허락 표시를 다는 방법은 백엔드에서 배워요." + CONS + SRV)

o = [sec("origin")] + head(P4, "같은 곳인지는 프로토콜, 호스트, 포트 세 가지로 봐요")
url_parts = [("http://", "프로토콜", BRW), ("localhost", "호스트", FILEC), (":5173", "포트", FETC)]
x = 96
for t_, lab, c in url_parts:
    wdt = int(tw(t_, 64)) + 20
    o.append(p(f"position:absolute;left:{x}px;top:210px;font-family:{MONO};font-size:64px;font-weight:700;color:{c};white-space:pre", t_, rise(1 + url_parts.index((t_, lab, c)))))
    o.append(p(f"position:absolute;left:{x}px;top:300px;width:{wdt}px;text-align:center;font-size:26px;font-weight:700;color:{c}", lab, fade(1 + url_parts.index((t_, lab, c)))))
    x += int(tw(t_, 64))
rows4 = [("http://localhost:5173/api/menus.json", "같아요", "앱이 열린 주소와 세 가지가 모두 같아요", PYC),
         ("http://localhost:8000/api/menus.json", "달라요", "포트가 달라요", RED),
         ("https://localhost:5173/api/menus.json", "달라요", "프로토콜이 달라요", RED),
         ("http://127.0.0.1:5173/api/menus.json", "달라요", "호스트 이름이 달라요", RED)]
rr = []
for a_, b_, c_, col in rows4:
    rr.append(f'<div style="height:96px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
              + p(f"width:830px;font-family:{MONO};font-size:26px;color:{INK}", e(a_))
              + p(f"width:160px;font-size:28px;font-weight:900;color:{col}", b_) + p(f"flex:1;font-size:26px;color:{SUB}", e(c_)) + '</div>')
o.append(f'<div{STAGGER(4, 90)} style="position:absolute;left:96px;top:400px;width:1728px;display:flex;flex-direction:column">' + "".join(rr) + '</div>')
o.append(note(96, 840, 1728, "하나라도 다르면 다른 곳이에요. 허락 표시를 서버에 다는 일은 백엔드에서 배우고, 오늘은 앱 쪽에서 피해 가요.", INK, 28, rise(8)))
W("origin", o, "같은 곳인지는 세 가지로 봐요. 프로토콜인 http, 호스트인 localhost, 포트인 5173이에요. 하나라도 다르면 브라우저는 다른 곳이라고 봐요. 앱이 열린 주소가 localhost:5173이라서 8000번 주소는 포트가 달라 다른 곳이에요. https로 바꾸거나 localhost를 127.0.0.1로 바꿔도 다른 곳이 돼요. 서버에 허락 표시를 다는 방법은 백엔드에서 배우고, 오늘은 앱 쪽에서 피해 가는 방법을 써요.")

o = [sec("proxy")] + head(P4, "Vite가 대신 받아서 8000번에 넘기면 같은 주소처럼 보여요")
ep = ed("ok", "@vite.config.ts", a=4, b=11, top=196, w=1150, fs=26)
o.append(ep.html())
i_p = ep.find('"/api"')
o.append(ep.tint(1, i_p, 1, VITE, 0.30))
o.append(tag(ep.end(i_p) + 24, ep.cy(i_p), "/api는 8000번으로", "#9CB8D8", 1, 24, w=330))
tm, th, tly = term(96, ep.top + ep.h + 36, 1150, [("out", "4:57:43 AM [vite] vite.config.ts changed, restarting server..."), ("out", "4:57:43 AM [vite] server restarted.")], 21, "터미널 · my-cafe (npm run dev)", fade(2))
o.append(tm)
o.append(tag(96, tly(1) + 54, "config를 저장하면 Vite가 스스로 다시 켜져요", GRAY, 2, 24, lead=False, w=1150))
o.append(nbox(1280, 196, 540, 100, "브라우저 (앱)", BRW, None, 3, fs=30))
o.append(nbox(1280, 450, 540, 100, "Vite :5173", VITE, None, 3, fs=30))
o.append(nbox(1280, 704, 540, 100, "파이썬 서버 :8000", PYC, None, 3, fs=30))
o.append(arrow(1550, 300, 1550, 446, FETC, 4, 5, 20))
o.append(label(1550, 372, 'fetch("/api/menus.json")', FETC, 4, 22, bg="#F6F5F1"))
o.append(arrow(1550, 554, 1550, 700, FETC, 5, 5, 20))
o.append(label(1550, 626, "localhost:8000/api/menus.json", FETC, 5, 21))
o.append(why("앱은 5173번만 보고 부르니 같은 곳이에요. 8000번에는 Vite가 대신 다녀와요.", 6))
W("proxy", o, "Vite의 proxy를 쓰면 이 문제를 피해 가요. vite.config.ts의 defineConfig 안에 server와 proxy를 적고, /api로 시작하는 주소는 http://localhost:8000으로 넘기라고 써요. 그러면 앱은 fetch에 /api/menus.json만 적어도 돼요. 브라우저는 5173번에만 묻고, Vite가 대신 8000번에 다녀와서 답을 전해 줘요. 브라우저에게는 같은 곳이라서 CORS가 일어나지 않아요. config를 저장하면 Vite가 스스로 다시 켜지는 것을 터미널에서 볼 수 있어요. 이 두 줄은 따로 실행해서 옮겼어요." + PRET)

# =====================================================================================================================
# Part 5: errors
# =====================================================================================================================
P5 = "5. 오류와 함정"
o = [sec("e_loop")] + head(P5, "effect 없이 그냥 부르면 요청이 끝없이 가요")
el = ed("e_loop", "components/MenuList.tsx", a=13, b=16, top=196, w=1000, fs=28)
o.append(el.html())
o.append(el.tint(1, 0, 3, RED, 0.22))
o.append(tag(el.end(0) + 24, el.cy(0), "그리는 도중에 불러요", RED, 1, 24, w=300))
sl3 = SH["e_loop"]["server"][:3]
tm, th, tly = term(96, el.top + el.h + 36, 1000, [("out", l) for l in sl3] + [("dim", "⋮"), ("err", f"요청 줄이 {SH['e_loop']['serverTotal']}개 (이 장면을 찍는 몇 초 동안)")], 20, "터미널 · cafe-server", fade(2))
o.append(tm)
cyc = [("그려요", BRW, 1330, 220), ("fetch", FETC, 1650, 220), ("setMenus", PYC, 1650, 520), ("다시 그려요", BRW, 1330, 520)]
for k, (t_, c, xx, yy) in enumerate(cyc):
    o.append(p(f"position:absolute;left:{xx}px;top:{yy}px;width:240px;height:90px;box-sizing:border-box;border-radius:14px;background:#FFFFFF;border:3px solid {c};display:flex;align-items:center;justify-content:center;font-family:{MONO};font-size:28px;font-weight:700;color:{c}", t_, fade(3 + k)))
o.append(arrow(1572, 265, 1646, 265, GRAY, 3, 5, 18))
o.append(arrow(1770, 314, 1770, 516, GRAY, 4, 5, 18))
o.append(arrow(1646, 565, 1574, 565, GRAY, 5, 5, 18))
o.append(arrow(1450, 516, 1450, 314, RED, 6, 6, 20, dash=True))
o.append(note(1330, 660, 490, "다시 그리면 함수가 다시 불려서 fetch를 또 해요. 끝이 없어요.", INK, 26, rise(7)))
W("e_loop", o, "fetch를 useEffect 밖, 컴포넌트 함수 몸통에 바로 쓰면 요청이 끝없이 가요. 그릴 때마다 fetch를 부르고, 답이 오면 setMenus가 다시 그리게 하고, 다시 그리면 또 fetch를 부르는 고리가 생겨요. 서버 터미널에 요청 줄이 쉬지 않고 찍혀요. 이 장면을 찍는 몇 초 동안만 655줄이 찍혔어요. 서버 요청처럼 그리기 밖에서 할 일은 늘 useEffect 안에 두어요." + SRV)

o = [sec("e_noawait")] + head(P5, "res.json() 앞에 await를 빼면 배열이 아니에요")
en2 = ed("e_noawait", "components/MenuList.tsx", a=14, b=18, top=196, w=1150, fs=28, squig={3: "data"})
o.append(en2.html())
i_n = en2.find("res.json()")
o.append(en2.boxw(1, i_n, "res.json()", RED))
msg, code, _, ln, col = tsc_msg("e_noawait")
o.append(hover(96, en2.top + en2.h + 24, 1150, msg, code, 2, 22))
o.append(console(1290, 196, 530, [("error", "Uncaught TypeError: menus.filter is not a function", "")], 22, rise(3)))
o.append(note(1290, 196 + con_h([("error", "Uncaught TypeError: menus.filter is not a function", "")], 530, 22) + 24, 530, "화면은 하얗게 비어요.", SUB, 26, rise(3)))
o.append(note(96, 760, 1150, "data가 메뉴 배열이 아니라 Promise라서 filter를 못 불러요. 고치는 법은 await를 붙이는 거예요.", INK, 28, rise(4)))
W("e_noawait", o, "res.json() 앞에 await를 빼면 data는 배열이 아니라 아직 끝나지 않은 Promise예요. VS Code는 setMenus(data)에 빨간 밑줄을 긋고 Promise를 Menu 배열 자리에 넣을 수 없다고 알려 줘요. 그대로 저장하면 menus.filter is not a function이 나고 화면이 하얗게 비어요. await를 붙여서 기다리면 고쳐져요." + TSC + CONS + SRV)

o = [sec("e_404")] + head(P5, "주소를 잘못 적으면 404인데, 오류는 JSON에서 나요")
e4 = ed("e_404", "components/MenuList.tsx", a=14, b=18, top=196, w=1150, fs=26)
o.append(e4.html())
i_4 = e4.find("await fetch")
o.append(e4.boxw(1, i_4, "/api/menu.json", RED))
tag4 = tag(e4.end(i_4) + 24, e4.cy(i_4), "s가 빠졌어요", RED, 1, 24, w=200)
c404 = [("error", "Failed to load resource: the server responded with a status of 404 (File not found)", ""), ("error", "Uncaught (in promise) SyntaxError: Unexpected token '<', \"<!DOCTYPE \"... is not valid JSON", "")]
o.append(console(96, e4.top + e4.h + 30, 1150, c404, 22, rise(2)))
tm, th, tly = term(96, e4.top + e4.h + 30 + con_h(c404, 1150, 22) + 24, 1150, [("err", SH["e_404"]["server"][0]), ("err", SH["e_404"]["server"][1])], 21, "터미널 · cafe-server", fade(3))
o.append(tm)
o.append(note(1290, 196, 530, "404는 \"그런 파일이 없어요\"라는 번호예요.", INK, 28, rise(4)))
o.append(note(1290, 330, 530, "서버는 오류 안내 페이지(HTML)를 돌려줘요. res.json()이 그 HTML을 읽으려다 실패해요.", SUB, 26, rise(4)))
o.append(note(1290, 520, 530, "fetch는 404여도 오류를 던지지 않아요. res.ok로 확인하는 일은 다음 챕터에서 해요.", SUB, 26, rise(5)))
W("e_404", o, "주소를 잘못 적으면 서버는 404, 그런 파일이 없다고 답해요. 파이썬 터미널에도 code 404와 File not found가 찍혀요. 그런데 fetch는 404여도 오류를 던지지 않고 정상으로 끝나요. 서버가 돌려준 오류 안내 페이지는 HTML이라서, res.json()이 그것을 JSON으로 읽으려다 Unexpected token '<'로 실패해요. 이 메시지가 보이면 주소부터 확인해요. res.ok로 번호를 확인하는 방법은 다음 챕터에서 배워요." + CONS + SRV)

o = [sec("e_noproxy")] + head(P5, "proxy를 빠뜨리면 JSON 자리에 HTML이 와요")
enp = ed("e_noproxy", "@vite.config.ts", a=4, b=7, top=196, w=1000, fs=28)
o.append(enp.html())
o.append(enp.tint(1, 1, 1, RED, 0.22))
o.append(tag(enp.end(1) + 24, enp.cy(1), "server.proxy가 없어요", RED, 1, 24, w=300))
cnp = [("error", "Uncaught (in promise) SyntaxError: Unexpected token '<', \"<!doctype \"... is not valid JSON", "")]
o.append(console(96, enp.top + enp.h + 30, 1000, cnp, 22, rise(2)))
tm, th, tly = term(96, enp.top + enp.h + 30 + con_h(cnp, 1000, 22) + 24, 1000, [("cmd", "uv run python -m http.server 8000"), ("out", "Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ..."), ("dim", "(요청 줄이 하나도 안 찍혀요)")], 21, "터미널 · cafe-server", fade(3))
o.append(tm)
o.append(note(1200, 196, 620, "Vite는 모르는 주소에는 앱의 index.html을 돌려줘요. 그 HTML이 JSON 자리에 온 거예요.", INK, 28, rise(4)))
o.append(note(1200, 380, 620, "단서는 파이썬 터미널이에요. 요청 줄이 안 찍히면 요청이 8000번까지 가지 못한 거예요.", SUB, 28, rise(5)))
W("e_noproxy", o, "vite.config.ts에 proxy를 빠뜨려도 같은 Unexpected token '<' 오류가 나요. 이번에는 doctype이 소문자로 시작하는 Vite의 index.html이 와요. Vite는 모르는 주소를 받으면 앱의 첫 화면 HTML을 돌려주기 때문이에요. 이때 단서는 파이썬 터미널이에요. 요청 줄이 하나도 안 찍혀 있으면 요청이 8000번까지 가지 못한 거예요. 앞 장의 404와 구별하는 방법이에요." + CONS + SRV)

o = [sec("e_off")] + head(P5, "파이썬 서버가 꺼져 있으면 502가 와요")
bo = Browser(96, 196, 380, "e_off", h_css=380, y0=30)
o.append(bo.html())
o.append(sat_label(96, 196 + bo.h + 14, "서버가 꺼진 화면 (카드 없음)", GRAY, fade(1), 22))
dl = SH["e_off"]["dev"]
tm, th, tly = term(540, 196, 1280, [("out", dl[0]), ("err", dl[1])], 23, "터미널 · my-cafe (npm run dev)", fade(2))
o.append(tm)
o.append(box(2, 552, tly(1) - 21, 780, 42, RED, 4, 8))
cof = [("error", "Failed to load resource: the server responded with a status of 502 (Bad Gateway)", ""), ("error", "Uncaught (in promise) TypeError: Failed to execute 'json' on 'Response': Unexpected end of JSON input", "")]
o.append(console(540, 196 + th + 30, 1280, cof, 22, rise(3)))
CY = 196 + th + 30 + con_h(cof, 1280, 22) + 36
o.append(note(540, CY, 1280, "ECONNREFUSED는 \"연결을 거절당했어요\"라는 뜻이에요. 8000번에서 듣고 있는 서버가 없어요.", INK, 28, rise(4)))
o.append(note(540, CY + 80, 1280, "해결은 서버 터미널에서 uv run python -m http.server 8000을 다시 치는 거예요.", SUB, 28, rise(4)))
W("e_off", o, "파이썬 서버를 켜지 않았거나 꺼졌으면 앱은 빈 화면이 돼요. Vite가 8000번에 다녀오려 했지만 연결을 거절당해서 Bad Gateway라는 502 번호를 돌려줘요. 앱을 켠 터미널에 http proxy error와 ECONNREFUSED가 찍히고, Console에는 502와 Unexpected end of JSON input이 나와요. 서버 터미널에서 uv run python -m http.server 8000을 다시 치면 고쳐져요. 이런 때 빈 화면 대신 안내를 보여 주는 방법은 다음 챕터에서 배워요." + CONS + SRV)

# =====================================================================================================================
# Part 6: real situations
# =====================================================================================================================
P6 = "6. 실제 상황"
o = [sec("x_price")] + head(P6, "menus.json의 숫자만 고치고 새로고침해요")
ex1 = Ed(96, 196, 1100, JSON_PRICE, fname="menus.json", fs=26, start=1, path="cafe-server › api › menus.json", lang="JSON")
o.append(ex1.html())
o.append(ex1.tint(1, 1, 1, FETC, 0.30))
o.append(note(96, ex1.top + ex1.h + 36, 1100, "아메리카노의 4500을 4300으로 고쳤어요. 저장하고 브라우저를 새로고침하면 끝이에요.", INK, 30, rise(2)))
o.append(note(96, ex1.top + ex1.h + 120, 1100, "앱 코드(MenuList, MenuCard, App)는 한 글자도 안 바뀌었어요.", SUB, 28, rise(3)))
bx1 = Browser(1280, 196, 540, "ok_price", h_css=420, y0=30)
o.append(bx1.html())
p4300 = next(x for x in dom("ok_price")["p"] if x["text"].startswith("4300"))
o.append(box(4, *bx1.rect(p4300["rect"], 6), FETC, 4, 10))
W("x_price", o, "첫 번째 실제 상황이에요. 사장님이 아메리카노 값을 바꾸고 싶어요. menus.json에서 4500을 4300으로 고치고 저장해요. 앱을 켜 둔 브라우저를 새로고침하면 4300원이 보여요. 앱 코드는 한 글자도 안 고쳤어요. 이게 메뉴를 코드 밖으로 뺀 이유예요." + SHOT + SRV)

o = [sec("x_add")] + head(P6, "한 줄을 더하면 카드가 한 장 늘어요")
ex2 = Ed(96, 196, 1180, JSON_NEW, fname="menus.json", fs=22, start=1, path="cafe-server › api › menus.json", lang="JSON")
o.append(ex2.html())
o.append(ex2.tint(1, 5, 1, PYC, 0.30))
o.append(tag(ex2.end(5) + 24, ex2.cy(5), "새 메뉴", PYC, 1, 24, w=200))
o.append(ex2.tint(1, 4, 1, FETC, 0.22))
o.append(tag(ex2.end(4) + 24, ex2.cy(4), "앞 줄 끝에 쉼표", FETC, 1, 24, w=260))
o.append(note(96, ex2.top + ex2.h + 36, 1180, "id는 겹치지 않게 5번을 붙였어요. key로 쓰는 값이에요(87). 오른쪽은 새로고침한 화면의 맨 아래예요.", INK, 28, rise(2)))
bx2 = Browser(1340, 196, 440, "ok_new", h_css=440, y0=880)
o.append(bx2.html())
cards = dom("ok_new")["card"]
o.append(box(3, *bx2.rect(cards[-1]["rect"], 6), PYC, 4, 14))
W("x_add", o, "두 번째 실제 상황이에요. 새 메뉴 딸기라떼를 추가해요. menus.json에 한 줄을 더하되, 앞 줄 끝에 쉼표를 붙이는 걸 잊지 않아요. id는 겹치지 않게 5번을 붙여요. 새로고침하면 카드가 한 장 늘어요. 이번에도 앱 코드는 그대로예요." + SHOT + SRV)

o = [sec("x_search")] + head(P6, "88의 검색도 받아 온 메뉴로 그대로 돼요")
bs = Browser(96, 196, 480, "ok_search", h_css=560, y0=120)
o.append(bs.html())
inp = dom("ok_search")["input"][0]
o.append(box(1, *bs.rect(inp["rect"], 6), BRW, 4, 14))
ey = ed("ok", "components/MenuList.tsx", a=8, b=12, top=196, w=1180, fs=22, left=640)
o.append(ey.html())
for k, (nd, t_, c) in enumerate([("useState<Menu[]>([])", "서버에서 온 배열", FILEC), ("useState(\"\")", "입력창 글자", BRW), ("menus.filter", "거른 것", PYC)]):
    ii = ey.find(nd)
    o.append(ey.tint(2 + k, ii, 1, c, 0.26))
    o.append(tag(ey.end(ii) + 24, ey.cy(ii), t_, c, 2 + k, 24, w=300))
o.append(note(640, ey.top + ey.h + 40, 1180, "\"라\"를 치면 라떼와 딸기라떼가 남아요. 딸기라떼는 방금 JSON에 더한 메뉴예요.", INK, 28, rise(5)))
o.append(note(640, ey.top + ey.h + 130, 1180, "검색 코드는 88 그대로예요. 어디서 왔든 menus는 배열이라서 filter가 돼요.", SUB, 28, rise(5)))
W("x_search", o, "세 번째 실제 상황이에요. 88에서 만든 검색 기능이 서버에서 받아 온 메뉴에서도 그대로 돼요. 입력창에 라를 치면 라떼와 방금 JSON에 더한 딸기라떼가 남아요. menus가 어디서 왔든 배열이기만 하면 filter로 거를 수 있기 때문이에요. 검색 코드는 한 줄도 고치지 않았어요." + SHOT + SRV)

# =====================================================================================================================
# wrap-up
# =====================================================================================================================
o = [sec("trouble")] + head("막힐 때", "이 메시지가 보이면")
TR = [("Unexpected token '<', \"<!doctype \"... is not valid JSON", "proxy가 없어서 앱의 HTML이 왔어요", "vite.config.ts에 server.proxy를 적어요. 파이썬 터미널에 요청 줄이 안 찍혀요"),
      ("Unexpected token '<', \"<!DOCTYPE \"... is not valid JSON", "주소가 틀려서 404 페이지가 왔어요", "fetch 주소의 철자를 맞춰요"),
      ("blocked by CORS policy", "8000번 주소를 앱에서 바로 불렀어요", "fetch(\"/api/menus.json\")로 적고 proxy를 써요"),
      ("502 (Bad Gateway) · http proxy error · ECONNREFUSED", "파이썬 서버가 꺼져 있어요", "uv run python -m http.server 8000"),
      ("menus.filter is not a function", "res.json() 앞의 await가 빠졌어요", "await res.json()으로 고쳐요"),
      ("useEffect must not return anything besides a function", "useEffect(async () => ...)로 썼어요", "안에 async 함수를 만들어 불러요"),
      ("요청 줄이 끝없이 찍혀요", "fetch가 useEffect 밖에 있어요", "useEffect(() => { ... }, []) 안으로 옮겨요")]
rows_ = []
for k, (a_, b_, c_) in enumerate(TR):
    rows_.append(f'<div style="height:104px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:780px;box-sizing:border-box;padding-right:24px;font-family:{MONO};font-size:21px;font-weight:700;line-height:1.35;color:{RED}", e(a_))
                 + p(f"width:430px;box-sizing:border-box;padding-right:24px;font-size:25px;line-height:1.4;color:{SUB}", e(b_))
                 + p(f"flex:1;font-family:{SANS};font-size:24px;line-height:1.4;font-weight:700;color:{GR}", e(c_)) + '</div>')
o.append(f'<div{STAGGER(1, 60)} style="position:absolute;left:96px;top:196px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
W("trouble", o, "막혔을 때 보는 표예요. Unexpected token '<'가 보이면 JSON 자리에 HTML이 온 거예요. doctype이 소문자이면 proxy가 없는 것이고 대문자이면 주소가 틀린 거예요. 파이썬 터미널에 요청 줄이 찍히는지도 같이 봐요. CORS가 보이면 8000번 주소를 바로 부른 거예요. 502와 ECONNREFUSED는 파이썬 서버가 꺼진 거예요.")

o = [sec("recap")] + head("정리", "이럴 때 이렇게 해요")
RCP = [("메뉴를 코드 밖으로 빼고 싶어요", "파일과 서버", "uv run python -m http.server 8000", PYC),
       ("서버에 물어봐요", "await fetch", 'const res = await fetch("/api/menus.json");', FETC),
       ("받은 JSON을 배열로 읽어요", "await res.json", "const data = await res.json();", FETC),
       ("처음 한 번만 불러요", "useEffect와 []", "useEffect(() => { loadMenus(); }, []);", BRW),
       ("받은 걸 화면에 그려요", "setMenus", "setMenus(data);", BRW),
       ("포트가 달라서 막혀요", "proxy", '"/api": "http://localhost:8000"', VITE)]
rows_ = []
for k, (when, what, code_, c) in enumerate(RCP):
    rows_.append(f'<div style="height:84px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:620px;font-size:28px;color:{INK}", e(when)) + p(f"width:340px;font-size:28px;font-weight:700;color:{c}", e(what))
                 + p(f"flex:1;font-family:{MONO};font-size:24px;color:{SUB};white-space:pre", light(code_)) + '</div>')
o.append(f'<div{STAGGER(1, 70)} style="position:absolute;left:96px;top:200px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:760px;width:1728px;height:160px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:28px;padding:0 36px">'
         + p(f"font-size:28px;font-weight:700;color:{RC};white-space:nowrap", "89~92 한 줄로")
         + p(f"font-size:28px;line-height:1.45;color:{INK}", "함수를 넘겨 부모의 값을 바꾸던 앱이(89), 메뉴를 코드 밖의 서버에서 받아 와요(92). 느릴 때와 꺼졌을 때의 화면은 다음 챕터예요.") + '</div>')
W("recap", o, "오늘 배운 것을 언제 쓰는지로 정리해요. 메뉴를 코드 밖으로 빼고 싶으면 폴더에 menus.json을 두고 파이썬 서버로 열어요. 앱에서는 fetch로 주소를 부르고, res.json()으로 읽어요. 둘 다 await로 기다려요. 부르는 일은 useEffect 안에서 처음 한 번만 하고, 받은 값은 setMenus로 state에 담아요. 포트가 달라서 막히면 Vite의 proxy로 풀어요. 다음 챕터에서는 서버가 느리거나 꺼졌을 때 보여 줄 화면을 만들어요.")

o = [sec("cheatsheet", bg="#FFFFFF")] + head("한 장 요약", "서버에서 메뉴를 불러올 때 쓰는 줄")
CA = [("서버 폴더", "cafe-server/api/menus.json"), ("서버 켜기", "uv run python -m http.server 8000"), ("state", "const [menus, setMenus] = useState<Menu[]>([]);"),
      ("불러오기", "useEffect(() => {\n  async function loadMenus() {\n    const res = await fetch(\"/api/menus.json\");\n    const data = await res.json();\n    setMenus(data);\n  }\n\n  loadMenus();\n}, []);")]
CB = [("vite.config.ts", "server: {\n  proxy: {\n    \"/api\": \"http://localhost:8000\",\n  },\n},"), ("확인", "브라우저로 localhost:8000/api/menus.json"),
      ("하지 않기", "useEffect(async () => ...)"), ("하지 않기", "컴포넌트 몸통에서 fetch 바로 부르기"), ("하지 않기", "res.json() 앞에 await 빼기")]


def sheet(x, title, color, rows):
    out = [p(f"position:absolute;left:{x}px;top:192px;font-size:32px;font-weight:900;color:{color}", title)]
    y = 250
    for k, (a_, b_) in enumerate(rows):
        hh = 80 + 30 * b_.count("\n")
        bad = a_ == "하지 않기"
        code = not ("브라우저로" in b_ or "컴포넌트 몸통" in b_ or "빼기" in b_)
        body = light(b_) if code and not bad else e(b_)
        out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:840px;height:{hh}px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                   + p(f"width:200px;flex:none;font-size:24px;font-weight:700;color:{SUB}", e(a_))
                   + p(f"flex:1;font-family:{MONO if code else SANS};font-size:21px;line-height:30px;color:{RED if bad else INK};white-space:pre", body) + '</div>')
        y += hh
    return out


o += sheet(96, "서버와 앱", PYC, CA)
o += sheet(984, "proxy, 확인, 하지 않기", VITE, CB)
W("cheatsheet", o, "서버에서 메뉴를 불러올 때 쓰는 줄을 한 장에 모았어요. 왼쪽은 서버 폴더와 켜는 명령, 앱의 state와 불러오기 코드예요. 오른쪽은 vite.config.ts의 proxy와 주소로 먼저 확인하는 방법, 하지 않을 일 세 가지예요. 막히면 앞 장의 오류 표와 함께 봐요.")

# ---------- order and toc ----------
PARTS = [("Lightbulb", BRW, "메뉴를 서버로", "why", "pyjson"), ("PaperPlane", FETC, "fetch와 async/await", "fetch1", "fetch3"),
         ("Key", PYC, "React에서 불러오기", "state", "result"), ("Users", VITE, "CORS와 proxy", "cors", "proxy"),
         ("Warning", RED, "오류와 함정", "e_loop", "e_off"), ("Star", TEAL, "실제 상황", "x_price", "x_search")]
SECTIONS["p1"] = {"description": "메뉴를 서버로", "start": "why"}
SECTIONS["p2"] = {"description": "fetch와 async/await", "start": "fetch1"}
SECTIONS["p3"] = {"description": "React에서 불러오기", "start": "state"}
SECTIONS["p4"] = {"description": "CORS와 proxy", "start": "cors"}
SECTIONS["p5"] = {"description": "오류와 함정", "start": "e_loop"}
SECTIONS["p6"] = {"description": "실제 상황", "start": "x_price"}
SECTIONS["wrap"] = {"description": "정리", "start": "trouble"}
want = ["cover", "toc", "why", "why2", "big", "pyserver", "pyjson", "fetch1", "fetch2", "fetch3", "state", "effect", "asyncfx", "strict", "result",
        "cors", "origin", "proxy", "e_loop", "e_noawait", "e_404", "e_noproxy", "e_off", "x_price", "x_add", "x_search", "trouble", "recap", "cheatsheet"]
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
    f.write("\n".join(t) + "\n<aside>" + e("1파트는 메뉴 가격 하나를 바꾸려고 앱 코드를 여는 장면에서 시작해서, 메뉴를 파이썬 서버의 menus.json으로 빼는 큰 그림을 보고 서버를 켜요. 2파트는 브라우저 없이 node로 fetch와 async await를 먼저 써 봐요. 3파트는 이 모양을 MenuList의 useEffect에 넣어서 앱이 서버에서 메뉴를 받게 해요. 4파트는 포트가 달라서 막히는 CORS를 한 장으로 보고 Vite proxy로 풀어요. 5파트는 자주 나는 오류 다섯 가지를 읽어요. 6파트는 가격 바꾸기, 메뉴 더하기, 검색으로 마무리해요. 로딩 화면과 오류 화면은 다음 챕터예요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-09T05:00:00Z"}, "lists": "js", "title": "React 13: 서버에서 메뉴 불러오기", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
