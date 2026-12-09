# Slides of the deck "React 번외 3: 상태 관리 설계", part 4 to the end, the table of contents and deck.json.
# Run through gen.py after slides.py (it uses fed, idx, tree, crop_img, rect_at, urlbar and the part names).

# =====================================================================================================================
# Part 4: side by side
# =====================================================================================================================
# 1. the whole app on one map (the payoff gets the room)
o = [sec("map")] + head(P4, "카페 앱의 값 열 개를 집마다 모으면 이렇게 돼요")
MX0, MY0, MW, MH = 96, 186, 1290, 800
o.append(f'<div style="position:absolute;left:{MX0}px;top:{MY0}px;width:{MW}px;height:{MH}px;border-radius:18px;background:#FFFFFF;box-shadow:0 2px 0 #D9D6CE, 0 18px 40px rgba(29,35,48,0.10)"></div>')
o.append(f'<div style="position:absolute;left:{MX0}px;top:{MY0}px;width:{MW}px;height:58px;border-radius:18px 18px 0 0;background:#DEE1E6"></div>')
for k, c in enumerate(("#FF5F57", "#FEBC2E", "#28C840")):
    o.append(f'<div style="position:absolute;left:{MX0 + 22 + k * 26}px;top:{MY0 + 21}px;width:16px;height:16px;border-radius:50%;background:{c}"></div>')
o.append(f'<div style="position:absolute;left:{MX0 + 116}px;top:{MY0 + 10}px;width:760px;height:38px;border-radius:19px;background:#FFFFFF;box-sizing:border-box;border:3px solid {URLC};display:flex;align-items:center;padding-left:20px">'
         + p(f"font-family:{SANS};font-size:22px;color:#3C4043", "localhost:5173/?cat=커피&amp;q=라") + '</div>')
o.append(vchip(MX0 + 900, MY0 + 8, "category", URLC, fs=20, attrs=rise(5)))
o.append(vchip(MX0 + 1080, MY0 + 8, "keyword", URLC, fs=20, attrs=rise(5)))
TX, TY, TW_, TH_ = MX0 + 26, MY0 + 82, MW - 52, 520
o.append(f'<div style="position:absolute;left:{TX}px;top:{TY}px;width:{TW_}px;height:{TH_}px;box-sizing:border-box;border:3px dashed #C9C5BB;border-radius:16px"></div>')
o.append(p(f"position:absolute;left:{TX + 20}px;top:{TY + 14}px;font-size:22px;font-weight:700;color:{GRAY}", "탭 메모리 · React state"))
MN = {"App": (590, 300), "Header": (170, 470), "MenuList": (590, 470), "Cart": (1010, 470), "MenuCard": (590, 650)}
tree(o, MN, prefix="mp")
# chips beside their component, one step per home
CHM = [("cart", 800, 312, LIFT, False, 2), ("qty", 800, 662, LOC, False, 1),
       ("count", 170, 552, CALC, True, 3), ("total", 1010, 552, CALC, True, 3), ("shown", 440, 548, CALC, True, 3),
       ("menus", 800, 456, SRV, False, 4), ("loading", 800, 512, SRV, False, 4), ("error", 800, 568, SRV, False, 4)]
for v, x, y, c, dash, od in CHM:
    o.append(vchip(x, y, v, c, fs=22, dash=dash, attrs=rise(od)))
DY = TY + TH_ + 22
o.append(f'<div{rise(6)} style="position:absolute;left:{TX}px;top:{DY}px;width:{TW_}px;height:{MY0 + MH - 26 - DY}px;box-sizing:border-box;border:3px solid {LSC};border-radius:16px;background:#FFF8EE">'
         + p(f"position:absolute;left:20px;top:14px;font-size:22px;font-weight:700;color:{LSC}", "localStorage 서랍") + '</div>')
o.append(vchip(TX + 30, DY + 62, '"cart"', LSC, fs=22, attrs=rise(6)))
o.append(f'<div{rise(4)} style="position:absolute;left:1450px;top:300px;width:374px;height:300px;box-sizing:border-box;border:4px solid {SRV};border-radius:18px;background:#F4F1FD">'
         + p(f"position:absolute;left:24px;top:20px;font-size:30px;font-weight:900;color:{SRV}", "서버")
         + p(f"position:absolute;left:24px;top:74px;font-family:{MONO};font-size:22px;color:{SUB}", "api/menus.json") + '</div>')
LEG = [("지역 state", LOC, False), ("App으로 올린 state", LIFT, False), ("계산 (집 없음)", CALC, True), ("서버 데이터", SRV, False), ("주소", URLC, False), ("localStorage", LSC, False)]
for k, (t, c, dash) in enumerate(LEG):
    y = 650 + k * 54
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:1450px;top:{y}px;width:374px;height:44px;display:flex;flex-direction:row;align-items:center;gap:14px">'
             + f'<div style="width:34px;height:24px;flex:none;box-sizing:border-box;border-radius:6px;border:3px {"dashed" if dash else "solid"} {c}"></div>'
             + p(f"font-size:24px;font-weight:700;color:{c};white-space:nowrap", e(t)) + '</div>')
W("map", o, "3파트에서 하나씩 정한 집을 한 장에 모았어요. 범례 순서대로 하나씩 켜져요. 초록 qty는 카드 안에 있어요. 파랑 cart는 셋이 같이 쓰니 App에 있어요. 점선 셋, count와 total과 shown은 계산하는 값이라 state가 아니에요. 보라 셋, menus와 loading과 error는 서버에서 받는 값과 그 상태예요. 맨 위 주소창에 category와 keyword가 있어요. 맨 아래 서랍에는 장바구니의 사본이 있어요. 3파트에서 분류와 검색어를 주소로 옮겨서, 이제 MenuList 안에는 서버에서 받은 값과 계산하는 값만 남았어요. 새 값이 생기면 이 지도의 어디에 들어갈지 다섯 질문으로 찾으면 돼요.")

# 2. one table
o = [sec("table")] + head(P4, "집마다 얼마나 남는지, 누가 같이 보는지가 달라요")
COLS = [("집", 300), ("얼마나 남나요", 420), ("누가 같이 보나요", 400), ("카페 앱", 330), ("배운 곳", 160)]
ROWS = [("컴포넌트 state", LOC, False, "그 컴포넌트가 화면에 있는 동안", "그 컴포넌트만", "qty", "88"),
        ("부모로 올린 state", LIFT, False, "F5를 누르거나 탭을 닫을 때까지", "그 아래 자식들", "cart", "89"),
        ("계산하는 값", CALC, True, "남기지 않아요 (그릴 때마다)", "계산하는 컴포넌트", "count · total · shown", "89 · 90"),
        ("주소 (URL)", URLC, False, "F5, 즐겨찾기, 보낸 링크까지", "주소를 연 사람 누구나", "category · keyword", "번외 3"),
        ("localStorage", LSC, False, "탭을 닫아도, 이 브라우저에만", "이 브라우저를 쓰는 사람", "cart 사본", "91"),
        ("서버", SRV, False, "서버에서 지울 때까지", "모든 기기, 모든 손님", "menus", "92 · 93")]
TX0, TY0, RH = 96, 210, 112
x = TX0
for k, (h_, w_) in enumerate(COLS):
    o.append(p(f"position:absolute;left:{x + 20}px;top:{TY0}px;width:{w_ - 20}px;font-size:26px;font-weight:700;color:{GRAY}", e(h_)))
    x += w_
o.append(f'<div style="position:absolute;left:{TX0}px;top:{TY0 + 50}px;width:1728px;height:3px;background:{INK}"></div>')
for r, (home, c, dash, keep, who, cafe, ch) in enumerate(ROWS):
    y = TY0 + 64 + r * RH
    cells = [(f'<div style="display:inline-block;padding:6px 16px;border-radius:10px;border:3px {"dashed" if dash else "solid"} {c}">' + p(f"font-size:28px;font-weight:700;color:{c};white-space:nowrap", e(home)) + '</div>'),
             p(f"font-size:26px;line-height:1.35;color:{INK}", e(keep)), p(f"font-size:26px;line-height:1.35;color:{INK}", e(who)),
             p(f"font-family:{MONO};font-size:24px;font-weight:700;color:{c}", e(cafe)), p(f"font-size:24px;color:{GRAY}", e(ch))]
    row = f'<div{rise(1)}{DELAY(r * 80)} style="position:absolute;left:{TX0}px;top:{y}px;width:1728px;height:{RH}px;display:flex;flex-direction:row;align-items:center;border-bottom:2px solid {LINE}">'
    for (h_, w_), cell in zip(COLS, cells):
        row += f'<div style="width:{w_}px;flex:none;box-sizing:border-box;padding:0 20px">{cell}</div>'
    o.append(row + '</div>')
o.append(tint(2, TX0 + 300, TY0 - 10, 420, 64 + 6 * RH + 10, OR, 0.10))
o.append(tint(3, TX0 + 720, TY0 - 10, 400, 64 + 6 * RH + 10, BL, 0.10))
o.append(p(f"position:absolute;left:{TX0}px;top:{TY0 + 64 + 6 * RH + 28}px;width:1728px;font-size:28px;line-height:1.5;color:{SUB}", "질문 3, 4는 둘째 칸(얼마나 남나요)을, 질문 2와 5는 셋째 칸(누가 같이 보나요)을 묻는 거예요", fade(4)))
W("table", o, "여섯 가지를 표 하나로 나란히 놓았어요. 둘째 칸은 값이 얼마나 오래 남는지예요. 컴포넌트 state는 그 컴포넌트가 화면에 있는 동안만, 올린 state도 F5를 누르면 처음 값으로 돌아가요. 주소에 적은 값은 F5를 눌러도, 즐겨찾기나 친구에게 보낸 링크로 열어도 남아요. localStorage는 탭을 닫아도 남지만 이 브라우저에만 있어요. 서버는 서버에서 지울 때까지 남아요. 셋째 칸은 누가 같이 보는지예요. 한 컴포넌트, 자식들, 주소를 연 사람, 이 브라우저를 쓰는 사람, 모든 손님 순서로 넓어져요. 다섯 질문 가운데 3번과 4번은 둘째 칸을, 2번과 5번은 셋째 칸을 묻는 질문이에요. 계산하는 값은 남길 것이 없어서 표에서도 따로 보여요.")

# 3. the same keyword, three homes for three needs
o = [sec("same")] + head(P4, "같은 검색어도 무엇이 필요하냐에 따라 집이 달라져요")
o.append(vchip(860, 200, "keyword", INK, fs=40, tid="sm-kw"))
SAME = [("검색창에 친 글자를<br>지금 화면에만 써요", "MenuList의 state", LOC, 'const [keyword, setKeyword] =\n  useState("");', "88 · 90"),
        ("F5를 누르거나 링크로 보내도<br>같은 검색이 보여야 해요", "주소 ?q=라", URLC, 'useState(() =>\n  readUrl("q", ""))', "번외 3의 3파트"),
        ("다음에 열어도 마지막<br>검색어가 남아 있어야 해요", "localStorage", LSC, 'useState(() =>\n  localStorage.getItem("keyword") ?? "")', "91의 실제 상황")]
CW, CG = 552, 36
for k, (need, home, c, code, src) in enumerate(SAME):
    x = 96 + k * (CW + CG)
    o.append(arrow(960, 270, x + CW / 2, 352, c, k + 1, 5, 16))
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:{x}px;top:360px;width:{CW}px;height:520px;box-sizing:border-box;border-radius:18px;background:#FFFFFF;border-top:10px solid {c};box-shadow:0 2px 0 #D9D6CE">'
             + p(f"position:absolute;left:32px;top:34px;width:{CW - 64}px;font-size:30px;font-weight:700;line-height:1.45;color:{INK}", need)
             + f'<div style="position:absolute;left:32px;top:180px;padding:8px 20px;border-radius:12px;border:4px solid {c}">' + p(f"font-size:30px;font-weight:700;color:{c};white-space:nowrap", e(home)) + '</div>'
             + "".join(p(f"position:absolute;left:32px;top:{290 + j * 34}px;font-family:{MONO};font-size:19px;line-height:1.55;color:{INK};white-space:pre", light(l)) for j, l in enumerate(code.split("\n")))
             + p(f"position:absolute;left:32px;top:440px;font-size:22px;color:{GRAY}", e(src)) + '</div>')
o.append(p(f"position:absolute;left:96px;top:920px;width:1728px;font-size:32px;font-weight:700;color:{INK}", "값의 이름이 아니라, 그 값이 어디까지 남아야 하는지가 집을 정해요", fade(4)))
W("same", o, "한 가지만 바꿔서 비교해 봐요. 값은 똑같이 검색어 keyword이고, 필요만 달라요. 지금 화면에서 거르는 데만 쓰면 88과 90처럼 MenuList의 state면 충분해요. 새로고침하거나 링크로 보내도 같은 검색이 보여야 하면 3파트처럼 주소에 적어요. 다음에 열었을 때 마지막 검색어가 남아 있어야 하면 91의 실제 상황처럼 localStorage에서 읽어요. 세 칸의 코드는 모두 useState로 시작해요. 다른 것은 처음 값을 어디서 가져오느냐예요. 그래서 이 값은 어디에 둬요라는 정답표를 외우는 것보다, 이 값이 어디까지 남아야 하나를 묻는 편이 정확해요.")

# =====================================================================================================================
# Part 5: traps
# =====================================================================================================================
# 1. a prop copied into a state
CC = "components/MenuCard.tsx"
o = [sec("tr1")] + head(P5, "함정 1 · 받은 props를 state에 옮겨 담으면 처음 값에 멈춰요", BAD)
e7 = fed("trap_copy", CC, [idx("trap_copy", CC, "function MenuCard"), idx("trap_copy", CC, "useState(price)"), None, idx("trap_copy", CC, "{cardPrice}원")], top=196, w=1040, fs=26)
o.append(e7.html())
i_c = e7.find("useState(price)")
o.append(e7.tint(1, i_c, 1, BAD, 0.25))
o.append(tag(e7.end(i_c) + 24, e7.cy(i_c), "처음 한 번만 읽어요", BAD, 1, 26))
o.append(e7.under(1, e7.find("{cardPrice}"), "{cardPrice}", BAD))
FIX = '<p className="mt-2 text-lg text-amber-700">{price}원</p>'
o.append(f'<div{rise(4)} style="position:absolute;left:96px;top:{196 + e7.h + 50}px;width:1040px;box-sizing:border-box;padding:26px 30px;border-radius:16px;background:#FFFFFF;border-left:8px solid {GR}">'
         + p(f"font-size:28px;font-weight:700;color:{GR}", "고친 모양: state 줄을 지우고 price를 그대로 그려요")
         + p(f"margin-top:14px;font-family:{MONO};font-size:22px;color:{INK};white-space:nowrap", light(FIX)) + '</div>')
Y0C, HC = 372, 820
bc = Browser(0, 0, 460, "copy", url=url("copy"), h_css=HC, y0=Y0C)
bf = Browser(0, 0, 460, "copy_fix", url=url("copy_fix"), h_css=HC, y0=Y0C)
CX0, CY0 = 1364, 196
o.append(f'<div{rise(2)}>' + compare("cmp-copy", CX0, CY0, 460, bc.h, bc.html(), bf.html(), start=50) + '</div>')
pc = pr("copy", "4500")
lc = pr("copy", "아메리카노", "li")
o.append(box(3, CX0 + pc[0] * bc.s - 8, CY0 + BAR + (pc[1] - Y0C) * bc.s - 6, 90 * bc.s, pc[3] * bc.s + 12, BAD, 5, 10))
o.append(box(3, CX0 + lc[0] * bc.s - 8, CY0 + BAR + (lc[1] - Y0C) * bc.s - 6, 250 * bc.s, lc[3] * bc.s + 12, BAD, 5, 10))
o.append(sat_label(CX0, CY0 + bc.h + 16, "왼쪽: 옮겨 담음 · 오른쪽: 고침", INK, fade(2), 22))
o.append(p(f"position:absolute;left:1180px;top:{CY0 + 40}px;width:170px;text-align:right;font-size:22px;font-weight:700;line-height:1.4;color:{BAD}", "새로 받기 뒤<br>카드 4500원<br>장바구니 4300원", fade(3)))
W("tr1", o, "첫 함정은 받은 props를 state에 옮겨 담는 거예요. MenuCard가 받은 price를 useState(price)로 cardPrice에 담고, 화면에는 cardPrice를 그렸어요. useState의 괄호 안 값은 처음 그릴 때 한 번만 읽어요. 그다음에는 부모가 새 price를 내려보내도 cardPrice는 처음 값 그대로예요. 실제로 해 봤어요. 서버의 아메리카노 가격을 4300원으로 바꾸고 새로 받기를 눌렀어요. MenuList의 menus는 새 가격으로 바뀌었고, 담기를 누르니 장바구니에는 4300원이 들어갔어요. 그런데 카드에는 아직 4500원이 보여요. 가운데 막대를 끌면 고친 화면과 비교할 수 있어요. 부모에게서 받는 값은 다시 담지 말고 그대로 그려요. 1번 질문으로 보면 cardPrice는 price로 바로 알 수 있는 값이에요." + SHOT + SRVN + PRET)

# 2. server data kept in localStorage
CM = "components/MenuList.tsx"
o = [sec("tr2")] + head(P5, "함정 2 · 서버 메뉴를 localStorage에 넣어 두면 바뀐 가격을 못 봐요", BAD)
a2 = idx("trap_cache", CM, "useEffect(() => {")
e8 = fed("trap_cache", CM, list(range(a2, a2 + 7)) + [None, idx("trap_cache", CM, 'localStorage.setItem("menus"')], top=196, w=1060, fs=24)
o.append(e8.html())
o.append(e8.lsp(1, e8.find('localStorage.getItem("menus")'), 6, bar=LSC))
o.append(tag(e8.left + 30, e8.top + e8.h + 40, "① 서랍에 있으면 서버에 묻지 않고 끝내요", LSC, 1, 26, lead=False))
o.append(lspot_off(2))
Y0K = 322
bk = Browser(1220, 196, 604, "cache", url=url("cache"), h_css=200, y0=Y0K)
o.append(f'<div{rise(2)}>' + bk.html() + '</div>')
pk_ = pr("cache", "4500")
o.append(box(3, *rect_at(bk, Y0K, (pk_[0], pk_[1], 70, pk_[3]), 6), BAD, 5, 10))
o.append(p(f"position:absolute;left:1220px;top:{196 + bk.h + 20}px;width:604px;font-size:26px;font-weight:700;line-height:1.45;color:{INK}", "서버는 4300원인데, F5를 두 번 눌러도 4500원", fade(3)))
# drawn Application tab: the drawer holds an old copy
AY = 196 + bk.h + 110
o.append(f'<div{rise(4)} style="position:absolute;left:1220px;top:{AY}px;width:604px;box-sizing:border-box;border-radius:12px;background:#FFFFFF;border:2px solid #D0D0D0;overflow:hidden">'
         + p(f"padding:10px 18px;background:#F1F3F4;font-size:20px;color:#3C4043", "Application › Local Storage › localhost:5173")
         + '<div style="display:flex;flex-direction:row;border-top:1px solid #D0D0D0">' + p(f"width:130px;flex:none;padding:10px 18px;font-family:{MONO};font-size:20px;color:#3C4043", "menus")
         + p(f"flex:1;padding:10px 18px;font-family:{MONO};font-size:20px;color:#3C4043;white-space:nowrap;overflow:hidden", '[{"id":1,…,"price":<span style="color:' + BAD + ';font-weight:700">4500</span>,…') + '</div></div>')
o.append(p(f"position:absolute;left:96px;top:{196 + e8.h + 110}px;width:1060px;font-size:28px;line-height:1.55;color:{SUB}", "<b style=\"color:" + SRV + "\">2번 질문</b>에서 끝난 값이에요. 원본은 서버에 두고, 사본을 오래 두려면 언제 버리고 다시 받을지까지 정해야 해요", fade(5)))
W("tr2", o, "두 번째 함정은 서버에서 받은 메뉴를 localStorage에 넣어 두는 거예요. 매번 받으면 느리니 서랍에 넣어 두고 다음부터 꺼내 쓰자는 생각이에요. 위쪽 if는 서랍에 menus가 있으면 서버에 묻지 않고 그대로 끝내요. 처음 한 번은 서버에서 받아 서랍에 넣어요. 그 뒤 서버의 아메리카노를 4300원으로 바꾸고 F5를 두 번 눌렀어요. 화면은 계속 4500원이에요. 서랍에 있는 옛 사본만 읽고 있기 때문이에요. 아래는 개발자 도구의 Application 탭을 따라 그린 그림이에요. 메뉴는 2번 질문, 주인이 서버인 값이에요. 사본을 오래 들고 있으려면 언제 버리고 다시 받을지까지 정해야 하는데, 직접 만들기는 어려워요. 6파트의 TanStack Query가 이 일을 맡아요." + SHOT + SRVN + PRET)

# 3. a state put in a sibling
o = [sec("tr3", "magic")] + head(P5, "함정 3 · 장바구니를 Cart에 두면 옆의 Header가 볼 수 없어요", BAD)
CT, HD = "components/Cart.tsx", "components/Header.tsx"
e9 = fed("trap_sibling", CT, [idx("trap_sibling", CT, "function Cart"), idx("trap_sibling", CT, "useState<CartItem[]>")], top=196, w=1000, fs=24)
o.append(e9.html())
o.append(e9.tint(1, 1, 1, BAD, 0.25))
msg, code, f_, ln, col = tsc_msg("trap_sibling")
e10 = fed("trap_sibling", HD, [0, None, ln - 1], top=196 + e9.h + 40, w=1000, fs=26, squig={2: "cart"})
o.append(f'<div{rise(2)}>' + e10.html() + '</div>')
wx, wy, ww, wh = e10.word(2, "cart")
o.append(hover(wx - 40, wy + wh + 10, 640, msg, code, 3))
SN = {"App": (1430, 300), "Header": (1250, 520), "Cart": (1620, 520)}
svg = ""
for n in ("Header", "Cart"):
    (ax, ay), (bx_, by_) = SN["App"], SN[n]
    svg += f'<path d="M{ax + NW / 2:.0f},{ay + NH:.0f} C{ax + NW / 2:.0f},{ay + NH + 50:.0f} {bx_ + NW / 2:.0f},{by_ - 50:.0f} {bx_ + NW / 2:.0f},{by_:.0f}"/>'
o.append(f'<svg viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none"><g fill="none" stroke="#B9B4A8" stroke-width="3">{svg}</g></svg>')
for n, (x, y) in SN.items():
    o.append(f'<div id="sb-{n}" style="position:absolute;left:{x}px;top:{y}px;width:{NW}px;height:{NH}px;box-sizing:border-box;border-radius:12px;background:#FFFFFF;border:2px solid #CFCABF;display:flex;align-items:center;justify-content:center">'
             + p(f"font-family:{MONO};font-size:26px;font-weight:700;color:{INK}", n) + '</div>')
o.append(vchip(1640, 600, "cart", BAD, tid="sb-cart", fs=26, attrs=fade(1)))
o.append(arrow(1600, 551, 1462, 551, BAD, 2, 4, 14, dash=True))
o.append(p(f"position:absolute;left:1250px;top:600px;width:220px;font-size:22px;font-weight:700;line-height:1.4;color:{BAD}", "형제의 state는<br>볼 수 없어요", fade(2)))
o.append(vchip(1452, 386, "cart", LIFT, fs=26, attrs=fly(4, "sb-cart")))
o.append(f'<div{fade(4)} style="position:absolute;left:1630px;top:590px;width:150px;height:76px;background:#F6F5F1"></div>')
o.append(p(f"position:absolute;left:1250px;top:700px;width:574px;font-size:26px;line-height:1.55;color:{SUB}", "<b style=\"color:" + LIFT + "\">5번 질문</b> · Header와 Cart가 같이 써요 → 둘의 부모 App으로 올리고 props로 내려보내요 (89)", fade(4)))
W("tr3", o, "세 번째 함정은 값을 형제 컴포넌트에 두는 거예요. 장바구니 목록을 그리는 곳이 Cart라서 cart state를 Cart 안에 만들었어요. 그런데 머리말의 Header도 몇 잔인지 보여 줘야 해요. Header에서 cart.length를 쓰니 cart라는 이름을 찾을 수 없다는 빨간 밑줄이 생겨요. state는 그 컴포넌트 안의 변수라서, 옆에 있는 형제는 볼 수 없어요. props는 부모에서 자식으로만 내려가니 Cart가 Header에게 줄 방법도 없어요. 5번 질문으로 돌아가요. 누가 쓰나요? Header와 Cart 둘이에요. 그러면 둘의 가장 가까운 부모인 App으로 올리고, 89처럼 값과 함수를 props로 내려보내요. 지금 카페 앱이 그 모양이에요." + TSC + PRET)

# =====================================================================================================================
# Part 6: when the app grows
# =====================================================================================================================
o = [sec("tools")] + head(P6, "앱이 커지면 집마다 일을 덜어 주는 도구가 있어요 (이름만 알아 둬요)")
TOOLS = [("React Router", URLC, "주소", "readUrl과 history.replaceState를 대신해요. 쪽마다 다른 주소도 나눠요.",
          'const [params, setParams] =\n  useSearchParams();\nconst cat = params.get("cat");\nsetParams({ cat: "커피" });'),
         ("TanStack Query", SRV, "서버 데이터", "menus, loading, error와 다시 받기, 사본을 언제 버릴지를 맡아요.",
          'const { data, isPending, error } =\n  useQuery({\n    queryKey: ["menus"],\n    queryFn: loadMenus,\n  });'),
         ("Context · Zustand", LIFT, "여럿이 같이 쓰는 값", "중간 컴포넌트를 거치지 않고, 쓰는 곳에서 바로 꺼내요.",
          'const useCart = create((set) => ({\n  items: [],\n  add: (m) => set((s) => ({\n    items: [...s.items, m],\n  })),\n}));')]
CW2, CG2 = 552, 36
for k, (name, c, home, does, code) in enumerate(TOOLS):
    x = 96 + k * (CW2 + CG2)
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:{x}px;top:200px;width:{CW2}px;height:640px;box-sizing:border-box;border-radius:18px;background:#FFFFFF;border-top:10px solid {c};box-shadow:0 2px 0 #D9D6CE">'
             + p(f"position:absolute;left:32px;top:30px;font-size:24px;font-weight:700;color:{c}", e(home) + "의 집")
             + p(f"position:absolute;left:32px;top:70px;font-size:40px;font-weight:900;color:{INK};white-space:nowrap", e(name))
             + p(f"position:absolute;left:32px;top:150px;width:{CW2 - 64}px;font-size:26px;line-height:1.5;color:{SUB}", e(does))
             + f'<div style="position:absolute;left:24px;top:300px;width:{CW2 - 48}px;box-sizing:border-box;padding:20px 22px;border-radius:12px;background:{ED_BG}">'
             + "".join(p(f"font-family:{MONO};font-size:22px;line-height:1.6;white-space:pre;color:{SY['punc']}", tsx_lines([l])[0] if l else "&#160;") for l in code.split("\n")) + '</div>'
             + '</div>')
o.append(p(f"position:absolute;left:96px;top:880px;width:1728px;font-size:28px;color:{GRAY}", "참고, 읽기만 · 설치하거나 따라 치지 않아요. 다섯 질문으로 집을 먼저 정한 뒤에 고르는 도구예요", fade(4)))
W("tools", o, "앱이 커지면 현업에서는 집마다 일을 덜어 주는 도구를 써요. 오늘은 이름과 맡는 일만 알아 두고 따라 치지 않아요. React Router는 주소의 집을 맡아요. 3파트에서 손으로 만든 readUrl과 history.replaceState를 useSearchParams 한 줄로 대신하고, 메뉴 쪽과 주문 쪽처럼 쪽마다 다른 주소도 나눠 줘요. TanStack Query는 서버 데이터의 집이에요. menus, loading, error를 한 번에 돌려주고, 다시 받기와 사본을 언제 버릴지를 정해 줘요. 함정 2를 푸는 도구예요. Context와 Zustand는 여러 컴포넌트가 같이 쓰는 값을 맡아요. MenuList처럼 받아서 건네기만 하는 중간 컴포넌트를 거치지 않고, 쓰는 곳에서 바로 꺼내요. 어느 도구든 이 값의 집이 어디냐를 먼저 정한 다음에 고르는 거예요. 코드는 각 도구 공식 문서의 기본 모양을 카페 앱 이름으로 바꿔 적었어요.")

# =====================================================================================================================
# Part 7: real situations
# =====================================================================================================================
# 1. favorites decided with the five questions
o = [sec("ex1")] + head(P7, "실제 상황 1 · 메뉴 즐겨찾기 ♥의 집을 다섯 질문으로 정해요")
QA = [("1", "계산할 수 있나요?", "아니요, 손님이 누른 기록이에요", GRAY),
      ("2", "주인이 서버인가요?", "아니요, 아직 로그인이 없어요", GRAY),
      ("3", "링크로 보내도 같아야 하나요?", "아니요, 내 표시예요", GRAY),
      ("4", "이 브라우저에 남아야 하나요?", "예 → localStorage + state", LSC),
      ("5", "누가 쓰나요?", "Header(♥ 2)와 MenuCard → App", LIFT)]
for k, (n, q, a_, c) in enumerate(QA):
    y = 210 + k * 140
    o.append(f'<div{rise(k + 1)}{DIM("qa")} style="position:absolute;left:96px;top:{y}px;width:1160px;height:120px;display:flex;flex-direction:row;align-items:center;gap:26px;border-bottom:2px solid {LINE}">'
             + p(f"width:50px;flex:none;font-size:48px;font-weight:900;color:{c if c != GRAY else INK}", n)
             + '<div style="flex:1;display:flex;flex-direction:column;gap:8px">' + p(f"font-size:32px;font-weight:700;color:{INK}", e(q))
             + p(f"font-size:28px;font-weight:700;color:{c}", e(a_)) + '</div></div>')
Y0F = 120
bv = Browser(1340, 196, 484, "fav", url=url("fav"), h_css=700, y0=Y0F)
o.append(f'<div{rise(6)}>' + bv.html() + '</div>')
o.append(box(7, *bv.rect(pr("fav", "장바구니 0잔"), 6), LIFT, 5, 10))
for r_ in [x["rect"] for x in dom("fav")["button"] if x["text"].startswith("♥")]:
    if bv.vis(r_):
        o.append(box(7, *bv.rect(r_, 6), LSC, 5, 10))
o.append(sat_label(1340, 196 + bv.h + 16, "두 개 누르고 F5: ♥ 2 그대로", INK, fade(7), 22))
W("ex1", o, "새 기능을 만들어 봐요. 메뉴마다 즐겨찾기 하트를 달고, 머리말에 몇 개를 골랐는지 보여 줘요. 이 favs를 다섯 질문에 물어봐요. 1번, 계산할 수 없어요. 손님이 누른 기록이에요. 2번, 손님이 로그인하지 않으니 서버에 둘 수 없어요. 3번, 친구에게 보낼 값이 아니라 내 표시예요. 4번, 다음에 열어도 남아 있어야 해요. 그래서 localStorage에 저장하고 state로 읽어요. 5번, Header가 개수를 보여 주고 MenuCard가 하트를 그려요. 둘의 가장 가까운 부모는 App이에요. 오른쪽은 아메리카노와 모카에 하트를 누르고 F5를 누른 실제 화면이에요. 하트도, 머리말의 ♥ 2도 그대로예요." + SHOT)

# 2. favorites in code
o = [sec("ex1b")] + head(P7, "App에 favs를 두고 서랍에 저장해요. MenuList는 건네기만 해요")
pkf = [idx("fav", "App.tsx", "const [favs"), idx("fav", "App.tsx", "const [favs") + 1, idx("fav", "App.tsx", "const [favs") + 2, idx("fav", "App.tsx", "const [favs") + 3, None,
       idx("fav", "App.tsx", 'localStorage.setItem("favs"') - 1, idx("fav", "App.tsx", 'localStorage.setItem("favs"'), idx("fav", "App.tsx", 'localStorage.setItem("favs"') + 1, None,
       idx("fav", "App.tsx", "function toggleFav"), idx("fav", "App.tsx", "function toggleFav") + 1, idx("fav", "App.tsx", "function toggleFav") + 2, None,
       idx("fav", "App.tsx", "<Header"), idx("fav", "App.tsx", "<MenuList")]
e11 = fed("fav", "App.tsx", pkf, top=196, w=1180, fs=23)
o.append(e11.html())
o.append(e11.lsp(1, 0, 4, bar=LSC))
o.append(tag(e11.left + e11.w + 20, e11.cy(1), "④ 서랍에서 읽어요", LSC, 1, 24, w=330))
o.append(e11.lsp(2, 5, 3, bar=LSC))
o.append(tag(e11.left + e11.w + 20, e11.cy(6), "바뀌면 서랍에 적어요 (91)", LSC, 2, 24, w=330))
o.append(e11.lsp(3, 9, 3, bar=LIFT))
o.append(tag(e11.left + e11.w + 20, e11.cy(10), "누르면 넣거나 빼요", LIFT, 3, 24, w=330))
o.append(e11.lsp(4, 13, 2, bar=LIFT))
o.append(tag(e11.left + e11.w + 20, e11.cy(13), "⑤ 둘에게 내려보내요", LIFT, 4, 24, w=330))
o.append(lspot_off(5))
FL = 'favs={favs} onFav={onFav}'
o.append(f'<div{rise(5)} style="position:absolute;left:96px;top:{196 + e11.h + 36}px;width:1180px;box-sizing:border-box;padding:22px 28px;border-radius:16px;background:#FFFFFF;border-left:8px solid {GRAY}">'
         + p(f"font-size:26px;line-height:1.5;color:{INK}", "MenuList는 favs를 쓰지 않고 카드에 건네기만 해요. 이렇게 몇 단계를 거쳐 내려보내는 것을 <b>props 내려보내기(props drilling)</b>라고 불러요. 단계가 깊어지면 6파트의 Context나 Zustand를 꺼내요") + '</div>')
W("ex1b", o, "코드로 옮기면 이래요. favs는 91의 장바구니와 같은 모양이에요. useState에 함수를 넘겨 처음 한 번 서랍에서 읽고, favs가 바뀔 때마다 useEffect로 서랍에 적어요. toggleFav는 이미 있으면 filter로 빼고, 없으면 펼치기로 넣어요. 그리고 Header에는 favs.length를, MenuList에는 favs와 toggleFav를 내려보내요. MenuList는 favs를 직접 쓰지 않고 카드마다 fav와 onFav로 건네기만 해요. 이렇게 쓰지 않는 컴포넌트가 받아서 건네기만 하는 것을 props 내려보내기, 영어로 props drilling이라고 불러요. 지금처럼 한 단계면 괜찮아요. 단계가 여러 겹이 되면 6파트의 Context나 Zustand를 고려해요." + PRET)

# 3. quiz: six new values
o = [sec("ex2")] + head(P7, "실제 상황 2 · 처음 보는 값 여섯 개의 집을 맞혀 봐요")
QZ = [("다크 모드 켜기", "다음에 열어도 어두운 화면", "localStorage", LSC, False, 1),
      ("메뉴 목록의 쪽 번호", "3쪽을 보다가 링크로 보내기", "주소 ?page=3", URLC, False, 1),
      ("비밀번호 입력칸의 글자", "그 입력칸만 써요", "그 컴포넌트의 state", LOC, False, 2),
      ("지난 주문 내역", "휴대폰에서도 같은 내역", "서버", SRV, False, 2),
      ("쿠폰을 쓴 할인 금액", "합계와 쿠폰으로 셀 수 있어요", "계산해요", CALC, True, 3),
      ("메뉴 설명 펼치기", "그 카드만 열고 닫아요", "그 카드의 state", LOC, False, 3)]
for k, (v, hint, home, c, dash, od) in enumerate(QZ):
    x, y = 96 + (k % 2) * 880, 200 + (k // 2) * 250
    o.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:848px;height:220px;box-sizing:border-box;border-radius:18px;background:#FFFFFF;box-shadow:0 2px 0 #D9D6CE">'
             + p(f"position:absolute;left:32px;top:28px;font-size:34px;font-weight:700;color:{INK};white-space:nowrap", e(v))
             + p(f"position:absolute;left:32px;top:86px;font-size:26px;color:{SUB};white-space:nowrap", e(hint)) + '</div>')
    o.append(f'<div{rise(od)}{DELAY((k % 2) * 120)} style="position:absolute;left:{x + 32}px;top:{y + 140}px;padding:6px 18px;border-radius:10px;background:#FFFFFF;border:3px {"dashed" if dash else "solid"} {c}">'
             + p(f"font-size:28px;font-weight:700;color:{c};white-space:nowrap", e(home)) + '</div>')
W("ex2", o, "처음 보는 값 여섯 개예요. 다섯 질문으로 먼저 맞혀 보고 넘기면, 두 개씩 답이 나와요. 다크 모드는 다음에 열어도 어두워야 하니 localStorage예요. 메뉴 목록의 쪽 번호는 3쪽을 보다가 링크로 보내면 같은 쪽이 열려야 하니 주소예요. 비밀번호 입력칸의 글자는 그 입력칸만 쓰고, 남기면 안 되는 값이라 그 컴포넌트의 state예요. 지난 주문 내역은 휴대폰에서도 같아야 하니 서버예요. 쿠폰을 쓴 할인 금액은 합계와 쿠폰으로 셀 수 있으니 state가 아니라 계산해요. 메뉴 설명 펼치기는 그 카드만 열고 닫으니 카드 안의 state예요. 답이 달랐다면 어느 질문에서 갈렸는지 다시 봐요.")

# =====================================================================================================================
# wrap-up
# =====================================================================================================================
o = [sec("recap")] + head("정리", "값이 생기면 집부터 정해요")
RULES = [("1", "계산할 수 있으면 state를 만들지 않아요", "count, total, shown은 그릴 때마다 세요. 고칠 곳이 한 군데예요", CALC),
         ("2", "어디까지 남아야 하는지가 집을 정해요", "화면만이면 state, F5와 링크는 주소, 이 브라우저는 서랍, 모든 기기는 서버", URLC),
         ("3", "여럿이 쓰면 가장 가까운 부모, 하나만 쓰면 그 안", "너무 높이 올리지 말고, 형제에게 두지 말아요", LIFT)]
for k, (n, t, s, c) in enumerate(RULES):
    y = 200 + k * 190
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:170px;display:flex;flex-direction:row;align-items:center;gap:36px;border-bottom:2px solid {LINE}">'
             + p(f"width:70px;flex:none;font-size:72px;font-weight:900;color:{c}", n)
             + '<div style="display:flex;flex-direction:column;gap:12px">' + p(f"font-size:40px;font-weight:700;color:{INK}", e(t)) + p(f"font-size:28px;color:{SUB}", e(s)) + '</div></div>')
o.append(f'<div{rise(4)} style="position:absolute;left:96px;top:800px;width:1728px;display:flex;flex-direction:row;gap:36px">'
         + "".join(f'<div style="flex:1;box-sizing:border-box;padding:24px 30px;border-radius:16px;background:#FFFFFF;border-left:8px solid {RC}">'
                   + p(f"font-size:22px;font-weight:700;color:{RC}", e(h_)) + p(f"margin-top:8px;font-size:28px;font-weight:700;color:{INK}", e(t_)) + '</div>'
                   for h_, t_ in [("같이 보면 좋아요", "React 번외 2: React 렌더링 원리"), ("막히면", "React 번외 4: 공식 문서와 디버깅")]) + '</div>')
W("recap", o, "세 가지만 기억해요. 첫째, 다른 값으로 계산할 수 있으면 state를 만들지 않아요. 합계를 따로 담았다가 어긋난 1파트 장면이 이 규칙을 어긴 경우예요. 둘째, 값이 어디까지 남아야 하는지가 집을 정해요. 화면에만 있으면 state, 새로고침과 링크까지면 주소, 이 브라우저에 남으면 localStorage, 모든 기기가 같이 보면 서버예요. 셋째, 여러 컴포넌트가 쓰면 가장 가까운 부모에, 하나만 쓰면 그 안에 둬요. 너무 높이 올리거나 형제에게 두면 함정에 빠져요. state가 바뀌면 화면이 어떻게 다시 그려지는지 궁금하면 React 번외 2를, 처음 보는 오류를 만나면 React 번외 4를 같이 봐요.")

o = [sec("cheatsheet", bg="#FFFFFF")] + head("한 장 요약", "다섯 질문과 집마다 쓰는 줄")
CS = [("1 계산할 수 있나요?", "계산", CALC, True, "const total = items.reduce((s, c) => s + c.price * c.qty, 0);"),
      ("2 주인이 서버인가요?", "서버 데이터", SRV, False, 'const res = await fetch("/api/menus.json");'),
      ("3 F5·링크에도 같아야?", "주소", URLC, False, 'new URLSearchParams(location.search).get("cat")'),
      ("4 이 브라우저에 남아야?", "localStorage", LSC, False, 'localStorage.setItem("cart", JSON.stringify(cart));'),
      ("5 하나만 쓰나요?", "그 컴포넌트", LOC, False, "const [qty, setQty] = useState(1);"),
      ("5 여럿이 쓰나요?", "가장 가까운 부모", LIFT, False, "<Cart items={cart} onRemove={handleRemove} />")]
for k, (q, home, c, dash, code) in enumerate(CS):
    y = 200 + k * 118
    o.append(f'<div style="position:absolute;left:96px;top:{y}px;width:1728px;height:118px;display:flex;flex-direction:row;align-items:center;gap:28px;border-top:2px solid {LINE}">'
             + p(f"width:400px;flex:none;font-size:28px;font-weight:700;color:{INK}", e(q))
             + f'<div style="width:300px;flex:none"><div style="display:inline-block;padding:6px 16px;border-radius:10px;border:3px {"dashed" if dash else "solid"} {c}">' + p(f"font-size:26px;font-weight:700;color:{c};white-space:nowrap", e(home)) + '</div></div>'
             + p(f"flex:1;font-family:{MONO};font-size:22px;color:{INK};white-space:nowrap", light(code)) + '</div>')
o.append(p(f"position:absolute;left:96px;top:{200 + 6 * 118 + 30}px;width:1728px;font-size:26px;color:{SUB}", "위에서부터 물어보고, 처음 예가 나온 곳에서 멈춰요. 앱이 커지면: 주소 React Router, 서버 데이터 TanStack Query, 여럿이 쓰는 값 Context · Zustand"))
W("cheatsheet", o, "다섯 질문과 집마다 쓰는 대표 줄을 한 장에 모았어요. 위에서부터 차례로 묻고, 처음 예가 나온 곳에서 멈춰요. 계산은 reduce처럼 그릴 때 세는 줄, 서버 데이터는 fetch, 주소는 URLSearchParams, 서랍은 localStorage.setItem, 한 컴포넌트는 useState, 여럿이 쓰면 부모가 props로 내려보내요. 맨 아래는 앱이 커질 때 집마다 쓰는 도구 이름이에요. 새 기능을 만들 때 이 장을 옆에 두고 값마다 물어봐요.")

# ---------- order and toc ----------
PARTS = [("Lightbulb", BAD, P1[3:], "why", "why3"), ("Home", INK, P2[3:], "big", "mini"), ("Search", LOC, P3[3:], "local", "ls"), ("CheckCircle", URLC, P4[3:], "map", "same"),
         ("Warning", BAD, P5[3:], "tr1", "tr3"), ("Tool", SRV, P6[3:], "tools", "tools"), ("Star", LSC, P7[3:], "ex1", "ex2")]
for key, part, start in [("p1", P1, "why"), ("p2", P2, "big"), ("p3", P3, "local"), ("p4", P4, "map"), ("p5", P5, "tr1"), ("p6", P6, "tools"), ("p7", P7, "ex1")]:
    SECTIONS[key] = {"description": part[3:], "start": start}
SECTIONS["wrap"] = {"description": "정리", "start": "recap"}
want = ["cover", "toc", "why", "why2", "why3", "big", "ask", "mini", "local", "lift", "toohigh", "calc", "server1", "server2", "url1", "url2", "ls",
        "map", "table", "same", "tr1", "tr2", "tr3", "tools", "ex1", "ex1b", "ex2", "recap", "cheatsheet"]
if sorted(want) == sorted(ORDER):
    ORDER[:] = want
else:
    print("missing:", [w for w in want if w not in ORDER], "extra:", [w for w in ORDER if w not in want])
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
SECTIONS["intro"] = {"description": "들어가기", "start": "cover"}
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a_, b_) in enumerate(PARTS):
    x, y = 96 + (i // 4) * 884, 220 + (i % 4) * 160
    rg = f"{page.get(a_, 0)}쪽" if a_ == b_ else f"{page.get(a_, 0)}–{page.get(b_, 0)}쪽"
    t.append(f'<div{rise(1)}{DELAY(i * 70)} style="position:absolute;left:{x}px;top:{y}px;width:844px;height:136px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:60px;font-size:64px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:48px;height:48px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:38px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{rg}</p></div>')
t.append(f'<p style="position:absolute;left:980px;top:{220 + 3 * 160 + 40}px;width:844px;font-size:30px;color:{SUB}">{page.get("recap", 0)}–{page.get("cheatsheet", 0)}쪽은 정리와 한 장 요약이에요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트는 기준 없이 값을 두었을 때 생기는 일을 봐요. 2파트는 값이 사는 집 다섯 곳을 그림 한 장에 그리고 다섯 질문으로 바꿔요. 3파트는 카페 앱의 값을 하나씩 집에 넣어요. 4파트는 지도와 표로 한눈에 비교하고, 5파트는 자주 빠지는 함정 셋이에요. 6파트는 앱이 커질 때 쓰는 도구 이름이고, 7파트는 즐겨찾기를 직접 정하고 여섯 값을 맞혀 봐요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-09T10:00:00Z"}, "lists": "js", "title": "React 번외 3: 상태 관리 설계", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
