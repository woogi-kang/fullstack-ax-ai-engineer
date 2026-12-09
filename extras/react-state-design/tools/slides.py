# Slides of the deck "React 번외 3: 상태 관리 설계", cover to part 3. Run through gen.py, which defines the helpers.
P1, P2, P3, P4, P5, P6, P7 = "1. 왜 필요한가", "2. 데이터의 집 다섯 곳", "3. 집 하나씩", "4. 한눈에 비교", "5. 함정", "6. 앱이 커지면", "7. 실제 상황"


def fed(state, f, picks, **kw):
    """An editor with folded code: picks are line indices of the file, None draws a fold (…) between them."""
    lines, nums = [], []
    src = L(state, f)
    for k in picks:
        if k is None:
            lines.append("…")
            nums.append("")
        else:
            lines.append(src[k])
            nums.append(k + 1)
    name = f.split("/")[-1]
    path = "my-cafe › src › " + " › ".join(f.split("/"))
    kw.setdefault("clip", True)
    kw.setdefault("min_fs", 17)
    left, top, w, fs = kw.pop("left", 96), kw.pop("top", 196), kw.pop("w", 1100), kw.pop("fs", 24)
    e_ = Ed(left, top, w, lines, fname=name, fs=fs, start=max(n for n in nums if n != ""), path=kw.pop("path", path), nums=nums, **kw)
    return e_


def idx(state, f, needle, nth=0):
    return [k for k, l in enumerate(L(state, f)) if needle in l][nth]


def crop_img(b, shot, y0, attrs=""):
    """Another screenshot drawn in browser b's picture area (same size), cut from y0 css px."""
    uri = img_uri(os.path.join(SHOTS, shot + ".png"), (0, int(y0 * 2), 1120, int((y0 + b.h_css) * 2)))
    return f'<img{attrs} src="{uri}" style="position:absolute;left:0;top:{BAR}px;width:{b.w}px;height:{b.h - BAR}px">'


def pt_at(b, y0, x, y):
    """Where css point (x, y) of a screenshot cut from y0 lands on the slide inside browser b."""
    return b.left + x * b.s, b.top + BAR + (y - y0) * b.s


def rect_at(b, y0, r, pad=6):
    x, y = pt_at(b, y0, r[0], r[1])
    return x - pad, y - pad, r[2] * b.s + 2 * pad, r[3] * b.s + 2 * pad


def urlbar(b):
    """(x, y, w, h) of the address pill of browser b."""
    return b.left + 20 + 3 * 16 + 2 * 10 + 14 + 10, b.top + 10, b.w - 132, 36


# =====================================================================================================================
# cover
# =====================================================================================================================
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#7DD3F0;letter-spacing:2px">풀스택 AI/AX 엔지니어 · React 번외 3</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:96px;font-weight:900;line-height:1.12;color:#F6F5F1">데이터는<br>어디에 둘까</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">상태 관리 설계:<br>다섯 질문으로 값의 집 찾기</p>']
CX = 1180
HOMES = [("컴포넌트 안", "#5BC48A", "지역 state", False), ("가까운 부모", "#7FA6F0", "끌어올린 state", False), ("주소 ?cat=커피", "#5CC6CF", "URL", False),
         ("localStorage", "#E7A84A", "이 브라우저의 서랍", False), ("서버", "#A996F0", "fetch로 받아요", False)]
for k, (t, c, sub, dash) in enumerate(HOMES):
    cov.append(nbox(CX, 150 + k * 140, 600, 112, t, c, sub, 2, fs=34, fill="#252C3A", subc="#C9D2E3", attrs=DELAY(k * 90), mono=False))
cov.append(nbox(CX, 150 + 5 * 140, 600, 92, "계산하는 값은 집이 없어요", "#9AA8BD", None, 3, fs=28, fill="#1D2330", dash=True, mono=False))
W("cover", cov, "이번 번외는 데이터를 어디에 둘지 정하는 법을 다뤄요. 88부터 93까지 카페 앱에 값이 하나씩 늘었어요. 카드의 잔 수, 장바구니, 서버에서 받은 메뉴, loading과 error, 검색어와 분류가 생겼어요. 수업에서는 그때마다 자리를 정해 줬지만, 왜 그 자리인지 나란히 놓고 본 적은 없었어요. 현업에서 React를 할 때 가장 오래 고민하는 것이 이 값을 누가 가져야 하나예요. 오른쪽 다섯 곳이 값이 사는 집이고, 맨 아래처럼 집이 필요 없는 값도 있어요. 끝나면 새 기능을 만들 때 다섯 질문으로 값의 자리를 스스로 정할 수 있어요.")
ORDER.append("toc")

# =====================================================================================================================
# Part 1: why
# =====================================================================================================================
o = [sec("why")] + head(P1, "합계를 state로 하나 더 두었더니 장바구니와 합계가 어긋나요")
e1 = fed("why_total", "App.tsx", [idx("why_total", "App.tsx", "useState(0)"), None, 17, 18, 19, None, 32, 33, 34], top=196, w=1020, fs=28)
o.append(e1.html())
i_s = e1.find("useState(0)")
o.append(e1.tint(1, i_s, 1, BAD, 0.22))
o.append(tag(e1.end(i_s) + 24, e1.cy(i_s), "합계를 따로 담아요", BAD, 1, 26))
i_a = e1.find("setTotal(")
o.append(e1.lsp(2, i_a, bar=GR))
o.append(tag(e1.end(i_a) + 24, e1.cy(i_a), "담을 때 더해요", GR, 2, 26))
i_r = e1.find("cart.filter")
o.append(e1.lsp(3, i_r, bar=BAD))
o.append(tag(e1.left + 40, e1.top + e1.h + 40, "뺄 때는 setTotal을 빠뜨렸어요", BAD, 3, 28, lead=False))
o.append(lspot_off(4))
Y0W = 892
bw = Browser(1184, 196, 640, "why_total", url=url("why_total"), h_css=290, y0=Y0W)
o.append(bw.html())
li = pr("why_total", "모카", "li")
o.append(underline(4, *[v for v in (pt_at(bw, Y0W, li[0], 0)[0], pt_at(bw, Y0W, li[0] + 150, 0)[0])], pt_at(bw, Y0W, 0, li[1] + li[3])[1] + 4, GR, 5))
tot = pr("why_total", "합계")
o.append(box(4, *rect_at(bw, Y0W, (tot[0], tot[1], 150, tot[3]), 8), BAD, 5, 10))
o.append(f'<div{fade(5)} style="position:absolute;left:{bw.left}px;top:{bw.top}px;width:{bw.w}px;height:{bw.h}px;border-radius:14px;overflow:hidden">' + crop_img(bw, "why_total_f5", 1872) + '</div>')
tf = pr("why_total_f5", "합계")
o.append(box(5, *rect_at(bw, 1872, (tf[0], tf[1], 110, tf[3]), 8), BAD, 5, 10))
o.append(spot_off(5))
o.append(p(f"position:absolute;left:1184px;top:{196 + bw.h + 24}px;width:640px;font-size:28px;font-weight:700;line-height:1.45;color:{INK}", "담긴 건 모카 5500원, 합계는 10000원", fade(4) + ' data-pdf="hide"'))
o.append(p(f"position:absolute;left:1184px;top:{196 + bw.h + 24}px;width:640px;font-size:28px;font-weight:700;line-height:1.45;color:{INK};background:#F6F5F1", "F5를 누르면: 두 잔은 남고 합계는 0원", fade(5)))
o.append(p(f"position:absolute;left:1184px;top:{196 + bw.h + 110}px;width:640px;font-size:26px;line-height:1.5;color:{SUB}", "담긴 메뉴로 셀 수 있는 값을 한 번 더 적어 두면, 고칠 곳이 두 군데가 돼요", fade(6)))
W("why", o, "합계를 Header나 다른 곳에서도 쓰고 싶어서 App에 total이라는 state를 하나 더 만들었다고 해 봐요. 담기를 누르면 handleAdd에서 setTotal로 값을 더해요. 그런데 빼기를 누를 때 부르는 handleRemove에는 setTotal을 넣는 것을 잊었어요. 커피 분류에서 아메리카노와 모카를 담고, 아메리카노를 뺐어요. 장바구니에는 모카 5500원 하나만 남았는데 합계는 10000원이에요. 여기서 F5를 누르면 더 이상해져요. 91에서 장바구니는 localStorage에 저장했으니 두 잔이 그대로 돌아오는데, total은 저장하지 않아서 0원으로 돌아가요. 합계는 담긴 메뉴만 보면 셀 수 있는 값인데 따로 적어 둔 것이 문제예요." + SHOT + PRET)

o = [sec("why2")] + head(P1, "커피를 골라 두고 F5를 누르면 전체로 돌아가요. 주소로 보낼 수도 없어요")
B2W, B2H = 800, 320
ba = Browser(96, 214, B2W, "url_none", url=url("url_none"), h_css=B2H)
bb = Browser(1024, 214, B2W, "url_none_f5", url=url("url_none_f5"), h_css=B2H)
o.append(ba.html())
o.append(bb.html())
o.append(sat_label(96, 176, "① 커피를 눌렀어요", INK, "", 26))
o.append(sat_label(1024, 176, "② F5를 눌렀어요", INK, fade(2), 26))
o.append(spot(1, *ba.rect(pr("url_none", "커피", "button"), 8), pad=6))
o.append(spot(2, *bb.rect(pr("url_none_f5", "전체", "button"), 8), pad=6))
o.append(spot_off(3))
o.append(box(3, *[v + d for v, d in zip(urlbar(ba), (-6, -6, 12, 12))], BAD, 5, 22))
o.append(box(3, *[v + d for v, d in zip(urlbar(bb), (-6, -6, 12, 12))], BAD, 5, 22))
o.append(p(f"position:absolute;left:96px;top:{214 + ba.h + 60}px;width:1728px;font-size:32px;font-weight:700;line-height:1.45;color:{INK}", "두 화면의 주소가 똑같이 localhost:5173/ 예요", fade(3)))
o.append(p(f"position:absolute;left:96px;top:{214 + ba.h + 120}px;width:1728px;font-size:28px;line-height:1.5;color:{SUB}", "고른 분류는 탭 안의 state에만 있어서, 새로고침하면 처음 값으로 돌아가고 친구에게 보낸 주소에도 실리지 않아요", fade(4)))
W("why2", o, "이번에는 90에서 만든 분류 버튼이에요. 커피를 누르면 커피 메뉴만 남아요. 여기서 F5를 눌렀더니 다시 전체로 돌아갔어요. category state는 탭이 열려 있는 동안 메모리에만 있다가, 새로고침하면 App부터 처음 값으로 다시 시작하기 때문이에요. 위쪽 주소창도 봐요. 커피를 고른 화면이나 전체 화면이나 주소가 똑같이 localhost:5173/이에요. 친구에게 커피 메뉴만 보라고 이 주소를 보내도 친구는 전체 메뉴를 봐요. 쇼핑몰에서 검색 결과 주소를 복사해 보내면 같은 결과가 열리는 것과 달라요. 이 값은 다른 집이 필요해 보여요." + SHOT)

# ten values with no rule (their ids go on to the next slide, where they move to their homes)
VALS = [("qty", "88 카드의 잔 수"), ("cart", "89 장바구니"), ("count", "89 담은 잔 수"), ("total", "장바구니 합계"), ("keyword", "88 검색어"), ("category", "90 분류"),
        ("shown", "90 걸러 낸 목록"), ("menus", "92 서버의 메뉴"), ("loading", "93 기다리는 중"), ("error", "93 실패 안내")]
SCAT = [(150, 260), (560, 230), (1000, 280), (1440, 240), (300, 470), (780, 440), (1240, 470), (180, 690), (660, 680), (1150, 700)]
o = [sec("why3")] + head(P1, "앱에 값이 열 개 생겼는데, 어디에 둘지 고른 기준은 없었어요")
for k, ((v, ch), (x, y)) in enumerate(zip(VALS, SCAT)):
    o.append(f'<div{rise(1)}{DELAY(k * 60)} style="position:absolute;left:{x}px;top:{y}px;width:360px;height:120px">'
             + vchip(0, 0, v, INK, tid=f"v-{v}", fs=34)
             + p(f"position:absolute;left:4px;top:70px;font-size:24px;color:{GRAY};white-space:nowrap", e(ch)) + '</div>')
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:880px;width:1728px;display:flex;flex-direction:row;gap:56px">'
         + "".join(p(f"font-size:32px;font-weight:700;color:{c}", t) for t, c in [("state로 만들까?", BL), ("어느 컴포넌트에?", GR), ("저장해야 하나?", OR), ("서버에서 받나?", PUR)]) + '</div>')
W("why3", o, "지금 카페 앱에 있는 값을 모아 보면 열 개예요. 회색 글씨는 그 값이 처음 생긴 챕터예요. 88에서 카드마다 잔 수를 셌고, 89에서 장바구니를 App으로 올렸어요. 90에서 분류를 골랐고, 92와 93에서 서버의 메뉴와 loading, error가 생겼어요. 그때마다 자리를 정해 줬지만, 처음 보는 값을 만나면 어디에 둘지 스스로 고르기 어려워요. state로 만들지, 어느 컴포넌트에 둘지, 저장해야 하는지, 서버에서 받아야 하는지 물어볼 기준이 필요해요. 다음 장에서 이 값들이 살 집을 그림 한 장에 그려요.")

# =====================================================================================================================
# Part 2: the big picture
# =====================================================================================================================
o = [sec("big", "magic")] + head(P2, "값이 사는 집은 다섯 곳이에요: 컴포넌트, 부모, 주소, 서랍, 서버")
BX0, BY0, BWW, BHH = 96, 186, 1290, 790
o.append(f'<div style="position:absolute;left:{BX0}px;top:{BY0}px;width:{BWW}px;height:{BHH}px;border-radius:18px;background:#FFFFFF;box-shadow:0 2px 0 #D9D6CE, 0 18px 40px rgba(29,35,48,0.10)"></div>')
o.append(f'<div style="position:absolute;left:{BX0}px;top:{BY0}px;width:{BWW}px;height:58px;border-radius:18px 18px 0 0;background:#DEE1E6"></div>')
for k, c in enumerate(("#FF5F57", "#FEBC2E", "#28C840")):
    o.append(f'<div style="position:absolute;left:{BX0 + 22 + k * 26}px;top:{BY0 + 21}px;width:16px;height:16px;border-radius:50%;background:{c}"></div>')
o.append(f'<div id="big-url" style="position:absolute;left:{BX0 + 116}px;top:{BY0 + 10}px;width:760px;height:38px;border-radius:19px;background:#FFFFFF;box-sizing:border-box;border:3px solid {URLC};display:flex;align-items:center;padding-left:20px">'
         + p(f"font-family:{SANS};font-size:22px;color:#3C4043", "localhost:5173/") + '</div>')
o.append(tag(BX0 + 900, BY0 + 29, "주소: F5와 링크에도 남아요", URLC, 3, 24))
# tab memory
TZX, TZY, TZW, TZH = BX0 + 26, BY0 + 82, BWW - 52, 486
o.append(f'<div style="position:absolute;left:{TZX}px;top:{TZY}px;width:{TZW}px;height:{TZH}px;box-sizing:border-box;border:3px dashed #C9C5BB;border-radius:16px"></div>')
o.append(p(f"position:absolute;left:{TZX + 20}px;top:{TZY + 14}px;font-size:22px;font-weight:700;color:{GRAY}", "탭 메모리 · React state (F5를 누르면 처음 값으로)"))
# component tree inside the tab
NODES = {"App": (690, 290), "Header": (180, 430), "MenuList": (600, 430), "Cart": (1080, 430), "MenuCard": (600, 590)}
NW, NH = 200, 62


def tree(o, nodes, order=None, color=INK, prefix="t", attrs=None):
    links = [("App", "Header"), ("App", "MenuList"), ("App", "Cart"), ("MenuList", "MenuCard")]
    svg = ""
    for a_, b_ in links:
        (ax, ay), (bx_, by_) = nodes[a_], nodes[b_]
        svg += f'<path d="M{ax + NW / 2:.0f},{ay + NH:.0f} C{ax + NW / 2:.0f},{ay + NH + 34:.0f} {bx_ + NW / 2:.0f},{by_ - 34:.0f} {bx_ + NW / 2:.0f},{by_:.0f}"/>'
    o.append(f'<svg{fade(order) if order else ""} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none"><g fill="none" stroke="#B9B4A8" stroke-width="3">{svg}</g></svg>')
    for n, (x, y) in nodes.items():
        a2 = (attrs or {}).get(n, "")
        o.append(f'<div id="{prefix}-{n}"{a2} style="position:absolute;left:{x}px;top:{y}px;width:{NW}px;height:{NH}px;box-sizing:border-box;border-radius:12px;background:#F6F5F1;border:2px solid #CFCABF;display:flex;align-items:center;justify-content:center">'
                 + p(f"font-family:{MONO};font-size:26px;font-weight:700;color:{color}", n) + '</div>')


tree(o, NODES)
CH = {"cart": (900, 304, LIFT, False), "count": (190, 506, CALC, True), "total": (1090, 506, CALC, True), "shown": (380, 520, CALC, True),
      "keyword": (820, 404, LOC, False), "category": (820, 452, LOC, False), "loading": (820, 500, SRV, False), "error": (820, 548, SRV, False),
      "menus": (820, 596, SRV, False), "qty": (420, 604, LOC, False)}
for v, (x, y, c, dash) in CH.items():
    o.append(vchip(x, y, v, c, tid=f"v-{v}", fs=22, dash=dash))
# drawer
DZY = TZY + TZH + 22
o.append(f'<div{rise(1)} style="position:absolute;left:{TZX}px;top:{DZY}px;width:{TZW}px;height:{BY0 + BHH - 26 - DZY}px;box-sizing:border-box;border:3px solid {LSC};border-radius:16px;background:#FFF8EE">'
         + p(f"position:absolute;left:20px;top:14px;font-size:22px;font-weight:700;color:{LSC}", "localStorage 서랍 · 이 브라우저에 남아요") + '</div>')
o.append(vchip(TZX + 30, DZY + 64, '"cart": "[{…}]"', LSC, attrs=fly(1, "v-cart") + DELAY(200), fs=22))
# server
SVX, SVY, SVW, SVH = 1450, 300, 374, 470
o.append(f'<div{rise(2)} id="big-srv" style="position:absolute;left:{SVX}px;top:{SVY}px;width:{SVW}px;height:{SVH}px;box-sizing:border-box;border:4px solid {SRV};border-radius:18px;background:#F4F1FD">'
         + p(f"position:absolute;left:24px;top:20px;font-size:30px;font-weight:900;color:{SRV}", "서버")
         + p(f"position:absolute;left:24px;top:70px;font-family:{MONO};font-size:22px;color:{SUB}", "api/menus.json")
         + p(f"position:absolute;left:24px;top:{SVH - 96}px;width:{SVW - 48}px;font-size:22px;line-height:1.4;color:{SRV}", "모든 기기, 모든 손님이<br>같이 보는 원본") + '</div>')
o.append(vchip(SVX + 24, SVY + 130, "menus 원본", SRV, fs=24, attrs=rise(2)))
o.append(f'<svg{fade(2)} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none"><path id="big-fetch" d="M{SVX - 4},{SVY + 150} C{SVX - 160},{SVY + 150} {1150},{614} {968},{614}" fill="none" stroke="{SRV}" stroke-width="4" stroke-dasharray="10 8"/></svg>')
o.append(f'<div{PATH(2, "big-fetch")} style="position:absolute;left:{968 - 9}px;top:{614 - 9}px;width:18px;height:18px;border-radius:50%;background:{SRV}"></div>')
o.append(label(1270, 560, "fetch", SRV, 2, 24, bg="#FFFFFF"))
W("big", o, "앞 장의 값 열 개가 각자 자리로 갔어요. 큰 흰 상자는 브라우저예요. 점선 안은 탭의 메모리이고, 컴포넌트마다 가진 state가 여기 있어요. 탭을 닫거나 F5를 누르면 처음 값으로 돌아가는 곳이에요. 초록은 한 컴포넌트만 쓰는 값, 파랑은 부모로 끌어올린 값, 보라는 서버에서 온 값이에요. 점선 테두리 셋은 count, total, shown이에요. 다른 값으로 계산하는 값이라서 따로 집이 없어요. 아래 주황 서랍이 localStorage예요. 장바구니의 사본이 글자로 들어가 있어서 F5를 눌러도 남아요. 오른쪽 서버에는 메뉴 원본이 있고, fetch로 받아 온 사본이 MenuList의 menus예요. 맨 위 주소창도 값을 담을 수 있는 집인데, 지금은 비어 있어요. 3파트에서 분류를 여기로 옮겨요.")

# five questions
o = [sec("ask")] + head(P2, "값 하나를 다섯 질문에 차례로 물어보면 집이 정해져요")
QS = [("다른 값으로 계산할 수 있나요?", "계산해요 (state 아님)", CALC, True),
      ("주인이 서버인가요? 다른 기기, 다른 손님도 같이 보나요?", "서버 데이터 (fetch)", SRV, False),
      ("새로고침하거나 링크로 보내도 같아야 하나요?", "주소 (URL)", URLC, False),
      ("탭을 닫았다 열어도 이 브라우저에 남아야 하나요?", "localStorage + state", LSC, False)]
for k, (q, home, c, dash) in enumerate(QS):
    y = 200 + k * 140
    o.append(f'<div{rise(k + 1)}{DIM("q")} style="position:absolute;left:96px;top:{y}px;width:1728px;height:118px;display:flex;flex-direction:row;align-items:center;gap:30px;border-bottom:2px solid {LINE}">'
             + p(f"width:64px;flex:none;font-size:56px;font-weight:900;color:{c}", str(k + 1))
             + p(f"flex:1;font-size:36px;font-weight:700;line-height:1.3;color:{INK}", e(q))
             + p(f"flex:none;font-size:28px;font-weight:700;color:{GRAY}", "예 →")
             + f'<div style="flex:none;width:420px;height:72px;box-sizing:border-box;border-radius:14px;border:4px {"dashed" if dash else "solid"} {c};display:flex;align-items:center;justify-content:center">'
             + p(f"font-size:30px;font-weight:700;color:{c};white-space:nowrap", e(home)) + '</div></div>')
y = 200 + 4 * 140
o.append(f'<div{rise(5)}{DIM("q")} style="position:absolute;left:96px;top:{y}px;width:1728px;height:200px;display:flex;flex-direction:row;align-items:center;gap:30px">'
         + p(f"width:64px;flex:none;font-size:56px;font-weight:900;color:{INK}", "5")
         + p(f"flex:1;font-size:36px;font-weight:700;line-height:1.3;color:{INK}", "모두 아니면, 누가 쓰나요?")
         + '<div style="flex:none;display:flex;flex-direction:column;gap:16px">'
         + "".join(f'<div style="display:flex;flex-direction:row;align-items:center;gap:20px">' + p(f"width:230px;text-align:right;font-size:26px;color:{SUB}", e(w_))
                   + f'<div style="width:420px;height:68px;box-sizing:border-box;border-radius:14px;border:4px solid {c};display:flex;align-items:center;justify-content:center">'
                   + p(f"font-size:30px;font-weight:700;color:{c}", e(h_)) + '</div></div>' for w_, h_, c in [("한 컴포넌트만", "그 컴포넌트의 state", LOC), ("여러 컴포넌트가", "가장 가까운 부모의 state", LIFT)])
         + '</div></div>')
W("ask", o, "값 하나가 생기면 이 다섯 질문을 위에서부터 차례로 물어봐요. 처음 예가 나오는 곳에서 멈춰요. 첫 질문은 다른 값으로 계산할 수 있느냐예요. 그렇다면 state를 만들지 않고 그릴 때마다 계산해요. 둘째는 주인이 서버인지예요. 다른 기기나 다른 손님도 같은 값을 봐야 하면 서버가 원본을 갖고, 화면은 fetch로 받아요. 셋째는 새로고침이나 링크로 보내도 같아야 하는지예요. 그러면 주소에 적어요. 넷째는 탭을 닫았다 열어도 이 브라우저에 남아야 하는지예요. 그러면 91처럼 localStorage에 저장하고 state로 읽어요. 넷 다 아니면 남은 질문은 누가 쓰느냐예요. 한 컴포넌트만 쓰면 그 안에, 여럿이 쓰면 가장 가까운 부모에 둬요. 89에서 장바구니를 App으로 올린 것이 이 경우예요.")

# the smallest example: total answers question 1
o = [sec("mini")] + head(P2, "합계는 1번 질문에서 끝나요. 담긴 메뉴로 계산하면 어긋날 일이 없어요")
o.append(p(f"position:absolute;left:96px;top:200px;font-size:26px;font-weight:700;color:{SUB}", "지운 세 줄 (App.tsx)"))
GONE = ["const [total, setTotal] = useState(0);", "setTotal(total + menu.price);", "total={total}"]
for k, g in enumerate(GONE):
    o.append(p(f"position:absolute;left:96px;top:{250 + k * 56}px;font-family:{MONO};font-size:28px;color:{SUB}",
               f'<span{MARK(1)} style="text-decoration:line-through;text-decoration-color:{BAD};text-decoration-thickness:4px;color:{GRAY}">{e(g)}</span>'))
e2 = ed("base", "components/Cart.tsx", ab=rng("base", "components/Cart.tsx", "function Cart", "const total"), left=96, top=460, w=1020, fs=30)
o.append(e2.html())
i_t = e2.find("const total")
o.append(e2.tint(2, i_t, 1, CALC, 0.30))
o.append(tag(e2.left + 40, e2.top + e2.h + 44, "그릴 때마다 items로 다시 세요", CALC, 2, 30, lead=False))
o.append(tag(e2.left + 40, e2.top + e2.h + 96, "Cart는 원래 이 모양이었어요 (91)", GRAY, 2, 26, lead=False))
bm = Browser(1184, 196, 640, "fix_total", url=url("fix_total"), h_css=272, y0=Y0W)
o.append(bm.html())
tm = pr("fix_total", "합계")
o.append(ring(3, *rect_at(bm, Y0W, (tm[0], tm[1], 150, tm[3]), 4), GR, 6))
o.append(p(f"position:absolute;left:1184px;top:{196 + bm.h + 24}px;width:640px;font-size:28px;font-weight:700;line-height:1.45;color:{INK}", "같은 순서로 눌러도 합계 5500원", fade(3)))
o.append(p(f"position:absolute;left:1184px;top:{196 + bm.h + 76}px;width:640px;font-size:26px;line-height:1.5;color:{SUB}", "F5 뒤에도 서랍에서 돌아온 장바구니로 다시 세요", fade(3)))
W("mini", o, "앞 장의 질문을 합계에 물어봐요. 다른 값으로 계산할 수 있나요? 네, 장바구니에 담긴 메뉴의 가격과 잔 수를 곱해서 더하면 돼요. 그러면 state가 필요 없어요. App에서 total state, handleAdd의 setTotal, Cart에 넘기던 total 세 줄을 지워요. 대신 Cart 안에서 items로 합계를 세요. 사실 91의 Cart가 원래 이 모양이었어요. 이제 화면을 그릴 때마다 지금 담긴 메뉴로 다시 세니까 빼기를 눌러도 F5를 눌러도 합계가 장바구니와 어긋나지 않아요. 같은 순서로 눌러 본 화면이 오른쪽이에요. 고칠 곳이 한 군데뿐이라서 생기는 결과예요." + SHOT + PRET)

# =====================================================================================================================
# Part 3: one home at a time
# =====================================================================================================================
# 1. local
o = [sec("local")] + head(P3, "고르는 중인 잔 수는 그 카드만 써요. 카드 안의 state예요", LOC)
CQ = "components/MenuCard.tsx"
e3 = fed("local_qty", CQ, [idx("local_qty", CQ, "function MenuCard"), idx("local_qty", CQ, "useState(1)"), None,
                           idx("local_qty", CQ, "setQty(qty - 1)"), None, idx("local_qty", CQ, "setQty(qty + 1)"), None, idx("local_qty", CQ, "onAdd(qty)")],
         top=196, w=1060, fs=28)
o.append(e3.html())
i_q = e3.find("useState(1)")
o.append(e3.tint(1, i_q, 1, LOC, 0.30))
o.append(tag(e3.end(i_q) + 24, e3.cy(i_q), "카드마다 하나씩", LOC, 1, 26))
o.append(e3.lsp(2, e3.find("qty - 1"), bar=LOC))
o.append(e3.lsp(2, e3.find("qty + 1"), bar=LOC))
i_o = e3.find("onAdd(qty)")
o.append(e3.lsp(4, i_o, bar=LIFT))
o.append(tag(e3.end(i_o) + 24, e3.cy(i_o), "담기: 그때 App으로", LIFT, 4, 26))
o.append(lspot_off(5))
Y0Q = 322
bq = Browser(1240, 196, 584, "local_qty", url=url("local_qty"), h_css=576, y0=Y0Q)
o.append(bq.html())
mins = [x["rect"] for x in dom("local_qty")["button"] if x["text"] == "−"]
for k_, r_ in enumerate(mins[:2]):
    o.append(box(3, *rect_at(bq, Y0Q, (r_[0] + r_[2] + 2, r_[1], 50, r_[3]), 6), LOC, 5, 10))
o.append(spot_off(3))
o.append(p(f"position:absolute;left:1240px;top:{196 + bq.h + 22}px;width:584px;font-size:26px;font-weight:700;line-height:1.45;color:{INK}", "아메리카노는 3잔, 모카는 1잔: 서로 몰라요", fade(3)))
o.append(p(f"position:absolute;left:96px;top:{e3.top + e3.h + 60}px;width:1060px;font-size:30px;line-height:1.5;color:{SUB}", "<b style=\"color:" + LOC + "\">5번 질문</b> · 이 카드 하나만 써요 → 그 컴포넌트의 state", fade(5)))
W("local", o, "88에서 카드마다 잔 수를 고르는 버튼을 만들었어요. 그 qty는 MenuCard 안의 state예요. 다섯 질문에 물어보면 계산할 수 없고, 서버나 주소나 서랍에 남길 필요도 없어요. 그리고 이 카드 하나만 써요. 그래서 카드 안에 둬요. 카드를 세 장 그리면 qty도 세 개 생겨요. 오른쪽처럼 아메리카노를 3잔으로 올려도 모카는 1잔 그대로예요. 다른 컴포넌트는 고르는 중인 잔 수를 알 필요가 없어요. 담기를 누르는 순간에만 onAdd로 App에 알려서 장바구니에 넣어요. 고르는 중인 값은 카드에, 담은 값은 App에 있는 거예요." + SHOT + PRET)

# 2. lifted
LN = {"App": (420, 250), "Header": (120, 480), "MenuList": (520, 480), "Cart": (920, 480), "MenuCard": (520, 690)}
o = [sec("lift", "magic")] + head(P3, "장바구니는 셋이 같이 써요. 셋의 가장 가까운 부모인 App에 둬요", LIFT)
tree(o, LN, prefix="lt")
o.append(vchip(640, 262, "cart", LIFT, tid="lt-cart", fs=28))
USERS = [("Header", "잔 수를 보여 줘요"), ("MenuCard", "담기를 눌러요"), ("Cart", "목록을 그려요")]
for k, (n, t) in enumerate(USERS):
    x, y = LN[n]
    o.append(box(1, x - 8, y - 8, NW + 16, NH + 16, LIFT, 5, 16))
    o.append(p(f"position:absolute;left:{x}px;top:{y + NH + 18}px;width:{NW + 120}px;font-size:24px;font-weight:700;color:{LIFT}", e(t), fade(1) + DELAY(120)))
o.append(pulse(2, "lt-App"))
o.append(tag(LN["App"][0] + NW + 150, LN["App"][1] + NH / 2, "셋 모두의 위에 있는 첫 부모", LIFT, 2, 26))
e4 = ed("base", "App.tsx", ab=rng("base", "App.tsx", "<Header", "<Cart"), left=96, top=828, w=1180, fs=24)
o.append(f'<div{rise(3)}>' + e4.html() + '</div>')
o.append(p(f"position:absolute;left:1360px;top:840px;width:464px;font-size:26px;line-height:1.5;color:{SUB}", "App이 cart로 만든 값과 함수를 셋에게 props로 내려보내요 (89)", fade(3)))
W("lift", o, "장바구니 cart를 다섯 질문에 물어봐요. 계산할 수 없고, 서버는 아직 없어요. 주소로 보낼 값도 아니에요. 서랍에는 사본을 넣지만 화면이 쓰는 값은 state예요. 그러면 누가 쓰나요? Header는 잔 수를 보여 주고, MenuCard는 담기를 누르고, Cart는 목록을 그려요. 셋이 같이 써요. 그래서 셋 모두의 위에 있는 첫 부모, 가장 가까운 공통 부모에 둬요. 이 앱에서는 App이에요. 89에서 배운 그대로 App이 count와 items는 값으로, handleAdd와 handleRemove는 함수로 내려보내요. MenuCard는 MenuList를 거쳐서 받아요. 이렇게 값을 부모로 올리는 것을 끌어올리기라고 불러요." + PRET)

# 3. not too high
o = [sec("toohigh", "magic")] + head(P3, "검색어는 MenuList만 써요. App까지 올리면 너무 높아요", LIFT)
tree(o, LN, prefix="lt")
o.append(vchip(640, 262, "cart", LIFT, tid="lt-cart", fs=28))
o.append(vchip(640, 340, f'<span{MARK(3)} style="text-decoration:line-through;text-decoration-color:{BAD};text-decoration-thickness:4px">keyword</span>', BAD, tid="th-kw", fs=28, dash=True, attrs=fade(1)))
o.append(p(f"position:absolute;left:820px;top:348px;font-size:24px;font-weight:700;color:{BAD}", "여기 두면?", fade(1)))
for n in ("Header", "Cart"):
    x, y = LN[n]
    o.append(p(f"position:absolute;left:{x}px;top:{y + NH + 18}px;width:{NW + 140}px;font-size:22px;line-height:1.4;color:{GRAY}", "한 글자 칠 때마다<br>같이 다시 그려져요", fade(2)))
o.append(vchip(LN["MenuList"][0] + NW + 24, LN["MenuList"][1] + 12, "keyword", LOC, fs=28, attrs=fly(3, "th-kw")))
o.append(f'<div{rise(4)} style="position:absolute;left:1240px;top:250px;width:584px;box-sizing:border-box;padding:30px 34px;border-radius:16px;background:#FFFFFF;border:2px solid {LINE}">'
         + p(f"font-size:30px;font-weight:700;line-height:1.5;color:{INK}", "쓰는 컴포넌트들의<br>가장 가까운 부모까지만 올려요")
         + p(f"margin-top:20px;font-size:25px;line-height:1.55;color:{SUB}", "멀리 떨어진 둘이 같이 쓰면 가운데 컴포넌트가 쓰지도 않는 props를 받아서 건네기만 해요. 이것을 props 내려보내기(props drilling)라고 불러요 (7파트에서 봐요)") + '</div>')
W("toohigh", o, "반대로 너무 높이 올리는 실수도 있어요. 검색어 keyword를 App에 두었다고 해 봐요. 쓰는 곳은 검색칸과 거르기가 있는 MenuList 하나예요. 그런데도 App이 keyword와 setKeyword를 MenuList에 내려보내야 해요. App 코드가 길어지고, 한 글자 칠 때마다 App이 다시 그려지면서 Header와 Cart도 같이 다시 그려져요. 다시 그리는 원리는 React 번외 2에서 자세히 봐요. 그래서 keyword는 쓰는 곳인 MenuList 안에 둬요. 규칙은 쓰는 컴포넌트들의 가장 가까운 부모까지만 올리는 거예요. 멀리 떨어진 두 컴포넌트가 같이 쓰면 가운데 컴포넌트는 쓰지도 않는 props를 받아서 건네기만 해요. 이것을 props drilling이라고 불러요. 7파트 즐겨찾기에서 실제로 봐요.")

# 4. computed
o = [sec("calc")] + head(P3, "count, total, shown은 다른 값으로 계산해요. state를 만들지 않아요", CALC)
ROWS = [([("cart", LIFT)], "cart.reduce((sum, c) => sum + c.qty, 0)", "count", "Header의 잔 수", "App.tsx"),
        ([("items", LIFT)], "items.reduce((sum, c) => sum + c.price * c.qty, 0)", "total", "Cart의 합계", "Cart.tsx"),
        ([("menus", SRV), ("keyword", LOC), ("category", LOC)], "menus.filter((m) => … && …)", "shown", "MenuList의 카드", "MenuList.tsx")]
for k, (srcs, fml, out_, use, fn) in enumerate(ROWS):
    y = 216 + k * 230
    row = f'<div{rise(k + 1)}{DIM("calc")} style="position:absolute;left:96px;top:{y}px;width:1728px;height:200px">'
    for j, (s_, c) in enumerate(srcs):
        row += vchip(0, 20 + j * 56 if len(srcs) > 1 else 70, s_, c, fs=26)
    row += f'<svg viewBox="0 0 1728 200" style="position:absolute;left:0;top:0;width:1728px;height:200px"><path d="M260,100 L330,100 M318,88 L332,100 L318,112" stroke="{GRAY}" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M1220,100 L1290,100 M1278,88 L1292,100 L1278,112" stroke="{GRAY}" stroke-width="4" fill="none" stroke-linecap="round"/></svg>'
    row += p(f"position:absolute;left:360px;top:70px;width:840px;font-family:{MONO};font-size:28px;line-height:60px;color:{INK};white-space:nowrap", light(fml))
    row += p(f"position:absolute;left:360px;top:136px;font-size:22px;color:{GRAY}", e(fn))
    row += vchip(1320, 70, out_, CALC, fs=30, dash=True)
    row += p(f"position:absolute;left:1500px;top:80px;font-size:26px;font-weight:700;color:{CALC};white-space:nowrap", e(use))
    o.append(row + '</div>')
o.append(f'<div{rise(4)} style="position:absolute;left:96px;top:906px;width:1728px;font-size:28px;line-height:1.5;color:{SUB}">'
         + "state로 하나 더 두면 생긴 일: 1파트의 합계 10000원, 90에서 shown을 state로 담았을 때 한 글자 늦던 목록" + '</div>')
W("calc", o, "1번 질문에 예라고 답하는 값을 모았어요. 잔 수 count는 cart에서, 합계 total은 items에서, 걸러 낸 목록 shown은 menus와 keyword와 category에서 계산해요. 왼쪽이 원래 값이고, 가운데가 계산, 오른쪽 점선이 결과예요. 점선으로 그린 건 집이 없다는 뜻이에요. state가 아니라 컴포넌트 함수 안에서 그릴 때마다 새로 계산하는 보통 변수예요. 원래 값이 바뀌면 React가 다시 그리고, 그때 결과도 저절로 다시 계산돼요. 이런 값을 state로 하나 더 두면 1파트처럼 고칠 곳이 두 군데가 되고, 90에서 본 것처럼 set 다음 줄이 옛 값이라 한 박자 늦어요. 계산할 수 있으면 state가 아니에요.")

# 5. server data, a copy
o = [sec("server1")] + head(P3, "메뉴의 주인은 서버예요. 화면의 menus는 받아 온 사본이에요", SRV)
js = ORIG_JSON = open("/tmp/work/cafe-server/api/menus.json").read().split("\n") if os.path.exists("/tmp/work/cafe-server/api/menus.json") else []
JSON_LINES = RES.get("menus_json", "").split("\n") if RES.get("menus_json") else js
ej = Ed(96, 210, 580, JSON_LINES[0:9], fname="menus.json", fs=26, start=1, path="cafe-server › api", lang="JSON")
o.append(ej.html())
o.append(p(f"position:absolute;left:96px;top:{210 + ej.h + 20}px;font-size:28px;font-weight:900;color:{SRV}", "서버: 원본"))
TBX, TBY, TBW, TBH = 900, 210, 924, 400
o.append(f'<div style="position:absolute;left:{TBX}px;top:{TBY}px;width:{TBW}px;height:{TBH}px;box-sizing:border-box;border:3px dashed #C9C5BB;border-radius:16px">'
         + p(f"position:absolute;left:22px;top:16px;font-size:24px;font-weight:700;color:{GRAY}", "브라우저 탭 · MenuList") + '</div>')
for k, (v, t) in enumerate([("menus", "받아 온 사본"), ("loading", "받는 중인가"), ("error", "못 받았나")]):
    o.append(vchip(TBX + 40, TBY + 90 + k * 100, v, SRV, fs=32, attrs=rise(2 if k else 1)))
    o.append(p(f"position:absolute;left:{TBX + 280}px;top:{TBY + 100 + k * 100}px;font-size:28px;font-weight:700;color:{SRV}", t, fade(2 if k else 1)))
o.append(f'<svg viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none"><path id="s1-path" d="M690,330 L{TBX + 24},330" fill="none" stroke="{SRV}" stroke-width="5" stroke-dasharray="12 9"/></svg>')
o.append(f'<div{PATH(1, "s1-path")} style="position:absolute;left:{TBX + 24 - 10}px;top:{330 - 10}px;width:20px;height:20px;border-radius:50%;background:{SRV}"></div>')
o.append(label(795, 296, "fetch", SRV, 1, 24, bg="#F6F5F1"))
e5 = ed("base", "components/MenuList.tsx", ab=rng("base", "components/MenuList.tsx", "useState<Menu[]>", "useState<string | null>"), left=TBX, top=TBY + TBH + 36, w=TBW, fs=22)
o.append(f'<div{rise(3)}>' + e5.html() + '</div>')
o.append(p(f"position:absolute;left:96px;top:{210 + ej.h + 90}px;width:580px;font-size:28px;line-height:1.55;color:{SUB}", "<b style=\"color:" + SRV + "\">2번 질문</b> · 매장 키오스크, 다른 손님의 휴대폰도 같은 메뉴를 봐야 해요 → 원본은 서버에", fade(3)))
W("server1", o, "메뉴를 다섯 질문에 물어봐요. 2번 질문에서 예가 나와요. 92에서 본 것처럼 주문 앱과 매장 키오스크, 다른 손님의 휴대폰이 모두 같은 메뉴와 가격을 봐야 해요. 그래서 원본은 서버의 menus.json에 있고, 화면은 fetch로 받아요. MenuList의 menus state는 원본이 아니라 받아 온 사본이에요. 받는 데 시간이 걸리고 실패할 수도 있어서, 93에서 loading과 error를 같이 만들었어요. 서버에서 받는 값에는 늘 이 셋이 같이 다녀요. 현업에서는 이런 값을 서버 상태라고 따로 불러요." + PRET)

# 6. server data, the copy goes stale
o = [sec("server2")] + head(P3, "서버에서 가격을 바꿔도 열어 둔 화면은 옛 가격이에요. 다시 받아야 바뀌어요", SRV)
JL = [l.replace('"price": 4500', '"price": 4300') for l in JSON_LINES[0:9]]
ej2 = Ed(96, 210, 640, JL, fname="menus.json", fs=26, start=1, path="cafe-server › api", lang="JSON")
o.append(f'<div{rise(1)}>' + ej2.html() + '</div>')
i_p = ej2.find("4300")
o.append(ej2.tint(1, i_p, 1, SRV, 0.40))
o.append(tag(ej2.end(i_p) + 22, ej2.cy(i_p), "4500 → 4300", SRV, 1, 26))
Y0S = 322
bs = Browser(900, 210, 924, "stale_open", url=url("stale_open"), h_css=200, y0=Y0S)
o.append(bs.html(extra=crop_img(bs, "stale_f5", Y0S, fade(3))))
pp = pr("stale_open", "4500")
o.append(box(2, *rect_at(bs, Y0S, (pp[0], pp[1], 70, pp[3]), 6), BAD, 5, 10))
o.append(box(3, *rect_at(bs, Y0S, (pp[0], pp[1], 70, pp[3]), 6), GR, 5, 10))
# a time axis
TX0, TX1, TY = 900, 1824, 210 + bs.h + 110
o.append(f'<div style="position:absolute;left:{TX0}px;top:{TY}px;width:{TX1 - TX0}px;height:6px;border-radius:3px;background:#E7E3DA"></div>')
o.append(f'<div{WIPE(3)} style="position:absolute;left:{TX0}px;top:{TY}px;width:{TX1 - TX0}px;height:6px;border-radius:3px;background:{SRV}"></div>')
for k, (t, c, od) in enumerate([("페이지를 열어요<br>4500원", INK, 0), ("서버 파일을<br>4300원으로", SRV, 1), ("화면은<br>아직 4500원", BAD, 2), ("F5로 다시 받아요<br>4300원", GR, 3)]):
    x = TX0 + k * (TX1 - TX0 - 30) / 3
    at = fade(od) if od else ""
    o.append(f'<div{at} style="position:absolute;left:{x:.0f}px;top:{TY - 9}px;width:24px;height:24px;border-radius:50%;background:{c}"></div>')
    o.append(p(f"position:absolute;left:{x - 10 if k < 3 else x - 190:.0f}px;top:{TY + 30}px;width:230px;text-align:{'left' if k < 3 else 'right'};font-size:24px;font-weight:700;line-height:1.4;color:{c}", t, at))
o.append(f'<div{rise(4)} style="position:absolute;left:96px;top:{210 + ej2.h + 40}px;width:640px;box-sizing:border-box;padding:24px 28px;border-left:8px solid {SRV};background:#FFFFFF;border-radius:0 16px 16px 0">'
         + p(f"font-size:27px;line-height:1.55;color:{INK}", "사본은 저절로 새것이 되지 않아요. F5, 새로 받기 버튼, 일정 시간마다 다시 받기처럼 다시 물어봐야 해요") + '</div>')
W("server2", o, "사본이라는 말이 무슨 뜻인지 실제로 해 봐요. 페이지를 연 채로 서버 폴더의 menus.json에서 아메리카노 가격을 4500원에서 4300원으로 고쳤어요. 열어 둔 화면은 그대로 4500원이에요. 화면은 처음 열 때 한 번 받아 온 사본을 보여 주고 있고, 서버가 바뀌었다고 알려 주는 사람이 없기 때문이에요. F5를 눌러 다시 받아야 4300원이 돼요. 그래서 서버 데이터는 언제 다시 받을지를 정해야 해요. 새로고침, 새로 받기 버튼, 일정 시간마다 다시 받기 같은 방법이 있어요. 이 일을 대신해 주는 도구가 6파트의 TanStack Query예요." + SHOT + SRVN)

# 7. address
o = [sec("url1")] + head(P3, "주소의 ? 뒤에 이름=값을 적어 둘 수 있어요", URLC)
PARTS_U = [("localhost:5173/", GRAY), ("?", URLC), ("cat", URLC), ("=", INK), ("커피", INK), ("&", URLC), ("q", URLC), ("=", INK), ("라", INK)]
ux = 140
spans, xs = "", []
for t, c in PARTS_U:
    w_ = tw(t, 64)
    xs.append((ux, w_))
    spans += f'<span style="color:{c}">{e(t)}</span>'
    ux += w_
o.append(f'<div style="position:absolute;left:96px;top:236px;width:1728px;height:120px;box-sizing:border-box;border-radius:60px;background:#FFFFFF;border:4px solid {URLC}"></div>')
o.append(p(f"position:absolute;left:140px;top:262px;font-family:{MONO};font-size:64px;font-weight:700;line-height:68px;white-space:nowrap", spans))
for od, i_, txt in [(1, 1, "여기부터 값"), (2, 2, "이름=값 한 쌍"), (3, 5, "&로 이어요")]:
    x0, w_ = xs[i_] if i_ != 2 else (xs[2][0], xs[2][1] + xs[3][1] + xs[4][1])
    o.append(underline(od, x0, x0 + w_, 352, URLC, 6))
    o.append(p(f"position:absolute;left:{x0 - 20:.0f}px;top:{378 if od != 2 else 424}px;font-size:28px;font-weight:700;color:{URLC};white-space:nowrap", txt, fade(od)))
o.append(p(f"position:absolute;left:96px;top:478px;width:780px;font-size:28px;line-height:1.55;color:{SUB}", "58에서 form을 보내면 주소가<br><span style=\"font-family:" + MONO + ";color:" + INK + "\">thanks.html?nickname=haneul</span>로<br>바뀌었어요. 같은 모양이에요", fade(4)))
# terminal with the real node output
TL = [("$ node main.js", "#E8E8E8"), ("커피", "#E8E8E8"), ("라", "#E8E8E8"), ("null", "#E8E8E8")]
code_u = ['const p = new URLSearchParams("?cat=커피&q=라");', 'console.log(p.get("cat"));', 'console.log(p.get("q"));', 'console.log(p.get("page"));']
eu = Ed(960, 478, 864, code_u, fname="main.js", fs=24, start=1, path="practice", lang="JS")
o.append(f'<div{rise(5)}>' + eu.html() + '</div>')
o.append(f'<div{rise(5)} style="position:absolute;left:960px;top:{478 + eu.h + 16}px;width:864px;box-sizing:border-box;padding:18px 26px;border-radius:14px;background:#1F1F1F">'
         + "".join(p(f"font-family:{MONO};font-size:24px;line-height:1.5;color:{c}", e(t)) for t, c in TL) + '</div>')
o.append(tag(960 + 864 - 330, 478 + eu.h + 16 + 18 + 3.5 * 36, "없는 이름은 null", URLC, 6, 24, lead=False))
o.append(why("? 뒤를 글자 자르기로 읽으면 &, =, 한글 바꾸기를 모두 직접 해야 해서 URLSearchParams가 나눠 줘요.", 6))
W("url1", o, "주소에도 값을 적을 수 있어요. 주소 끝의 물음표부터가 값이에요. cat=커피처럼 이름과 값을 등호로 잇고, 여러 개면 앰퍼샌드로 이어요. 58에서 form을 get으로 보냈을 때 주소가 thanks.html?nickname=haneul로 바뀌었던 것과 같은 모양이에요. 물음표 뒤를 읽을 때는 브라우저에 들어 있는 URLSearchParams를 써요. get에 이름을 넣으면 값을 돌려주고, 없는 이름이면 null이에요. 오른쪽 아래는 같은 코드를 node main.js로 실제로 실행한 결과예요. 한글은 주소에 실릴 때 퍼센트 기호가 붙은 글자로 바뀌는데, URLSearchParams가 알아서 되돌려 줘요.")

# 8. address in code
CU = "components/MenuList.tsx"
o = [sec("url2")] + head(P3, "분류와 검색어를 주소에서 읽고, 바뀔 때마다 주소에 적어요", URLC)
pk = list(range(idx("url", CU, "function readUrl"), idx("url", CU, "function readUrl") + 3)) + [None] + \
     [idx("url", CU, 'readUrl("q"'), idx("url", CU, 'readUrl("cat"')] + [None] + list(range(idx("url", CU, "const params = new"), idx("url", CU, "}, [keyword, category]") + 1))
pk.insert(pk.index(idx("url", CU, "const params = new")), idx("url", CU, "const params = new") - 1)
e6 = fed("url", CU, pk, top=196, w=1100, fs=22)
o.append(e6.html())
o.append(e6.lsp(1, e6.find("readUrl(\"q\""), 2, bar=URLC))
o.append(tag(e6.left + 40, e6.top + e6.h + 40, "① 열 때 한 번 주소에서 읽어요", URLC, 1, 28, lead=False))
o.append(e6.lsp(2, e6.find("const params = new"), 6, bar=URLC))
o.append(tag(e6.left + 40, e6.top + e6.h + 92, "② 바뀔 때마다 주소에 적어요", URLC, 2, 28, lead=False))
o.append(lspot_off(3))
bu = Browser(1240, 196, 584, "url_cat_f5", url=url("url_cat_f5"), h_css=330)
bu2 = Browser(1240, 196, 584, "url_link", url=url("url_link"), h_css=330, attrs=fade(4))
o.append(bu.html())
o.append(spot(3, *urlbar(bu), pad=4))
o.append(spot(3, *bu.rect(pr("url_cat_f5", "커피", "button"), 8), pad=6))
o.append(spot_off(4))
o.append(p(f"position:absolute;left:1240px;top:{196 + bu.h + 22}px;width:584px;font-size:26px;font-weight:700;line-height:1.45;color:{INK}", "커피를 누르고 F5: 그대로 커피", fade(3) + ' data-pdf="hide"'))
o.append(bu2.html())
o.append(p(f"position:absolute;left:1240px;top:{196 + bu.h + 22}px;width:584px;font-size:26px;font-weight:700;line-height:1.45;color:{INK};background:#F6F5F1", "친구가 ?cat=차 주소를 열면: 차만", fade(4)))
o.append(why("location.href를 바꾸면 페이지가 새로 열려서, 화면은 그대로 두고 주소만 바꾸는 history.replaceState를 써요.", 5))
W("url2", o, "분류와 검색어를 주소에 담아 봐요. 위쪽 readUrl은 앞 장의 URLSearchParams로 주소에서 이름 하나를 읽고, 없으면 기본값을 돌려주는 함수예요. useState에 함수를 넘기면 처음 그릴 때 한 번만 실행돼요. 91에서 localStorage를 읽을 때와 같은 모양이에요. 아래 useEffect는 keyword나 category가 바뀔 때마다 주소를 다시 적어요. 전체이거나 빈 검색어는 빼고, 남은 것이 없으면 그냥 슬래시로 둬요. 오른쪽은 커피를 누른 뒤 F5를 누른 화면이에요. 주소에 ?cat=커피가 남아 있어서 다시 읽고 커피만 보여 줘요. 친구가 ?cat=차 주소를 받아 열면 차 메뉴만 나와요. 주소창의 한글은 Chrome이 보여 주는 대로 적었어요." + SHOT + PRET)

# 9. localStorage
o = [sec("ls")] + head(P3, "localStorage는 이 브라우저의 서랍이에요. 다른 기기에서는 비어 있어요", LSC)
Y0L = 1870
bl1 = Browser(96, 250, 800, "ls_a", url=url("ls_a"), h_css=290, y0=Y0L)
bl2 = Browser(1024, 250, 800, "ls_b", url=url("ls_b"), h_css=290, y0=Y0L)
o.append(bl1.html())
o.append(f'<div{rise(2)}>' + bl2.html() + '</div>')
o.append(sat_label(96, 206, "내 Chrome: 두 잔 담고 F5", INK, "", 26))
o.append(sat_label(1024, 206, "같은 주소, 다른 브라우저", INK, fade(2), 26))
o.append(box(1, *rect_at(bl1, Y0L, pr("ls_a", "아메리카노", "li"), 6), LSC, 5, 10))
o.append(box(3, *rect_at(bl2, Y0L, pr("ls_b", "아직"), 6), BAD, 5, 10))
YL = 250 + bl1.h + 60
o.append(p(f"position:absolute;left:96px;top:{YL}px;width:1728px;font-family:{MONO};font-size:30px;color:{INK}", light('localStorage.setItem("cart", JSON.stringify(cart));') + '<span style="font-family:' + SANS + ';font-size:24px;color:' + GRAY + '">  · App.tsx (91)</span>', fade(1)))
o.append(p(f"position:absolute;left:96px;top:{YL + 70}px;width:1728px;font-size:28px;line-height:1.55;color:{SUB}",
           "<b style=\"color:" + LSC + "\">4번 질문</b> · 탭을 닫았다 열어도 남아야 해요 → 서랍. 휴대폰과 노트북에서 같은 장바구니를 보려면 로그인과 서버가 필요해요(백엔드)", fade(3)))
W("ls", o, "91에서 장바구니를 localStorage에 넣었어요. 4번 질문, 탭을 닫았다 열어도 이 브라우저에 남아야 하나요에 예라고 답한 값이에요. 왼쪽은 아메리카노와 모카를 담고 F5를 누른 화면이에요. 서랍에서 다시 꺼내서 두 잔이 그대로 있어요. 오른쪽은 같은 주소를 다른 브라우저로 연 화면이에요. 장바구니가 비어 있어요. localStorage는 브라우저마다 따로 있는 서랍이라서, 휴대폰이나 다른 컴퓨터에서는 보이지 않아요. 주소처럼 링크로 보낼 수도 없어요. 어느 기기에서나 같은 장바구니를 보려면 로그인한 손님의 장바구니를 서버에 저장해야 해요. 그건 백엔드 수업에서 배워요. 오른쪽 화면은 저장소가 빈 새 Chromium 창으로 찍었어요." + SHOT)
