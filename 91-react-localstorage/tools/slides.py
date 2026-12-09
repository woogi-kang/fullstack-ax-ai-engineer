# Slides of deck 91, cover to part 3. Run through gen.py, which defines the helpers.

# ---------- cover ----------
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#7DD3F0;letter-spacing:2px">풀스택 AI/AX 엔지니어 · 91</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">새로고침해도<br>장바구니 남기기</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">state는 메모리에 있어요<br>브라우저 서랍(localStorage)에 넣어 두면 남아요</p>']
cov.append(nbox(1180, 250, 520, 150, "state", "#7FA6F2", "cart · 3잔", 2, fill="#252C3A", subc="#C9D2E3", tid="cov-a"))
cov.append(nbox(1180, 560, 520, 150, "localStorage", "#E79A2C", 'cart = "[{…}]"', 2, fill="#252C3A", subc="#C9D2E3", tid="cov-b"))
cov.append(SVG.format(a=fade(3), d='<path d="M1440,405 L1440,555" stroke="#E79A2C" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M1422,535 L1440,556 L1458,535" stroke="#E79A2C" stroke-width="5" fill="none" stroke-linecap="round"/>'))
cov.append(label(1440, 480, "저장", "#E79A2C", 3, 28, bg=INK))
cov.append(p(f"position:absolute;left:1180px;top:750px;width:520px;text-align:center;font-family:{MONO};font-size:26px;color:#8D97AA", "F5 를 눌러도 서랍은 그대로", fade(4)))
W("cover", cov, "오늘은 새로고침해도 장바구니가 남도록 만들어요. 89에서 만든 카페 앱은 장바구니를 App의 state에 두었어요. state는 메모리에 있어서 새로고침하면 사라져요. 브라우저에는 localStorage라는 서랍이 있어요. 값을 글자로 넣어 두면 새로고침해도, 탭을 닫았다 열어도 남아요. 오늘은 Console에서 서랍 쓰는 법을 먼저 보고, 88에서 배운 useEffect로 장바구니를 저장하고 불러와요. 이 덱은 수업 내용을 복습하도록 정리했어요.")
ORDER.append("toc")

P1 = "1. 왜 필요한가"
BX, BW = 1340, 480

# ---------- why ----------
o = [sec("why")] + head(P1, "담아 두고 F5를 눌렀더니 장바구니가 비었어요")
b1 = Browser(96, 200, 640, "base89_added", h_css=520, url="localhost:5173")
b2 = Browser(1184, 200, 640, "base89_reload", h_css=520, url="localhost:5173")
o.append(b1.html())
o.append(b2.html(extra=""))
o.append(box(1, *b1.rect(bar("base89_added"), 6), MEM, 5, 14))
o.append(box(3, *b2.rect(bar("base89_reload"), 6), RED, 5, 14))
o.append(label(416, 200 + b1.h + 40, "아메리카노 2잔 + 모카 1잔", MEM, 1, 30, mono=False))
o.append(label(1504, 200 + b2.h + 40, "새로고침 뒤, 0잔", RED, 3, 30, mono=False))
o.append(p(f"position:absolute;left:800px;top:{200 + 56 + 150}px;width:320px;text-align:center;font-family:{MONO};font-size:44px;font-weight:900;color:{INK}", "F5", fade(2)))
o.append(arrow(780, 200 + 56 + 250, 1150, 200 + 56 + 250, GRAY, 2, 6, 22))
o.append(why("화면을 닫았다 열어도 담은 메뉴가 남아야 손님이 편해요. state만으로는 그게 안 돼요.", 4))
W("why", o, "89에서 만든 카페 앱이에요. 아메리카노 2잔과 모카 1잔을 담았더니 머리말에 장바구니 3잔이라고 떠요. 여기서 새로고침을 눌러 보세요. 장바구니가 0잔으로 돌아가요. 손님이 실수로 탭을 닫거나 새로고침해도 담은 메뉴가 남아 있으면 좋겠어요. useState로는 안 돼요. state는 지금 열린 페이지의 메모리에만 있고, 새로고침하면 페이지가 처음부터 다시 실행되기 때문이에요." + SHOT, ("p1", "왜 필요한가"))

# ---------- memory vs drawer ----------
o = [sec("big")] + head(P1, "state는 메모리에 있고, 서랍은 브라우저에 남아요")
o.append(nbox(120, 230, 700, 380, "", MEM, None, 1, fs=30))
o.append(p(f"position:absolute;left:150px;top:250px;font-size:32px;font-weight:900;color:{MEM}", "페이지 (메모리)", fade(1)))
o.append(nbox(190, 330, 560, 120, "cart state", MEM, "아메리카노 2 · 모카 1", 1, fs=30, tid="big-state"))
o.append(p(f"position:absolute;left:150px;top:490px;width:620px;font-size:26px;line-height:1.5;color:{SUB};word-break:keep-all", "F5를 누르면 페이지가 새로 시작돼서 사라져요", fade(3)))
o.append(nbox(1100, 230, 700, 380, "", DRAWER, None, 2, fs=30))
o.append(p(f"position:absolute;left:1130px;top:250px;font-size:32px;font-weight:900;color:{DRAWER}", "브라우저 서랍 (localStorage)", fade(2)))
o.append(nbox(1170, 330, 560, 120, 'cart', DRAWER, '"[{…}]"  (글자)', 2, fs=30, tid="big-drawer"))
o.append(p(f"position:absolute;left:1130px;top:490px;width:640px;font-size:26px;line-height:1.5;color:{SUB};word-break:keep-all", "F5를 눌러도, 탭을 닫아도 남아요", fade(3)))
o.append(arrow(830, 380, 1090, 380, DRAWER, 4, 6, 22))
o.append(label(960, 340, "저장", DRAWER, 4, 28, mono=False))
o.append(arrow(1090, 470, 830, 470, EFF, 5, 6, 22, dash=True))
o.append(label(960, 510, "불러오기", EFF, 5, 28, mono=False))
o.append(tag(96, 760, "오늘 할 일: 바뀔 때 서랍에 저장하고, 페이지가 열릴 때 서랍에서 꺼내 와요", INK, 6, 32, lead=False))
o.append(p(f"position:absolute;left:96px;top:830px;font-size:26px;color:{SUB}", "15의 딕셔너리처럼 이름(키)을 붙여서 넣고 이름으로 꺼내요", fade(6)))
W("big", o, "오늘의 큰 그림이에요. 왼쪽은 지금 열린 페이지의 메모리예요. useState로 만든 cart가 여기 있어요. 새로고침하면 페이지가 처음부터 다시 실행되니까 이 값은 사라져요. 오른쪽은 브라우저가 들고 있는 서랍, localStorage예요. 이름과 값을 짝으로 넣어 두면 새로고침해도 남아요. 그래서 cart가 바뀔 때마다 서랍에 저장하고, 페이지가 열릴 때 서랍에서 꺼내 와서 처음 값으로 쓰면 돼요. 서랍 이름은 15에서 배운 딕셔너리의 키와 같다고 생각하면 쉬워요.")

# ---------- localStorage facts ----------
o = [sec("facts")] + head(P1, "localStorage는 글자만 넣는 브라우저 서랍이에요")
facts = [("Key", "이름과 글자 한 짝", '"cart" → "[{…}]"', "15의 딕셔너리처럼 키로 넣고 키로 꺼내요"),
         ("Lock", "글자만 들어가요", '3 → "3"', "숫자나 배열은 글자로 바꿔서 넣어요"),
         ("Clock", "닫아도 남아요", "탭, 창, 컴퓨터를 꺼도", "지우기 전까지 이 브라우저에 있어요"),
         ("Globe", "내 브라우저에만 있어요", "서버에 안 가요", "다른 기기에서는 안 보여요")]
for k, (ic, t1, code, sub) in enumerate(facts):
    x = 96 + k * 440
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:{x}px;top:230px;width:410px;height:440px;box-sizing:border-box;border-radius:18px;background:#FFFFFF;border:3px solid {LINE};padding:36px 30px;display:flex;flex-direction:column;gap:22px">'
             f'<x-icon name="{ic}" style="width:64px;height:64px;color:{DRAWER}"></x-icon>'
             + p(f"font-size:36px;font-weight:900;line-height:1.25;color:{INK};word-break:keep-all", t1)
             + p(f"font-family:{MONO};font-size:26px;line-height:1.4;font-weight:700;color:{DRAWER};word-break:keep-all", e(code))
             + p(f"font-size:26px;line-height:1.5;color:{SUB};word-break:keep-all", sub) + '</div>')
o.append(why("서버를 안 만들어도 브라우저 혼자 기억할 수 있어서 가장 작은 저장 방법이에요.", 5))
W("facts", o, "localStorage의 특징 네 가지예요. 하나, 이름과 글자 값이 한 짝이에요. 딕셔너리 키와 비슷해요. 둘, 글자만 들어가요. 숫자 3을 넣으면 글자 3이 돼요. 배열이나 객체는 글자로 바꿔야 해요. 셋, 탭이나 창을 닫아도 지우기 전까지 남아요. 넷, 내 브라우저 안에만 있어요. 서버에 올라가지 않으니 다른 컴퓨터에서는 안 보여요. 서버에 저장하는 방법은 다음 챕터에서 배워요.")

# =====================================================================================================================
# Part 2: the five lines in the Console
# =====================================================================================================================
P2 = "2. 서랍 쓰는 법 (Console)"
A = SH["api"]["evals"]
A2 = SH["api2"]["evals"]


def rows_of(ev, idx):
    return [(ev[i]["code"], ev[i]["result"]) for i in idx]


o = [sec("setget")] + head(P2, "넣고 꺼내요: setItem과 getItem")
o.append(repl(96, 220, 1100, rows_of(A, [0, 1]), 30))
o.append(tag(1230, 322, "setItem(이름, 값): 넣어요", DRAWER, 1, 30, lead=False))
o.append(tag(1230, 430, "getItem(이름): 꺼내요", EFF, 2, 30, lead=False))
o.append(p(f"position:absolute;left:96px;top:520px;width:1100px;font-size:30px;line-height:1.6;color:{INK};word-break:keep-all", "넣을 때는 돌려주는 값이 없어서 <b>undefined</b>, 꺼내면 넣어 둔 글자가 와요.", fade(3)))
o.append(apptab(96, 640, 1100, {"cart": "latte"}, 26))
o.append(tag(1230, 720, "F12 Application 탭에서도 보여요", GRAY, 4, 26, lead=False))
o.append(why("이름만 같으면 다른 줄, 다른 파일에서도 같은 서랍을 열어요. 그래서 이름을 정해 두는 게 중요해요.", 5))
W("setget", o, "Console에 두 줄만 쳐 볼게요. localStorage.setItem에 이름과 값을 주면 서랍에 넣어요. 넣는 동작은 돌려주는 값이 없어서 Console에는 undefined가 나와요. localStorage.getItem에 같은 이름을 주면 넣어 둔 글자가 나와요. 글자는 작은따옴표로 보여요. F12의 Application 탭을 열면 같은 값이 키와 값 표로 보여요." + CONS + APPT)

o = [sec("missing")] + head(P2, "없는 이름은 null이고, removeItem은 빼요")
o.append(repl(96, 220, 1100, rows_of(A, [2, 6, 7]), 30))
o.append(tag(1230, 322, "없는 이름: 오류가 아니라 null", RED, 1, 30, lead=False))
o.append(tag(1230, 430, "removeItem(이름): 서랍에서 빼요", DRAWER, 2, 30, lead=False))
o.append(tag(1230, 538, "뺀 뒤에는 다시 null", RED, 3, 30, lead=False))
o.append(p(f"position:absolute;left:96px;top:650px;width:1500px;font-size:32px;line-height:1.6;color:{INK};word-break:keep-all", "첫 방문 손님은 서랍이 비어 있어요. 꺼냈을 때 null일 수 있다고 늘 생각해요.", fade(4)))
o.append(why("null은 값이 없다는 뜻이에요(66). 없는데도 글자처럼 쓰면 나중에 오류가 나요.", 5))
W("missing", o, "서랍에 없는 이름을 getItem하면 오류가 나지 않고 null이 와요. 66에서 배운 null이에요. 앱을 처음 여는 손님은 서랍이 비어 있으니, 꺼낸 값이 null일 수 있다는 걸 늘 생각해야 해요. removeItem에 이름을 주면 그 짝을 서랍에서 빼요. 뺀 뒤에 다시 getItem하면 null이에요." + CONS)

o = [sec("stronly")] + head(P2, "숫자를 넣어도 글자로 나와요")
o.append(repl(96, 220, 1100, rows_of(A, [3, 4, 5]), 30))
o.append(tag(1230, 322, "숫자 3을 넣었어요", INK, 1, 30, lead=False))
o.append(tag(1230, 430, "꺼내면 '3' (글자)", RED, 2, 30, lead=False))
o.append(tag(1230, 538, "typeof가 string이에요", RED, 3, 30, lead=False))
o.append(p(f"position:absolute;left:96px;top:620px;width:1500px;font-size:32px;line-height:1.6;color:{INK};word-break:keep-all", "서랍에는 글자만 들어가요. 꺼낸 3에 1을 더하면 <b>'3' + 1</b> 이라서 계산이 어긋나요(67).", fade(4)))
o.append(why("서랍이 글자만 받아야 어떤 브라우저에서도 같은 방식으로 저장할 수 있어요.", 5))
W("stronly", o, "숫자 3을 setItem으로 넣어 봤어요. 그런데 getItem으로 꺼내면 숫자가 아니라 글자 3이에요. typeof를 찍어 보면 string이에요. 서랍에는 글자만 들어가요. 그래서 꺼낸 값으로 계산하려면 Number로 바꿔야 해요. 67에서 본 것처럼 글자 3에 1을 더하면 4가 아니라 31이 돼요." + CONS)

o = [sec("objstr")] + head(P2, "배열이나 객체를 그냥 넣으면 망가져요")
o.append(repl(96, 220, 1100, rows_of(A2, [0, 1, 2, 3]), 30))
o.append(tag(1230, 322, "배열을 그냥 넣어요", INK, 1, 30, lead=False))
o.append(tag(1230, 430, "[object Object]", RED, 2, 30, lead=False))
o.append(tag(1230, 538, "객체도 마찬가지예요", INK, 3, 30, lead=False))
o.append(tag(1230, 646, "[object Object]", RED, 4, 30, lead=False))
o.append(p(f"position:absolute;left:96px;top:760px;width:1500px;font-size:32px;line-height:1.6;color:{INK};word-break:keep-all", "72에서 본 그 글자예요. 안에 든 내용은 이미 사라졌어요.", fade(5)))
W("objstr", o, "배열이나 객체를 setItem에 그냥 넣으면 어떻게 될까요? 서랍이 글자만 받으니 자바스크립트가 알아서 글자로 바꾸는데, 그 결과가 object Object예요. 72에서 객체를 글자에 붙였을 때 본 그 글자예요. 안에 들어 있던 이름과 잔 수는 이미 사라졌어요. 배열은 더 헷갈리는데, 객체가 하나일 때 같은 글자가 나와요. 그래서 넣기 전에 JSON.stringify로 제대로 된 글자로 바꿔야 해요." + CONS)

o = [sec("json")] + head(P2, "JSON 글자로 바꿔 넣고, parse로 되돌려요")
o.append(repl(96, 220, 1100, rows_of(A2, [4, 5, 6, 7]), 30))
o.append(tag(1230, 322, "stringify: 객체 → JSON 글자", DRAWER, 1, 30, lead=False))
o.append(tag(1230, 465, "글자로 바꿔서 서랍에", DRAWER, 2, 30, lead=False))
o.append(tag(1230, 590, "parse: JSON 글자 → 객체", EFF, 3, 30, lead=False))
o.append(tag(1230, 700, "typeof가 object예요", EFF, 4, 30, lead=False))
# flow
fx = [(120, "객체 / 배열", MEM), (560, "JSON 글자", DRAWER), (1000, "서랍", DRAWER), (1440, "JSON 글자", DRAWER)]
yy = 760
for k, (x, t, c) in enumerate(fx):
    o.append(nbox(x, yy, 320, 90, t, c, None, 5 + k // 2, fs=26))
o.append(arrow(442, yy + 45, 556, yy + 45, DRAWER, 5, 5, 18))
o.append(label(499, yy - 16, "stringify", DRAWER, 5, 22, bg="#F6F5F1"))
o.append(arrow(882, yy + 45, 996, yy + 45, DRAWER, 5, 5, 18))
o.append(label(939, yy - 16, "setItem", DRAWER, 5, 22))
o.append(arrow(1322, yy + 45, 1436, yy + 45, EFF, 6, 5, 18))
o.append(label(1379, yy - 16, "getItem", EFF, 6, 22))
o.append(nbox(1440, yy + 130, 320, 90, "객체 / 배열", MEM, None, 6, fs=26))
o.append(arrow(1600, yy + 94, 1600, yy + 126, EFF, 6, 5, 18))
o.append(label(1700, yy + 112, "parse", EFF, 6, 22))
o.append(why("글자로 바꿔 넣고 되돌려 꺼내는 한 쌍이 필요해요. 72에서 파일과 서버가 글자만 읽는다고 했던 것과 같아요.", 7))
W("json", o, "72에서 배운 JSON이 여기서 다시 쓰여요. 객체나 배열을 JSON.stringify로 JSON 글자로 바꿔서 setItem으로 넣어요. 꺼낼 때는 getItem으로 글자를 가져와서 JSON.parse로 다시 객체나 배열로 되돌려요. 되돌린 값의 typeof는 object예요. 넣을 때 stringify, 꺼낼 때 parse. 이 한 쌍을 늘 같이 기억해 두세요." + CONS)

o = [sec("apptab")] + head(P2, "F12 Application 탭에서 서랍을 볼 수 있어요")
lsx = SH["api2"]["ls"]
ap = apptab(96, 220, 1500, lsx, 30, hl="cart")
o.append(ap)
o.append(p(f"position:absolute;left:96px;top:480px;width:1500px;font-size:32px;line-height:1.7;color:{INK};word-break:keep-all", "1. F12를 눌러요  2. Application 탭을 골라요  3. 왼쪽에서 Local Storage를 열어요", fade(1)))
o.append(p(f"position:absolute;left:96px;top:620px;width:1500px;font-size:32px;line-height:1.7;color:{INK};word-break:keep-all", "코드가 저장을 제대로 했는지 눈으로 확인하는 가장 빠른 방법이에요.", fade(2)))
o.append(p(f"position:absolute;left:96px;top:720px;width:1500px;font-size:28px;line-height:1.7;color:{SUB};word-break:keep-all", "표에서 값을 더블클릭해서 고칠 수도 있고, 행을 골라 Delete로 지울 수도 있어요.", fade(3)))
W("apptab", o, "서랍 안을 눈으로 보고 싶으면 F12를 누르고 Application 탭을 열어요. 왼쪽 목록에서 Local Storage 아래의 주소를 고르면 키와 값 표가 나와요. 위의 표는 방금 Console에서 JSON 글자로 넣은 값이에요. 코드가 저장을 제대로 했는지 확인할 때 가장 빠른 방법이에요. 값을 더블클릭해서 고치거나 행을 골라 지울 수도 있어요. 뒤에서 일부러 값을 망가뜨릴 때도 이 방법을 써요." + APPT)

# =====================================================================================================================
# Part 3: useEffect review
# =====================================================================================================================
P3 = "3. useEffect 다시 보기"
EL = SH["eff_load"]
o = [sec("deps")] + head(P3, "대괄호에 따라 언제 실행되는지가 달라요")
ee = edr("eff", "App.tsx", "useEffect(() => {", "[cart]);", top=210, w=980, fs=26)
o.append(ee.html())
for k, (nm, col) in enumerate([("매번 (대괄호 없음)", MAG), ("처음 한 번 []", EFF), ("cart가 바뀔 때 [cart]", MEM)]):
    pass
ln = [i for i, l in enumerate(ee.lines) if l.strip().startswith("}")]
o.append(dtag(ee, ln[0], "대괄호 없음: 그릴 때마다", MAG, 1, 26))
o.append(dtag(ee, ln[1], "[]: 처음 한 번", EFF, 2, 26))
o.append(dtag(ee, ln[2], "[cart]: cart가 바뀔 때", MEM, 3, 26))
rows = con_rows("eff_load", "eff")
o.append(console(1230, 210, 590, rows, 24, rise(4)))
o.append(tag(1230, 210 + 48 + 7 * 58 + 56, "처음 열었을 때 Console이에요", INK, 4, 26, lead=False))
o.append(p(f"position:absolute;left:96px;top:{ee.top + ee.h + 36}px;width:1100px;font-size:28px;line-height:1.6;color:{SUB};word-break:keep-all", "그런데 A, B, C가 두 번씩 찍혀요. 왜일까요?", fade(5)))
W("deps", o, "88에서 배운 useEffect의 세 가지 모양을 다시 봐요. 대괄호를 아예 안 쓰면 그릴 때마다 실행돼요. 빈 대괄호는 처음 한 번만이에요. cart가 들어 있으면 cart가 바뀔 때 실행돼요. 오른쪽 Console은 처음 열었을 때 실제로 찍힌 줄이에요. A, B, C가 모두 한 번씩 찍히는데, 그런 줄이 두 번씩 나와요." + PRET + CONS)

o = [sec("strict")] + head(P3, "개발 서버는 일부러 effect를 한 번 더 실행해요")
rows1 = con_rows("eff_load", "eff")
o.append(console(96, 210, 640, rows1, 26))
o.append(outline(1, 96, 210 + 48, 640, 3 * 58 + 6, MEM, 4, 8))
o.append(outline(2, 96, 210 + 48 + 3 * 58 + 6, 640, 3 * 58 + 6, MAG, 4, 8))
o.append(tag(760, 210 + 48 + 90, "처음 실행", MEM, 1, 30, lead=False))
o.append(tag(760, 210 + 48 + 90 + 3 * 58 + 6, "한 번 더 실행", MAG, 2, 30, lead=False))
o.append(p(f"position:absolute;left:1000px;top:210px;width:820px;font-size:32px;line-height:1.6;color:{INK};word-break:keep-all", "StrictMode(82의 main.tsx)가 개발 중에만 effect를 한 번 지웠다 다시 켜 봐요.", fade(3)))
o.append(p(f"position:absolute;left:1000px;top:420px;width:820px;font-size:32px;line-height:1.6;color:{INK};word-break:keep-all", "effect가 두 번 실행돼도 문제없는지 미리 확인하는 장치예요.", fade(4)))
o.append(p(f"position:absolute;left:1000px;top:620px;width:820px;font-size:32px;line-height:1.6;font-weight:700;color:{RED};word-break:keep-all", "이 두 번이 곧 보게 될 함정의 원인이에요.", fade(5)))
o.append(why("만든 effect가 두 번 불려도 결과가 같은지 개발 중에 미리 시험해 볼 수 있어요.", 6))
W("strict", o, "Console의 첫 세 줄은 처음 실행이고, 아래 세 줄은 한 번 더 실행이에요. 82에서 본 main.tsx의 StrictMode가 개발 서버에서만 effect를 한 번 지웠다가 다시 켜 봐서 그래요. 두 번 실행돼도 문제가 없는지 개발 중에 미리 확인하려는 장치예요. 실제 배포한 화면에서는 한 번만 실행돼요. 그런데 이 두 번이 오늘 곧 만날 함정의 원인이 돼요. 기억해 두세요." + CONS)
