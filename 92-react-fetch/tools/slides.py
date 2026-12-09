# Slides of deck 92, cover to part 3. Run through gen.py, which defines the helpers.
JSON_DEF = ['[', '  { "id": 1, "name": "아메리카노", "price": 4500, "soldOut": false },', '  { "id": 2, "name": "라떼", "price": 5000, "soldOut": true },',
            '  { "id": 3, "name": "모카", "price": 5500, "soldOut": false },', '  { "id": 4, "name": "녹차", "price": 4800, "soldOut": false }', ']']
JSON_PRICE = [l.replace("4500", "4300") for l in JSON_DEF]
JSON_NEW = JSON_DEF[:-2] + [JSON_DEF[-2] + ","] + ['  { "id": 5, "name": "딸기라떼", "price": 6000, "soldOut": false }', ']']
SRV = " 서버 요청 줄과 브라우저 화면은 파이썬 서버(uv run python -m http.server 8000)와 npm run dev를 실제로 켜고 Chromium으로 찍은 값이에요(글꼴은 리눅스의 나눔고딕이라 수강생 화면과 조금 달라요)."
NODEN = " 출력은 Node 26.14.0에서 node main.js를 실제로 실행한 결과예요."
SRVLINE = lambda t: t.replace("127.0.0.1 - - ", "127.0.0.1 - - ")


def cut(l):
    return l


# =====================================================================================================================
# cover
# =====================================================================================================================
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#7DD3F0;letter-spacing:2px">풀스택 AI/AX 엔지니어 · 92</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">서버에서<br>메뉴 불러오기</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">메뉴는 서버의 파일에 두고<br>앱은 fetch로 받아 와요</p>']
cov.append(nbox(1180, 190, 560, 130, "React 앱", "#7FA6F2", "localhost:5173", 2, fill="#252C3A", subc="#C9D2E3"))
cov.append(nbox(1180, 560, 560, 130, "파이썬 서버", "#5BC48A", "localhost:8000", 2, fill="#252C3A", subc="#C9D2E3"))
cov.append(arrow(1330, 560, 1330, 330, "#E79A2C", 3, 5, 20, dash=True))
cov.append(f'<svg viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible"><path id="cov-up" d="M1330,560 L1330,445" fill="none" stroke="none"/></svg>')
cov.append(arrow(1460, 330, 1460, 556, "#7FA6F2", 3, 5, 20))
cov.append(p(f"position:absolute;left:1230px;top:420px;width:200px;padding:8px 0;border-radius:12px;background:#2AA7A0;text-align:center;font-family:{MONO};font-size:26px;font-weight:700;color:{INK}", "menus.json", PATH(4, "cov-up", 1400)))
cov.append(p(f"position:absolute;left:1180px;top:760px;width:560px;text-align:center;font-family:{MONO};font-size:26px;color:#8D97AA", 'fetch("/api/menus.json")', fade(3)))
W("cover", cov, "오늘은 메뉴를 코드 밖의 파일로 빼고, React 앱이 서버에서 받아 오는 방법을 배워요. 89까지는 메뉴를 menu.ts 안에 적어 뒀어요. 이번에는 파이썬으로 간단한 서버를 켜서 menus.json을 내려 주고, 앱이 fetch로 그 파일을 불러와요. 포트가 달라서 생기는 CORS는 한 장으로만 보고, 자세한 건 백엔드에서 배워요. 느릴 때와 서버가 꺼졌을 때의 화면은 다음 챕터예요.")
ORDER.append("toc")

# =====================================================================================================================
# Part 1: menus move to a server
# =====================================================================================================================
P1 = "1. 메뉴를 서버로"
BX, BW = 1340, 480
o = [sec("why")] + head(P1, "아메리카노 값을 4300원으로 바꾸려면 앱 코드를 열어요")
ew = ed("base", "data/menu.ts", a=8, b=14, top=196, w=1180, fs=24)
o.append(ew.html())
o.append(ew.tint(1, 1, 1, FETC, 0.30))
o.append(tag(ew.end(1) + 24, ew.cy(1), "여기를 고쳐요", FETC, 1, 24))
o.append(note(96, ew.top + ew.h + 40, 1150, "메뉴 데이터가 menu.ts 안에 있어서, 값 하나를 바꿔도 앱 코드를 고치고 다시 올려야 해요.", INK, 30, rise(3)))
o.append(note(96, ew.top + ew.h + 120, 1150, "가게 사장님은 코드를 몰라요. 메뉴판은 사장님이 고칠 수 있는 파일이면 좋아요.", SUB, 28, rise(4)))
bp = Browser(BX, 196, BW, "base_price", h_css=470)
o.append(bp.html())
price = next(x for x in dom("base_price")["p"] if x["text"].startswith("4300"))
o.append(box(2, *bp.rect(price["rect"], 6), FETC, 4, 10))
o.append(tag(BX, 196 + bp.h + 30, "4300원으로 고친 앱", INK, 2, 28, lead=False))
W("why", o, "메뉴 가격 하나를 바꾸려면 앱 코드를 열어야 해요. 89까지는 메뉴를 src/data/menu.ts 안에 적어 뒀어요. 아메리카노를 4300원으로 바꾸면 menu.ts를 고치고 앱을 다시 올려야 해요. 가게 사장님이 코드를 몰라도 메뉴를 고칠 수 있으면 좋겠어요." + SHOT + PRET)

o = [sec("why2")] + head(P1, "메뉴를 앱 밖의 파일로 빼면 앱은 그대로예요")
# left: before, right: after
o.append(p(f"position:absolute;left:96px;top:196px;font-size:32px;font-weight:900;color:{GRAY}", "지금"))
o.append(nbox(96, 270, 700, 380, "my-cafe (앱)", BRW, None, 1, fs=34))
o.append(nbox(176, 420, 540, 130, "data/menu.ts", FILEC, "코드와 한 덩어리", 1, fs=32))
o.append(p(f"position:absolute;left:96px;top:690px;width:700px;font-size:28px;line-height:1.5;color:{SUB}", "메뉴를 고치면 앱도 고쳐요", fade(1)))
o.append(p(f"position:absolute;left:960px;top:196px;font-size:32px;font-weight:900;color:{FETC}", "오늘부터"))
o.append(nbox(960, 270, 360, 380, "my-cafe (앱)", BRW, None, 2, fs=30))
o.append(nbox(1460, 270, 360, 380, "cafe-server", PYC, None, 2, fs=30))
o.append(nbox(1500, 420, 280, 130, "menus.json", FILEC, None, 2, fs=28))
o.append(arrow(1330, 410, 1450, 410, FETC, 3, 5, 20))
o.append(arrow(1450, 520, 1330, 520, FETC, 4, 5, 20, dash=True))
o.append(label(1390, 360, "요청", FETC, 3, 24, mono=False))
o.append(label(1390, 570, "답", FETC, 4, 24, mono=False))
o.append(p(f"position:absolute;left:960px;top:690px;width:860px;font-size:28px;line-height:1.5;color:{INK}", "메뉴 파일만 고치면 앱은 그대로, 불러올 때마다 새 메뉴가 와요", fade(5)))
o.append(why("메뉴 같은 데이터는 코드와 따로 두면 고치는 사람과 고치는 때가 달라도 서로 부딪히지 않아요.", 6))
W("why2", o, "메뉴를 앱 밖의 파일로 빼요. 왼쪽이 지금이에요. 메뉴가 앱 코드와 한 덩어리라서 메뉴를 고치면 앱도 고쳐야 해요. 오른쪽이 오늘 만들 모양이에요. 메뉴는 서버의 menus.json에 두고, 앱은 필요할 때 서버에 요청해서 받아 와요. 메뉴 파일만 고치면 앱은 그대로예요.")

# big picture
o = [sec("big")] + head(P1, "브라우저가 Vite에 묻고, Vite가 파이썬 서버에 넘겨요")
NY, NH = 300, 180
nodes = [(96, "브라우저", ":5173 앱", BRW), (584, "Vite", ":5173 개발 서버", VITE), (1072, "파이썬 서버", ":8000", PYC), (1560, "menus.json", "api 폴더 안", FILEC)]
for k, (x, t, s, c) in enumerate(nodes):
    o.append(nbox(x, NY, 264, NH, t, c, s, 1 + k, fs=32))
for k in range(3):
    x1, x2 = nodes[k][0] + 264, nodes[k + 1][0]
    o.append(arrow(x1 + 4, NY + 60, x2 - 4, NY + 60, FETC, 5 + k, 5, 20, wipe=True))
    o.append(arrow(x2 - 4, NY + 130, x1 + 4, NY + 130, GRAY, 8 + k, 5, 20, dash=True, wipe=True))
o.append(p(f"position:absolute;left:96px;top:540px;width:1728px;font-size:30px;font-weight:700;color:{INK}", "오늘 할 일 네 가지", fade(11)))
steps = [("1", "파이썬 서버를 켜요", PYC), ("2", "fetch로 불러요", FETC), ("3", "useEffect에서 불러요", BRW), ("4", "proxy로 포트를 이어요", VITE)]
for k, (n, t, c) in enumerate(steps):
    x = 96 + k * 440
    o.append(p(f"position:absolute;left:{x}px;top:610px;width:410px;height:96px;box-sizing:border-box;border-radius:14px;background:#FFFFFF;border:3px solid {c};padding:0 20px;display:flex;align-items:center;font-size:28px;font-weight:700;color:{c};line-height:1.35", f"{n}. {t}", fade(12 + k)))
o.append(note(96, 800, 1728, "요청은 오른쪽으로 가고, 답(menus.json의 내용)은 왼쪽으로 돌아와요.", SUB, 28, rise(16)))
W("big", o, "오늘의 큰 그림이에요. 브라우저에서 앱이 /api/menus.json을 불러요. 이 요청은 먼저 Vite 개발 서버로 가요. Vite는 이 주소가 /api로 시작하는 걸 보고 8000번에서 켜 둔 파이썬 서버에 넘겨요. 파이썬 서버는 api 폴더의 menus.json을 찾아 내용을 돌려줘요. 답은 왔던 길로 되돌아가서 앱이 받아요. 오늘은 이 길을 네 걸음으로 만들어요. 파이썬 서버를 켜고, fetch로 불러 보고, useEffect에 넣고, 마지막으로 proxy로 Vite와 파이썬 서버를 이어요.")

# python server
o = [sec("pyserver")] + head(P1, "폴더 하나에 menus.json을 두고, 서버를 한 줄로 켜요")
ex, ys, exh = explorer(96, 196, 520, [(0, "cafe-server", "open", None, ""), (1, "api", "open", None, ""), (2, "menus.json", "file", FILEC, fade(1))], 28, "CAFE-SERVER")
o.append(ex)
tm, th, tly = term(680, 196, 1140, [("cmd", "cd ~/cafe-server"), ("cmd", "uv run python -m http.server 8000"),
                                    ("out", "Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ...")], 26, "터미널 · cafe-server")
o.append(tm)
o.append(tag(1290, tly(1), "이 폴더를 서버로 열어요", PYC, 2, 26))
o.append(tint(3, 1184, tly(1) - 19, 70, 38, PYC, 0.30))
o.append(note(680, 196 + th + 40, 1140, "8000은 서버의 문 번호(포트)예요. 이 터미널은 서버가 도는 동안 계속 열어 둬요.", INK, 28, rise(4)))
o.append(note(680, 196 + th + 130, 1140, "끄려면 이 터미널에서 Ctrl+C를 눌러요. 요청이 올 때마다 이 창에 한 줄씩 찍혀요.", SUB, 28, rise(5)))
o.append(why("파이썬에 이미 들어 있는 http.server로 폴더를 그대로 주소로 열어요. 따로 설치할 것도 코드도 없어요.", 6))
W("pyserver", o, "파이썬 서버는 한 줄이면 켜져요. cafe-server 폴더 안에 api 폴더를 만들고 그 안에 menus.json을 둬요. 터미널에서 그 폴더로 가서 uv run python -m http.server 8000을 쳐요. Serving HTTP on 0.0.0.0 port 8000이라고 나오면 켜진 거예요. 8000은 포트라고 부르는 서버의 문 번호예요. 31의 nginx가 폴더의 파일을 그대로 내주던 것과 같은 일이에요. 이 터미널은 서버가 도는 동안 닫지 않고 두어요." + NODEN.replace("출력은 Node 26.14.0에서 node main.js를 실제로 실행한 결과예요.", "출력은 uv 0.11과 Python 3.13으로 실제로 켠 결과예요."))

# the file in the browser
o = [sec("pyjson")] + head(P1, "브라우저로 주소를 열면 파일 내용이 그대로 와요")
ej = Ed(96, 196, 1100, JSON_DEF, fname="menus.json", fs=26, start=1, path="cafe-server › api › menus.json", lang="JSON")
o.append(ej.html())
o.append(ej.tint(1, 1, 1, FILEC, 0.30))
o.append(note(96, ej.top + ej.h + 30, 1100, "메뉴 하나가 한 줄이에요. 72에서 배운 JSON이고, 대괄호 안에 객체가 넷 있는 배열이에요.", SUB, 28, rise(2)))
bj = Browser(1230, 196, 594, "py_json", url="localhost:8000/api/menus.json", h_css=150)
o.append(bj.html())
o.append(box(3, *bj.rect((0, 40, 560, 100), 2), PYC, 4, 8))
sj = next(x for x in SH["py_json"]["server"])
tm, th, tly = term(96, ej.top + ej.h + 110, 1100, [("out", sj)], 22, "터미널 · cafe-server")
o.append(tm)
o.append(tag(96 + 40, tly(0) + 60, "서버 터미널에 요청 한 줄이 찍혀요: GET은 가져오기, 뒤의 200은 성공이에요", PYC, 4, 24, lead=False))
o.append(note(1230, 196 + bj.h + 30, 594, "앱이 부를 주소도 이 주소예요.", INK, 28, rise(5)))
W("pyjson", o, "서버를 켰으니 브라우저로 먼저 열어 봐요. 주소창에 localhost:8000/api/menus.json을 치면 파일 내용이 그대로 보여요. 앱도 이 주소로 같은 내용을 받아 와요. 서버를 켠 터미널에는 요청이 올 때마다 한 줄이 찍혀요. GET은 가져오겠다는 요청이고 200은 성공이라는 번호예요. menus.json은 72에서 배운 JSON이고, 메뉴 하나가 객체 하나인 배열이에요." + SRV)

# =====================================================================================================================
# Part 2: fetch and async/await in Node
# =====================================================================================================================
P2 = "2. fetch와 async/await"
o = [sec("fetch1")] + head(P2, "fetch는 주소를 부르고, 답이 오면 Response를 줘요")
n1 = NR["n1"]
en = Ed(96, 196, 1150, n1["code"].rstrip("\n").split("\n"), fname="main.js", fs=28, start=1, path="js-basics › main.js", lang="JS")
o.append(en.html())
i_f = en.find("await fetch")
o.append(en.boxw(1, i_f, 'fetch("http://localhost:8000/api/menus.json")', FETC))
o.append(en.under(2, i_f, "await", BRW))
i_s = en.find("res.status")
o.append(en.boxw(3, i_s, "res.status", PYC))
tm, th, tly = term(96, en.top + en.h + 30, 1150, [("cmd", "node main.js"), ("out", n1["out"])], 26, "터미널 · js-basics")
o.append(tm)
o.append(tag(96 + 200, tly(1), "200은 성공, ok는 true", PYC, 3, 26))
o.append(note(1290, 196, 530, "await는 78처럼 답이 올 때까지 이 줄에서 기다려요.", INK, 28, rise(2)))
o.append(note(1290, 330, 530, "res.status는 서버가 준 번호예요. 200이면 잘 왔다는 뜻이에요.", SUB, 28, rise(3)))
o.append(note(1290, 470, 530, "res.ok는 번호가 200번대면 true예요.", SUB, 28, rise(3)))
o.append(why("fetch는 브라우저와 Node에 이미 들어 있어서 따로 설치하지 않아요. 주소를 주면 답이 올 때까지 기다리는 Promise를 줘요.", 4))
W("fetch1", o, "fetch는 주소를 불러서 서버의 답을 받는 함수예요. 78에서 배운 대로 답이 올 때까지 시간이 걸려서 Promise를 돌려줘요. 그래서 앞에 await를 붙이고, await를 쓰는 함수는 async로 만들어요. 먼저 브라우저 없이 node main.js로 불러 봐요. res.status는 서버가 준 번호이고, res.ok는 그 번호가 200번대인지를 알려 줘요. 200 true가 나오면 잘 받은 거예요." + NODEN)

o = [sec("fetch2")] + head(P2, "res.json()도 기다려야 하는 Promise예요")
for k, (key, x, label_, c) in enumerate([("n2", 96, "await 없이", RED), ("n3", 984, "await로 기다려요", PYC)]):
    r_ = NR[key]
    lines_ = r_["code"].rstrip("\n").split("\n")
    ee = Ed(x, 250, 840, lines_, fname="main.js", fs=24, start=1, path="js-basics › main.js", lang="JS", attrs=fade(1 + 3 * k))
    o.append(p(f"position:absolute;left:{x}px;top:196px;font-size:32px;font-weight:900;color:{c}", label_, fade(1 + 3 * k)))
    o.append(ee.html())
    outl = [("cmd", "node main.js")] + [("ok" if key == "n3" else "err", l) for l in r_["out"].split("\n")]
    tm, th, tly = term(x, 250 + ee.h + 24, 840, outl, 24, "터미널 · js-basics", fade(2 + 3 * k))
    o.append(tm)
    if key == "n2":
        i_j = ee.find("res.json()")
        o.append(ee.boxw(2, i_j, "res.json()", RED))
    else:
        i_j = ee.find("await res.json()")
        o.append(ee.boxw(5, i_j, "await", PYC))
        o.append(ee.tint(5, ee.find("data[0]"), 1, PYC, 0.22))
o.append(note(96, 900, 1728, "답의 몸통(body)을 JSON으로 읽는 일도 시간이 걸려서 Promise를 줘요. 72의 JSON.parse와 같은 일이에요.", INK, 28, rise(6)))
W("fetch2", o, "res.json()도 await가 필요해요. 왼쪽처럼 await 없이 찍으면 Promise { <pending> }, 아직 끝나지 않은 약속이 나와요. 서버의 답은 먼저 도착하지만, 그 몸통을 JSON으로 읽는 일에도 시간이 걸려서 Promise를 돌려주기 때문이에요. 오른쪽처럼 await를 붙이면 메뉴 배열이 나와요. 4개이고 첫 메뉴는 아메리카노예요. 72의 JSON.parse와 같은 일인데, 파일 내용을 받아서 읽는 것이라 기다려야 해요." + NODEN)

o = [sec("fetch3")] + head(P2, "78에서 본 모양과 같아요")
rows3 = [("기다리는 함수", "await makeCoffee(\"라떼\")", "await fetch(\"/api/menus.json\")"),
         ("기다리는 대상", "진동벨 Promise", "서버의 답 Promise"),
         ("기다릴 수 있는 곳", "async function main()", "async function loadMenus()"),
         ("한 번 더", "(없음)", "await res.json()")]
o.append(p(f"position:absolute;left:96px;top:196px;width:380px;font-size:28px;font-weight:700;color:{GRAY}", ""))
o.append(p(f"position:absolute;left:480px;top:196px;font-size:30px;font-weight:900;color:{GRAY}", "78 동기와 비동기", fade(1)))
o.append(p(f"position:absolute;left:1180px;top:196px;font-size:30px;font-weight:900;color:{FETC}", "92 서버에서 받기", fade(1)))
rows_ = []
for k, (a_, b_, c_) in enumerate(rows3):
    rows_.append(f'<div style="height:140px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:384px;font-size:28px;font-weight:700;color:{SUB}", e(a_))
                 + p(f"width:700px;font-family:{MONO};font-size:25px;color:{GRAY};white-space:pre", light(b_) if "(" in b_ or "async" in b_ else e(b_))
                 + p(f"flex:1;font-family:{MONO};font-size:25px;color:{INK};white-space:pre", light(c_) if "(" in c_ else e(c_)) + '</div>')
o.append(f'<div{STAGGER(2, 80)} style="position:absolute;left:96px;top:250px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(note(96, 850, 1728, "기다려야 하는 일에는 await를 붙이고, await는 async 함수 안에서만 써요. 새로 배우는 건 주소와 res.json()뿐이에요.", INK, 30, rise(3)))
W("fetch3", o, "fetch는 78에서 배운 것과 같은 모양이에요. makeCoffee가 진동벨을 주던 자리에 fetch가 서버의 답을 줘요. 기다릴 때 await를 붙이고, await는 async 함수 안에서만 쓰는 것도 같아요. 새로 나온 것은 주소와 res.json() 하나예요. 이 모양을 useEffect 안으로 옮기면 React 앱이 서버에서 메뉴를 받아 와요.")
