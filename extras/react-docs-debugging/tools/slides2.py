# Slides of the extra deck, part 4 to the end, toc and deck.json. Run through gen.py after slides.py.

V_REACT, V_TW = RES["react"], RES["tailwind"]

# =====================================================================================================================
# Part 4: official docs
# =====================================================================================================================
o = [sec("r1")] + head(P4, "질문마다 찾아갈 공식 문서가 정해져 있어요", DOC)
DOCS_ = [("React 문법, hook, 컴포넌트", "react.dev", "useState, useEffect, key, props", "ko.react.dev (한국어판)"),
         ("JavaScript, 브라우저 기능", "developer.mozilla.org", "filter, fetch, Response.ok, localStorage", "/ko 한국어판, 영어판이 더 최신"),
         ("개발 서버, proxy, 빌드", "vite.dev", "server.proxy, npm run build", "vite.config.ts를 고칠 때"),
         ("클래스 이름", "tailwindcss.com/docs", "p-6, text-amber-900, hover:", "84의 치트시트, Play도 같이"),
         ("타입, 빨간 밑줄 메시지", "typescriptlang.org", "type, ?, string | null", "TS2345 같은 번호로 찾기")]
o.append(f'<div style="position:absolute;left:96px;top:206px;width:1728px;height:50px;display:flex;flex-direction:row;align-items:center;border-bottom:3px solid {INK}">'
         + p(f"width:470px;font-size:24px;font-weight:700;color:{SUB}", "이런 게 궁금하면") + p(f"width:470px;font-size:24px;font-weight:700;color:{SUB}", "여기로 가요")
         + p(f"width:470px;font-size:24px;font-weight:700;color:{SUB}", "이 덱에 나온 예") + p(f"font-size:24px;font-weight:700;color:{SUB}", "덧붙임") + '</div>')
for k, (q_, site, ex, memo) in enumerate(DOCS_):
    y = 268 + k * 108
    o.append(f'<div{rise(1)}{DELAY(k * 80)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:100px;display:flex;flex-direction:row;align-items:center;border-bottom:2px solid {LINE}">'
             + p(f"width:470px;flex:none;font-size:28px;font-weight:700;color:{INK};word-break:keep-all", e(q_))
             + p(f"width:470px;flex:none;font-family:{MONO};font-size:27px;font-weight:700;color:{DOC};white-space:nowrap", e(site))
             + p(f"width:470px;flex:none;box-sizing:border-box;padding-right:20px;font-family:{MONO};font-size:22px;color:{SUB};word-break:keep-all", e(ex))
             + p(f"flex:1;font-size:23px;color:{GRAY};word-break:keep-all", e(memo)) + '</div>')
o.append(tint(2, 96 + 470 - 14, 268, 470, 5 * 108 - 8, DOC, 0.12))
o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:{268 + 5 * 108 + 24}px;width:1728px;box-sizing:border-box;padding:22px 30px;border-left:8px solid {DOC};background:#FFFFFF;border-radius:0 16px 16px 0">'
         + p(f"font-size:28px;line-height:1.5;color:{INK}", "블로그 글보다 공식 문서를 먼저 봐요. 그 도구를 만든 사람이 쓰고, 새 버전이 나오면 같이 고쳐요") + '</div>')
o.append(why("검색 결과 맨 위의 아무 글보다, 만든 곳이 쓴 문서가 지금 버전과 맞아요", 3))
W("r1", o, "무엇이 궁금한지에 따라 찾아갈 공식 문서가 정해져 있어요. React 문법과 hook은 react.dev예요. 한국어판 ko.react.dev도 있어요. filter, fetch처럼 JavaScript와 브라우저가 주는 기능은 MDN, developer.mozilla.org예요. 주소 뒤에 ko를 붙이면 한국어판인데, 영어판이 더 빨리 고쳐져요. 개발 서버와 proxy는 vite.dev, 클래스 이름은 84에서 본 Tailwind 문서, 타입과 빨간 밑줄 메시지는 TypeScript 문서예요. 공식 문서는 그 도구를 만든 사람들이 쓰고 새 버전이 나오면 같이 고쳐요. 그래서 블로그 글보다 먼저 봐요.")

o = [sec("r2")] + head(P4, "react.dev는 Learn(배우기)과 Reference(찾아보기) 두 갈래예요", DOC)
LEARN_SIDE = [("LEARN REACT", "head"), ("Describing the UI", "sec"), ("Your First Component", "item"), ("Passing Props to a Component", "item", "86"), ("Rendering Lists", "item", "87"),
              ("Adding Interactivity", "sec"), ("Responding to Events", "item"), ("State: A Component's Memory", "on", "88"), ("Updating Arrays in State", "item"),
              ("Escape Hatches", "sec"), ("Synchronizing with Effects", "item")]
REF_SIDE = [("react@19", "head"), ("Hooks", "sec"), ("useContext", "item"), ("useEffect", "item"), ("useMemo", "item"), ("useRef", "item"), ("useState", "on"),
            ("Components", "sec"), ("<StrictMode>", "item"), ("react-dom", "head"), ("createRoot", "item")]
DW, DHH = 846, 600
lb = (dh("State: A Component's Memory", 3) + dp("Components often need to change what's on the screen as a result of an interaction.")
      + p(f"margin-top:12px;font-family:{SANS};font-size:19px;color:#6B7280", "예제와 설명이 이어지는 글이에요. 위에서 아래로 읽어요"))
rb = (dh("useState", 2) + dp("<code>useState</code> is a React Hook that lets you add a state variable to your component.")
      + dcode("const [state, setState] = useState(initialState)", 16)
      + p(f"margin-top:12px;font-family:{SANS};font-size:19px;color:#6B7280", "함수 하나의 모든 것을 적은 사전이에요. 필요한 칸만 찾아 읽어요"))
o.append(docpage(96, 196, DW, DHH, "react.dev/learn/state-a-components-memory", LEARN_SIDE, lb, attrs=rise(1), sw=390))
o.append(docpage(96 + DW + 36, 196, DW, DHH, "react.dev/reference/react/useState", REF_SIDE, rb, attrs=rise(2), sw=250))
SB_Y = 196 + BAR + 14
def side_y(side, idx):
    y = SB_Y
    for k, (t, kind) in enumerate(side[:idx]):
        y += {"head": 16 + 6 + 22, "sec": 12 + 30, "item": 8 + 29, "on": 8 + 8 + 29}[kind]
    return y + {"head": 26, "sec": 20, "item": 18, "on": 22}[side[idx][1]]
o.append(p(f"position:absolute;left:96px;top:{196 + DHH + 28}px;width:{DW}px;font-size:28px;font-weight:700;color:{DOC}", "처음 배울 때: Learn", fade(3)))
o.append(note(96, 196 + DHH + 76, DW, "86, 87, 88에서 배운 내용이 차례로 있어요. 수업 다음에 읽으면 복습이 돼요", size=24, attrs=fade(3)))
o.append(p(f"position:absolute;left:{96 + DW + 36}px;top:{196 + DHH + 28}px;width:{DW}px;font-size:28px;font-weight:700;color:{DOC}", "쓰다가 궁금할 때: Reference", fade(4)))
o.append(note(96 + DW + 36, 196 + DHH + 76, DW, "useState를 쓰다 막히면 왼쪽 목록에서 그 이름을 바로 눌러요", size=24, attrs=fade(4)))
W("r2", o, "react.dev는 두 갈래로 나뉘어요. Learn은 배우는 글이에요. Describing the UI에 86의 Passing Props to a Component, 87의 Rendering Lists가 있고, Adding Interactivity에 88의 State: A Component's Memory가 있어요. 예제와 설명이 이어지니 위에서 아래로 읽어요. Reference는 사전이에요. Hooks 아래에 useState, useEffect처럼 함수 이름이 줄지어 있고, 한 페이지에 그 함수의 모든 것이 적혀 있어요. 처음 배울 때는 Learn, 쓰다가 궁금한 것이 생기면 Reference로 가요. 한국어판 ko.react.dev도 같은 구조예요." + DOCS + " 왼쪽 목록은 일부만 옮겼어요.")

o = [sec("r3")] + head(P4, "Reference 한 페이지는 위에서부터 이 순서로 읽어요", DOC)
TOC_ = [("ON THIS PAGE", "head"), ("Reference", "sec"), ("useState(initialState)", "item"), ("Parameters", "item"), ("Returns", "on"), ("Caveats", "item"), ("set functions", "item"),
        ("Usage", "sec"), ("Adding state to a component", "item"), ("Updating objects and arrays", "item"), ("Troubleshooting", "sec"),
        ("…logging gives me the old value", "item"), ("…Too many re-renders", "item")]
body3 = (dh("useState", 1)
         + dp("Call <code>useState</code> at the top level of your component to declare a state variable.")
         + dcode("const [age, setAge] = useState(28);", 18)
         + dh("Returns", 3)
         + dp("<code>useState</code> returns an array with exactly two values:")
         + dp("1. The current state. During the first render, it will match the <code>initialState</code> you have passed.")
         + dp("2. The <code>set</code> function that lets you update the state to a different value and trigger a re-render."))
o.append(docpage(96, 196, 1120, 740, "react.dev/reference/react/useState", TOC_, body3, sw=360, tid="r3-doc"))
ORD = [("1", "맨 위 한 줄과 코드", "무엇을 하는 함수인지"), ("2", "Parameters, Returns", "무엇을 넣고 무엇을 돌려받는지"), ("3", "Usage", "실제로 쓰는 예제"),
       ("4", "Caveats", "지켜야 할 규칙"), ("5", "Troubleshooting", "자주 막히는 상황과 답")]
for k, (n_, t_, d_) in enumerate(ORD):
    y = 196 + k * 150
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:1270px;top:{y}px;width:554px;height:130px;display:flex;flex-direction:row;align-items:center;gap:22px;border-bottom:2px solid {LINE}">'
             + p(f"width:56px;height:56px;flex:none;border-radius:50%;background:{DOC};color:#FFFFFF;font-size:30px;font-weight:900;line-height:56px;text-align:center", n_)
             + '<div>' + p(f"font-size:29px;font-weight:700;color:{INK};white-space:nowrap", e(t_)) + p(f"margin-top:4px;font-size:23px;color:{SUB}", e(d_)) + '</div></div>')
o.append(spot(2, 96 + 360 + 30, 196 + BAR + 250, 1120 - 360 - 60, 300, pad=6, dim=0.35))
o.append(spot_off(3))
o.append(why("Reference는 다 읽지 않아요. 지금 궁금한 칸 하나를 왼쪽 목록에서 골라 가요", 5))
W("r3", o, "Reference 페이지는 모두 같은 순서로 짜여 있어서 순서만 알면 어느 페이지든 읽을 수 있어요. 1 맨 위의 한 줄과 코드는 무엇을 하는 함수인지예요. 2 Parameters는 넣는 값, Returns는 돌려받는 값이에요. useState의 Returns에는 exactly two values라고 적혀 있어요. 첫째는 지금 state, 둘째는 값을 바꾸고 다시 그리게 하는 set 함수예요. 88에서 const 대괄호 qty, setQty로 받은 두 값이 바로 이것이에요. 3 Usage는 실제로 쓰는 예제, 4 Caveats는 지켜야 할 규칙, 5 Troubleshooting은 자주 막히는 상황과 답이에요. 다 읽지 않고 지금 궁금한 칸 하나만 골라 가요." + DOCS + " 왼쪽 목록은 페이지 안 목차를 줄여 옮겼어요.")

o = [sec("r4")] + head(P4, "색 상자 세 가지: Pitfall은 꼭, Deep Dive는 나중에, Note는 덧붙임", DOC)
pit_code = dcode("function handleClick() {\n  setName('Robin');\n  console.log(name); // Still \"Taylor\"!\n}", 20)
o.append(f'<div{rise(1)} style="position:absolute;left:96px;top:196px;width:1000px">'
         + callout("Pitfall", "", "Calling the <code>set</code> function <b>does not</b> change the current state in the already executing code:" + pit_code
                   + "It only affects what <code>useState</code> will return starting from the <i>next</i> render.", fs=22) + '</div>')
o.append(tag(1120, 290, "88에서 두 번 눌러도 1만 올랐던 까닭", OR, 2, 26))
o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:590px;width:1000px">'
         + callout("Deep Dive", "What are good alternatives to data fetching in Effects?",
                   f'<span style="display:inline-block;margin-top:6px;padding:6px 16px;border-radius:18px;background:#FFFFFF;border:2px solid #6B4FBB;color:#6B4FBB;font-weight:700">Show Details ▾</span>', fs=22) + '</div>')
o.append(tag(1120, 660, "접혀 있어요. 처음엔 그냥 넘어가도 돼요", PUR, 3, 26))
o.append(f'<div{rise(4)} style="position:absolute;left:96px;top:790px;width:1000px">'
         + callout("Note", "", "An Effect lets you keep your component synchronized with some external system (like a chat service).", fs=21) + '</div>')
o.append(tag(1120, 850, "본문을 돕는 짧은 덧붙임", GR, 4, 26))
o.append(why("Pitfall 상자만 골라 읽어도 자주 하는 실수의 반은 피해요", 5))
W("r4", o, "react.dev에는 색 상자가 세 가지 있어요. 빨간 Pitfall은 많이 하는 실수라서 꼭 읽어요. useState 페이지의 Pitfall은 set 함수를 불러도 이미 돌고 있는 코드의 값은 바뀌지 않는다고 해요. setName 다음 줄의 console.log는 여전히 Taylor를 찍어요. 88에서 setQty를 두 번 불러도 1만 올랐던 까닭이 바로 이것이에요. 보라 Deep Dive는 더 깊은 이야기예요. 처음에는 접혀 있으니 넘어가도 되고, 나중에 궁금할 때 Show Details를 눌러요. 초록 Note는 본문을 돕는 덧붙임이에요." + DOCS + " Note 상자의 문장은 useEffect 페이지에서 옮겼고, 원문은 뒤에 예가 더 이어져요.")

o = [sec("r5")] + head(P4, "Troubleshooting에 내가 본 증상이 그대로 있을 때가 많아요", DOC)
body5 = (p(f"font-family:{SANS};font-size:17px;font-weight:700;letter-spacing:1px;color:#6B7280", "useEffect › Troubleshooting")
         + dh("My Effect runs twice when the component mounts", 3)
         + dp("When Strict Mode is on, in development, React runs setup and cleanup one extra time before the actual setup.", 22, ' id="r5-q"')
         + dp("This is a stress-test that verifies your Effect’s logic is implemented correctly.", 20, color="#6B7280"))
o.append(docpage(96, 196, 1000, 440, "react.dev/reference/react/useEffect", [("Troubleshooting", "sec"), ("My Effect runs twice…", "on"), ("My Effect runs after every…", "item"), ("My Effect keeps…", "item")], body5, sw=300, tid="r5-doc"))
o.append(tint(2, 96 + 300 + 34, 352, 652, 76, DOC, 0.18))
okr = net_rows("ok")
o.append(devtools(1160, 196, 664, 300, "Network", netpanel(okr, 664, fs=21), attrs=rise(1)))
o.append(box(1, 1160 + 6, 196 + 49 + 46 + 42 + 36 + 2, 652, 2 * 42 - 4, NET, 4, 8))
o.append(tag(1160, 196 + 300 + 40, "menus.json이 두 번 가요. 고장일까요?", NET, 1, 26, lead=False))
o.append(f'<div{rise(3)} style="position:absolute;left:1160px;top:610px;width:664px;box-sizing:border-box;padding:24px 28px;border-left:8px solid {DOC};background:#FFFFFF;border-radius:0 16px 16px 0">'
         + p(f"font-size:27px;line-height:1.55;color:{INK}", "개발 중에만 한 번 더 실행해 보는 거예요. <b>npm run build</b>로 만든 실제 사이트에서는 한 번이에요") + '</div>')
o.append(p(f"position:absolute;left:96px;top:780px;width:1728px;font-size:27px;color:{SUB}", "증상을 영어로 짧게 바꿔 그 페이지에서 Ctrl+F(Mac은 Cmd+F)로 찾아도 돼요: runs twice, old value, re-renders", fade(4)))
W("r5", o, "Network에서 menus.json 요청이 두 번 가는 것을 보고 고장이라고 생각할 수 있어요. useEffect 페이지 맨 아래 Troubleshooting에 My Effect runs twice when the component mounts라는 질문이 그대로 있어요. Strict Mode가 켜져 있으면 개발 중에 React가 setup과 cleanup을 한 번 더 실행한다고 적혀 있어요. 86과 92에서 본 두 번 찍히는 줄도 이것이에요. 실제 사이트로 만들면 한 번만 가요. Troubleshooting은 자주 막히는 증상을 질문 모양으로 모아 둔 곳이라, 증상을 영어로 짧게 바꿔 페이지 안에서 찾아보면 좋아요." + DOCS + PANEL + " 두 번째 요청도 200이에요.")

o = [sec("r6")] + head(P4, "문서와 글은 버전부터 맞춰요. 우리 프로젝트는 React 19, Tailwind 4예요", DOC)
pk = Ed(96, 196, 640, ["{", '  "dependencies": {', f'    "react": "^{V_REACT}",', '    "react-dom": "^' + V_REACT + '",', f'    "tailwindcss": "^{V_TW}"', "  }", "}"], fname="package.json", fs=24, path="my-cafe (일부)", min_fs=18, clip=True)
o.append(pk.html())
o.append(pk.boxw(1, 2, f'"^{V_REACT}"', DOC))
o.append(pk.boxw(1, 4, f'"^{V_TW}"', DOC))
o.append(note(96, pk.top + pk.h + 24, 640, "터미널에서는 <code>npm ls react</code>로도 봐요. 글을 읽기 전에 그 글이 몇 버전 기준인지, 언제 썼는지부터 봐요", size=24))
CMP = [("React", "옛 글 (React 17까지)", "ReactDOM.render(\n  <App />,\n  root\n)", "우리 main.tsx (82)", 'createRoot(\n  document.getElementById("root")!\n).render(…)',
        "In React 19, we're removing <code>ReactDOM.render</code>"),
       ("Tailwind", "옛 글 (v3)", "tailwind.config.js\n@tailwind base;\n@tailwind components;\n@tailwind utilities;", "우리 index.css (84)", '@import "tailwindcss";', "v4는 설정 파일 없이 import 한 줄이에요")]
for k, (tool, a_t, a_c, b_t, b_c, src) in enumerate(CMP):
    y = 196 + k * 380
    o.append(p(f"position:absolute;left:800px;top:{y}px;font-size:30px;font-weight:900;color:{INK}", tool, rise(2 + k)))
    o.append(f'<div{rise(2 + k)} style="position:absolute;left:800px;top:{y + 54}px;width:1024px;height:230px;display:flex;flex-direction:row;gap:24px">'
             + f'<div style="flex:1;box-sizing:border-box;padding:20px 24px;border-radius:14px;background:#FFFFFF;border:3px solid {RED}">' + p(f"font-size:23px;font-weight:700;color:{RED}", "✕ " + e(a_t))
             + p(f"margin-top:14px;font-family:{MONO};font-size:20px;line-height:1.5;color:{INK};white-space:pre", e(a_c)) + '</div>'
             + f'<div style="flex:1;box-sizing:border-box;padding:20px 24px;border-radius:14px;background:#FFFFFF;border:3px solid {GR}">' + p(f"font-size:23px;font-weight:700;color:{GR}", "✓ " + e(b_t))
             + p(f"margin-top:14px;font-family:{MONO};font-size:20px;line-height:1.5;color:{INK};white-space:pre", e(b_c)) + '</div></div>')
    o.append(p(f"position:absolute;left:800px;top:{y + 300}px;width:1024px;font-size:22px;color:{SUB}", src + (" (React 19 업그레이드 안내)" if k == 0 else ""), fade(2 + k)))
o.append(why("옛 버전 글의 코드를 붙이면 오류가 나거나 아무 일도 안 일어나요", 4))
W("r6", o, "문서나 글을 읽기 전에 버전부터 맞춰요. package.json을 열면 우리 프로젝트는 React 19와 Tailwind 4예요. 검색해서 나온 옛 글에는 ReactDOM.render로 앱을 그리는 코드가 있어요. React 19 업그레이드 안내에 ReactDOM.render를 없앤다고 적혀 있고, 82에서 본 우리 main.tsx는 createRoot를 써요. Tailwind도 v3 글은 tailwind.config.js와 at tailwind 세 줄을 쓰지만, 84에서 쓴 v4는 index.css에 import 한 줄이에요. 옛 글을 따라 하면 오류가 나거나 아무 모양도 안 나와요. 글을 읽을 때는 몇 버전 기준인지, 언제 썼는지부터 확인해요." + " package.json은 실제 설치한 버전이에요. React 문장은 react.dev 블로그의 React 19 업그레이드 안내에서 옮겼어요.")

# =====================================================================================================================
# Part 5: search and AI
# =====================================================================================================================
o = [sec("q1")] + head(P5, "검색어는 오류 문장에서 내 이름을 빼고 만들어요", DOC)
QFS = 30
raw = "Uncaught TypeError: menus.filter is not a function at MenuList (MenuList.tsx:15:23)"
o.append(p(f"position:absolute;left:96px;top:206px;font-size:26px;font-weight:700;color:{SUB}", "Console의 오류 문장"))
o.append(p(f"position:absolute;left:96px;top:256px;width:1728px;box-sizing:border-box;padding:22px 28px;border-radius:14px;background:#FCEBEB;font-family:{MONO};font-size:{QFS}px;color:#C5221F;white-space:nowrap", e(raw), ' id="q1-raw"'))
def qx(chars):
    return 96 + 28 + chars * QFS * 0.6
for k, (a_, b_) in enumerate([(raw.index("menus."), raw.index("menus.") + 5), (raw.index(" at MenuList") + 1, len(raw))]):
    o.append(f'<div{fade(1)}{DELAY(k * 150)} style="position:absolute;left:{qx(a_)}px;top:{256 + 22 + QFS * 0.62}px;width:{(b_ - a_) * QFS * 0.6}px;height:4px;background:{INK}"></div>')
o.append(tag(qx(raw.index(" at MenuList")) + 10, 256 + 120, "내 변수, 컴포넌트, 파일, 줄 번호는 남에게 없어요", INK, 1, 25, lead=False))
o.append(arrow(960, 420, 960, 470, GRAY, 2, 5, 16))
o.append(p(f"position:absolute;left:96px;top:484px;width:1728px;box-sizing:border-box;padding:22px 28px;border-radius:14px;background:#FFFFFF;border:3px solid {DOC};font-family:{MONO};font-size:{QFS}px;color:{INK};white-space:nowrap", '🔍  "filter is not a function" react fetch json', rise(2)))
o.append(note(96, 580, 1728, "오류 문장의 고정된 부분은 큰따옴표로 묶고, 쓰는 도구(react)와 하던 일(fetch json)을 붙여요", size=25, attrs=fade(2)))
RANK = [("1", "공식 문서", "react.dev, MDN, vite.dev", DOC), ("2", "GitHub 이슈", "만든 사람이 직접 답해요. 닫힌 날짜와 버전 확인", BL),
        ("3", "Stack Overflow", "답의 날짜와 표, 버전부터 봐요", OR), ("4", "블로그", "글 쓴 날짜와 버전이 맞을 때만", GRAY)]
for k, (n_, t_, d_, c_) in enumerate(RANK):
    x = 96 + k * 442
    o.append(f'<div{rise(3)}{DELAY(k * 80)} style="position:absolute;left:{x}px;top:690px;width:410px;height:230px;box-sizing:border-box;padding:24px 26px;border-radius:16px;background:#FFFFFF;border:3px solid {c_}">'
             + p(f"font-size:40px;font-weight:900;color:{c_}", n_) + p(f"margin-top:6px;font-size:29px;font-weight:700;color:{INK};white-space:nowrap", t_)
             + p(f"margin-top:10px;font-size:23px;line-height:1.45;color:{SUB};word-break:keep-all", e(d_)) + '</div>')
o.append(p(f"position:absolute;left:96px;top:640px;font-size:24px;font-weight:700;color:{SUB}", "믿는 순서", fade(3)))
W("q1", o, "검색어는 오류 문장에서 나만 쓰는 이름을 빼고 만들어요. menus는 내가 지은 변수 이름이고, MenuList와 파일 이름, 줄 번호도 다른 사람 코드에는 없어요. 이런 것을 넣으면 검색 결과가 안 나와요. 오류 문장의 고정된 부분인 filter is not a function을 큰따옴표로 묶고, 쓰는 도구 react와 하던 일 fetch json을 붙여요. 결과는 믿는 순서가 있어요. 1 공식 문서, 2 GitHub 이슈는 만든 사람이 직접 답하는 곳이라 닫힌 날짜와 버전을 봐요. 3 Stack Overflow는 답의 날짜와 표, 버전부터 봐요. 4 블로그는 날짜와 버전이 우리와 맞을 때만 따라 해요.")

o = [sec("a1")] + head(P5, "AI에게는 기대한 것, 실제로 본 것, 해 본 것을 같이 줘요", AIC)
AW = 846
o.append(f'<div{rise(1)} style="position:absolute;left:96px;top:196px;width:{AW}px;height:580px;box-sizing:border-box;padding:30px 34px;border-radius:18px;background:#FFFFFF;border:3px solid {RED}">'
         + p(f"font-size:28px;font-weight:900;color:{RED}", "✕ 이렇게 물으면")
         + p(f"margin-top:26px;padding:22px 26px;border-radius:14px;background:#F1F3F4;font-size:30px;color:{INK}", "메뉴판이 안 나와요. 고쳐 주세요")
         + p(f"margin-top:30px;font-size:25px;line-height:1.6;color:{SUB};word-break:keep-all", "AI는 내 화면도 코드도 못 봐요. 그럴듯한 원인 열 가지를 늘어놓거나, 짐작으로 코드를 통째로 바꿔요") + '</div>')
GOOD = [("기대한 것", "메뉴 카드 네 장이 보여야 해요", INK), ("실제로 본 것", "하얀 화면. Console: TypeError: menus.filter is not a function (MenuList.tsx 15번째 줄)", RED),
        ("해 본 것", "Network의 menus.json은 200이에요. Response는 { \"menus\": [ … ] } 모양이에요", NET), ("코드", "MenuList.tsx의 useEffect 부분 (15줄 남짓)", BL)]
g = f'<div{rise(2)} style="position:absolute;left:{96 + AW + 36}px;top:196px;width:{AW}px;height:580px;box-sizing:border-box;padding:30px 34px;border-radius:18px;background:#FFFFFF;border:3px solid {GR}">' + p(f"font-size:28px;font-weight:900;color:{GR}", "✓ 이렇게 물어요")
for t_, d_, c_ in GOOD:
    g += (f'<div style="margin-top:22px;padding-left:20px;border-left:6px solid {c_}">' + p(f"font-size:24px;font-weight:700;color:{c_}", t_)
          + p(f"margin-top:4px;font-size:24px;line-height:1.45;color:{INK};word-break:keep-all;overflow-wrap:anywhere", e(d_)) + '</div>')
o.append(g + '</div>')
o.append(p(f"position:absolute;left:96px;top:820px;width:1728px;font-size:28px;font-weight:700;color:{INK}", "2파트와 3파트에서 모은 단서가 그대로 질문이 돼요. 내 이름이 든 코드와 오류는 여기서는 넣어요", fade(3)))
o.append(why("단서를 같이 주면 AI가 짐작하지 않고 그 단서에서 원인을 찾아요", 3))
W("a1", o, "AI에게 물을 때도 단서가 있어야 정확한 답이 와요. 메뉴판이 안 나와요, 고쳐 주세요라고만 하면 AI는 내 화면도 코드도 못 보니까 그럴듯한 원인을 열 가지쯤 늘어놓거나 코드를 통째로 바꿔요. 오른쪽처럼 네 가지를 같이 줘요. 기대한 것은 카드 네 장, 실제로 본 것은 하얀 화면과 Console의 오류 문장과 줄 번호, 해 본 것은 Network에서 menus.json이 200이고 Response가 menus로 감싼 모양이라는 것, 그리고 그 부분의 코드예요. 2파트와 3파트에서 모은 단서가 그대로 질문이 돼요. 검색과 달리 AI에게는 내 이름이 든 오류와 코드를 그대로 넣어요. 비밀번호나 토큰 같은 값은 넣지 않아요.")

o = [sec("a2")] + head(P5, "튜터 키트에서는 명령 하나로 같은 순서를 밟아요", AIC)
TUT = [("/error", "오류 문장을 붙여 넣으면 어디부터 볼지 같이 읽어요"), ("/hint", "답 대신 다음에 볼 곳을 한 단계씩 알려 줘요"),
       ("/why", "이 문법이나 구조가 왜 필요한지 막히는 장면으로 보여 줘요"), ("/explain", "개념을 그림과 쉬운 말로 풀어 줘요")]
term = (f'<div style="position:absolute;left:96px;top:196px;width:1000px;height:200px;box-sizing:border-box;border-radius:14px;background:#1E1E1E;padding:26px 30px;box-shadow:0 18px 40px rgba(29,35,48,0.18)">'
        + p(f"font-family:{MONO};font-size:20px;color:#9AA0A6", "claude (my-cafe)")
        + p(f"margin-top:20px;font-family:{MONO};font-size:25px;line-height:1.55;color:#F2F2F2;word-break:break-all", f'<span style="color:{"#E7A64C"}">&gt;</span> /error TypeError: menus.filter is not a function at MenuList (MenuList.tsx:15:23)')
        + '</div>')
o.append(term)
o.append(tag(96, 440, "↑ 오류 문장을 그대로 붙여 넣어요", AIC, 1, 26, lead=False))
for k, (c_, d_) in enumerate(TUT):
    y = 500 + k * 96
    o.append(f'<div{rise(2)}{DELAY(k * 80)} style="position:absolute;left:96px;top:{y}px;width:1000px;height:80px;display:flex;flex-direction:row;align-items:center;gap:24px;border-bottom:2px solid {LINE}">'
             + p(f"width:160px;flex:none;font-family:{MONO};font-size:28px;font-weight:700;color:{AIC}", c_) + p(f"flex:1;font-size:25px;color:{INK};word-break:keep-all", e(d_)) + '</div>')
o.append(f'<div{rise(3)} style="position:absolute;left:1180px;top:196px;width:644px;box-sizing:border-box;padding:30px 34px;border-radius:18px;background:#FFFFFF;border:3px solid {AIC}">'
         + p(f"font-size:28px;font-weight:900;color:{AIC}", "튜터가 하지 않는 것")
         + p(f"margin-top:18px;font-size:25px;line-height:1.65;color:{INK};word-break:keep-all", "정답 코드를 통째로 써 주지 않아요. 배운 범위 안에서 다음에 볼 곳을 짚어 줘요. 고치는 손은 내 손이에요") + '</div>')
o.append(f'<div{rise(4)} style="position:absolute;left:1180px;top:560px;width:644px;box-sizing:border-box;padding:30px 34px;border-left:8px solid {AIC};background:#FFFFFF;border-radius:0 16px 16px 0">'
         + p(f"font-size:25px;line-height:1.65;color:{INK};word-break:keep-all", "/error 뒤에도 한 문장을 더해요<br><b>기대:</b> 카드 네 장<br><b>해 본 것:</b> menus.json 200") + '</div>')
o.append(why("튜터는 답을 주기보다 혼자 찾는 순서를 같이 밟게 해서, 다음엔 혼자 풀 수 있어요", 4))
W("a2", o, "수업에서 설치한 튜터 키트에는 막혔을 때 쓰는 명령이 있어요. slash error 뒤에 Console의 오류 문장을 그대로 붙여 넣으면 이 오류를 어디부터 읽을지 같이 짚어 줘요. slash hint는 답 대신 다음에 볼 곳을 한 단계씩 알려 주고, slash why는 이 문법이 왜 필요한지, slash explain은 개념을 쉬운 말로 풀어 줘요. 튜터는 정답 코드를 통째로 써 주지 않아요. 배운 범위 안에서 다음에 볼 곳을 짚어 주고, 고치는 것은 직접 해요. 앞 장의 기대한 것과 해 본 것을 한 줄 더 붙이면 더 정확해요. 튜터의 답은 질문마다 달라서 화면에 옮기지 않았어요.")

o = [sec("a3")] + head(P5, "AI 답은 문서에서 확인하고, 직접 돌려 보고 받아들여요", AIC)
STEPS3 = [("AI가 말해요 (예시)", AIC, f'<span style="font-family:{MONO}">useEffect(async () =&gt; {{ … }})</span>처럼 async를 바로 붙이면 돼요'),
          ("문서에서 찾아요", DOC, f'react.dev의 useEffect 예제는 안에 <span style="font-family:{MONO}">async function startFetching()</span>을 만들어 불러요'),
          ("직접 돌려 봐요 (93)", RED, f'<span style="font-family:{MONO};font-size:22px;white-space:pre;line-height:1.5">Argument of type\n\'() =&gt; Promise&lt;void&gt;\'\nis not assignable to\nparameter of type\n\'EffectCallback\'.</span>')]
for k, (t_, c_, d_) in enumerate(STEPS3):
    x = 96 + k * 590
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:{x}px;top:220px;width:548px;height:440px;box-sizing:border-box;padding:30px 32px;border-radius:18px;background:#FFFFFF;border:4px solid {c_}">'
             + p(f"font-size:44px;font-weight:900;color:{c_}", str(k + 1)) + p(f"margin-top:6px;font-size:30px;font-weight:700;color:{c_};white-space:nowrap", e(t_))
             + p(f"margin-top:24px;font-size:26px;line-height:1.6;color:{INK};word-break:break-all", d_) + '</div>')
    if k < 2:
        o.append(arrow(x + 548 + 6, 455, x + 590 - 6, 455, GRAY, k + 2, 5, 14))
o.append(f'<div{rise(4)} style="position:absolute;left:96px;top:740px;width:1728px;box-sizing:border-box;padding:28px 34px;border-left:8px solid {GR};background:#FFFFFF;border-radius:0 16px 16px 0">'
         + p(f"font-size:29px;line-height:1.5;color:{INK}", "AI는 틀린 답도 자신 있게 말해요. 공식 문서 한 줄과 내 화면의 결과가 맞을 때 받아들여요") + '</div>')
o.append(why("AI 답을 그대로 붙이면 새 오류가 생겨도 왜인지 몰라요. 확인한 답만 내 것이 돼요", 4))
W("a3", o, "AI의 답은 그대로 붙이지 않고 두 번 확인해요. 예를 들어 AI가 useEffect에 async를 바로 붙이면 된다고 답했다고 해 봐요. 이 답은 설명을 위해 지어낸 예시예요. 먼저 react.dev의 useEffect 문서를 보면, 예제는 effect 안에 async function startFetching을 만들고 그 함수를 불러요. 직접 돌려 보면 93에서 본 것처럼 VS Code가 EffectCallback에 맞지 않는다고 빨간 밑줄을 그어요. AI는 틀린 답도 자신 있게 말해요. 공식 문서와 내 화면의 결과가 같은 말을 할 때 받아들여요." + " 3번 칸의 메시지는 93에서 tsc로 실제로 검사한 메시지예요. 2번 칸의 함수 이름은 react.dev useEffect 페이지 예제 그대로예요.")

# =====================================================================================================================
# Part 6: real situations
# =====================================================================================================================
def stepbar(steps, active_upto=None):
    """Small loop strip at the top right showing which tool each step used."""
    return ""


E404 = SH["e404"]
c404 = next(c for c in E404["console"] if c["type"] == "error")
fr404 = c404["textFrames"][0]
o = [sec("x1")] + head(P6, "상황 1: \"메뉴를 불러오지 못했어요\"만 떠요", INK)
b4 = Browser(96, 196, 520, "e404", h_css=420)
o.append(b4.html())
sec_r = next(r for r in E404["dom"]["section"])
o.append(box(1, *b4.rect(sec_r["rect"], 4), RED, 4, 12))
o.append(rlabel(96, 196 + b4.h + 50, "① 증상: 93에서 만든 오류 화면", RED, 1, 26))
cx1, chx1 = con(680, 196, 1144, [("error", ["Error: 서버 응답 오류: 404", f"at loadMenus ({short(fr404)})"], "")], fs=23, attrs=rise(2))
o.append(cx1)
o.append(tag(680, 196 + chx1 + 36, "② Console: 93에서 throw한 오류예요. 404", CON, 2, 26, lead=False))
r404 = net_rows("e404")[:1]
o.append(devtools(680, 196 + chx1 + 80, 1144, 49 + 46 + 42 + 36 + 46 + 4, "Network", netpanel(r404, 1144, fs=23), attrs=rise(3)))
ny = 196 + chx1 + 80 + 49 + 46 + 42 + 36
o.append(box(3, 680 + 8, ny + 2, 1144 * 0.40 - 4, 42, NET, 4, 8))
o.append(tag(680, ny + 90, f"③ Network: 주소가 menu.json이에요 (s 빠짐). {r404[0]['status']} {r404[0]['statusText']}", NET, 3, 26, lead=False))
L4 = L("e_404")
i404 = next(k for k, l in enumerate(L4) if "menu.json" in l)
e4 = Ed(680, ny + 140, 1144, [L4[i404].strip()], fname="MenuList.tsx", fs=24, start=i404 + 1, path="src › components", min_fs=18, clip=True)
o.append(f'<div{rise(4)}>' + e4.html() + '</div>')
o.append(e4.boxw(4, 0, '"/api/menu.json"', RED))
o.append(p(f"position:absolute;left:680px;top:{e4.top + e4.h + 20}px;width:1144px;font-size:27px;font-weight:700;color:{GR}", '④ menus.json으로 고치고 저장, 다시 보기: 카드 네 장', fade(5)))
o.append(p(f"position:absolute;left:96px;top:{196 + b4.h + 110}px;width:520px;font-size:24px;line-height:1.5;color:{SUB}", "화면 글은 우리가 정한 안내라 원인은 안 알려 줘요. 원인은 Console과 Network에 있어요", fade(2)))
W("x1", o, "첫 번째 상황은 93에서 만든 오류 화면, 메뉴를 불러오지 못했어요만 뜨는 경우예요. 이 글은 우리가 catch에서 정한 안내라서 원인까지 알려 주지 않아요. Console을 열면 93에서 throw한 서버 응답 오류 404가 있고, loadMenus의 24번째 줄에서 던졌다고 나와요. 404는 그 주소에 파일이 없다는 뜻이니 Network를 봐요. 요청 이름이 menu.json이에요. s 하나가 빠졌어요. 파이썬 서버는 File not found를 보냈어요. 코드에서 fetch 주소를 menus.json으로 고치고 저장한 뒤 화면을 다시 보면 카드 네 장이 나와요. 증상, Console, Network, 코드 순서로 한 바퀴 돌았어요." + SHOT + PANEL + " Console의 줄 번호는 Vite가 만든 소스 맵으로 바꾼 값이에요.")

CF = SH["cost"]["fiber"]
o = [sec("x2")] + head(P6, "상황 2: 오류는 없는데 가격 자리에 \"원\"만 있어요", INK)
bc = Browser(96, 196, 460, "cost", h_css=600)
o.append(bc.html())
for k, cr in enumerate(SH["cost"]["dom"]["card"][:4]):
    pass
o.append(rlabel(96, 196 + bc.h + 46, "① Console은 깨끗해요", RED, 1, 26))
TREE_C = [(f["depth"], f["name"], f["key"]) for f in CF]
SELC = next(k for k, f in enumerate(CF) if f["name"] == "MenuCard" and f["key"] == "1")
o.append(rdt(620, 196, 1204, 350, TREE_C, SELC, [(k_, *pv(v)) if v != "undefined" else (k_, "undefined", "#E06C75") for k_, v in CF[SELC]["props"].items()], attrs=rise(2), fs=20))
o.append(box(2, 620 + 1204 * 0.46 + 22 - 4, 380, 300, 34, RED, 4, 8))
o.append(tag(620 + 1204 * 0.46 + 22 + 310, 397, "② price가 undefined", RDT, 2, 24))
first = CF[next(k for k, f in enumerate(CF) if f["name"] == "MenuList")]["hooks"][0][0]
body = json.dumps(first, ensure_ascii=False)
rc_ = net_rows("cost")[0]
o.append(devtools(620, 580, 1204, 220, "Network", reqpanel(1204, "Response", p(f"font-family:{MONO};font-size:22px;line-height:1.5;color:#1F1F1F;white-space:pre", e(rc_["body"].strip().split("\n")[0][:60]) + "\n" + e("  " + body[:70]))), attrs=rise(3)))
ci_ = body.index('"cost"')
o.append(box(3, 620 + 22 + tw('  ' + body[:ci_], 22) - 4, 580 + 49 + 42 + 16 + 22 * 1.5, 6 * 22 * 0.6 + 8, 22 * 1.5, NET, 4, 8))
o.append(tag(620, 580 + 220 + 34, "③ Network Response: 서버는 price가 아니라 cost로 보내요", NET, 3, 26, lead=False))
o.append(f'<div{rise(4)} style="position:absolute;left:620px;top:880px;width:1204px;box-sizing:border-box;padding:18px 28px;border-left:8px solid {GR};background:#FFFFFF;border-radius:0 16px 16px 0">'
         + p(f"font-size:25px;line-height:1.5;color:{INK}", "④ 서버를 만드는 사람과 이름을 맞춰요. res.json()은 모양을 검사하지 않아서 TypeScript도 못 잡아요") + '</div>')
W("x2", o, "두 번째 상황은 오류가 하나도 없는데 가격 자리에 원만 남은 경우예요. Console이 깨끗하니 값을 봐야 해요. React 개발자 도구에서 아메리카노 카드를 누르면 price가 undefined예요. MenuCard는 받은 값을 그대로 그리니, 넘겨준 쪽을 봐요. Network에서 menus.json의 Response를 열면 서버가 price가 아니라 cost라는 이름으로 보내고 있어요. 서버 쪽 이름이 바뀐 거예요. 서버를 만드는 사람과 이름을 맞춰야 해요. res.json이 돌려준 값은 TypeScript가 모양을 검사하지 않아서 빨간 밑줄도 안 생겨요. 83에서 본 JSON.parse와 같은 이유예요." + SHOT + PANEL + " 이 장면은 연습용으로 menus.json의 price를 cost로 바꿔 만들었어요.")

o = [sec("x3")] + head(P6, "상황 3: \"가격 낮은 순\" 버튼을 눌러도 순서가 그대로예요", INK)
LB = L("sort_bad")
ib = next(k for k, l in enumerate(LB) if "menus.sort" in l)
LO = L("sort_ok")
i_ok = next(k for k, l in enumerate(LO) if "...menus" in l)
bb = Browser(96, 196, 420, "sort_bad", h_css=640)
o.append(bb.html())
o.append(p(f"position:absolute;left:96px;top:{196 + bb.h + 16}px;width:420px;font-size:24px;font-weight:700;color:{RED}", "눌러도 그대로", fade(1)))
eb = Ed(560, 196, 760, LB[ib - 1:ib + 2], fname="MenuList.tsx", fs=22, start=ib, path="src › components", min_fs=17, clip=True)
o.append(eb.html())
o.append(eb.under(1, 1, "menus.sort", RED))
o.append(tag(560, eb.top + eb.h + 34, "sort는 원래 배열을 고치고 같은 배열을 돌려줘요 (71)", RED, 1, 24, lead=False))
o.append(p(f"position:absolute;left:560px;top:{eb.top + eb.h + 74}px;width:760px;font-size:23px;line-height:1.5;color:{SUB}", "React는 set에 같은 배열이 오면 바뀐 게 없다고 보고 다시 그리지 않아요", fade(1)))
tbl = (p(f"font-family:{SANS};font-size:16px;font-weight:700;letter-spacing:1px;color:#6B7280", "LEARN › UPDATING ARRAYS IN STATE")
       + f'<div style="margin-top:12px;display:grid;grid-template-columns:96px 1fr 1fr;border-top:2px solid #E5E7EB;font-family:{SANS};font-size:19px;color:#404756">'
       + "".join(p(f"padding:8px 6px;border-bottom:1px solid #E5E7EB;font-family:{SANS};font-size:{17 if r == 0 else 20}px;line-height:1.35;color:#404756;{'background:#DFF3E6;' if r == 2 else ''}{'font-weight:700' if r == 0 or c == row[0] else ''}", e(c))
                 for r, row in enumerate([("", "avoid (mutates the array)", "prefer (returns a new array)"), ("adding", "push, unshift", "concat, [...arr]"), ("sorting", "reverse, sort", "copy the array first")])
                 for c in row) + '</div>')
o.append(f'<div{rise(2)} style="position:absolute;left:1360px;top:196px;width:464px;height:250px;box-sizing:border-box;border-radius:14px;background:#FFFFFF;padding:22px 24px;box-shadow:0 18px 40px rgba(29,35,48,0.10)">{tbl}</div>')
o.append(tag(1360, 196 + 250 + 34, "react.dev: 정렬은 먼저 복사해요", DOC, 3, 24, lead=False))
eo = Ed(560, 580, 760, LO[i_ok - 1:i_ok + 2], fname="MenuList.tsx", fs=22, start=i_ok, path="src › components", min_fs=17, clip=True)
o.append(f'<div{rise(4)}>' + eo.html() + '</div>')
o.append(eo.under(4, 1, "[...menus]", GR))
bo = Browser(1360, 540, 464, "sort_ok", h_css=340, y0=280)
o.append(bo.html(), ) if False else o.append(f'<div{rise(4)}>' + bo.html() + '</div>')
o.append(p(f"position:absolute;left:560px;top:{580 + eo.h + 18}px;width:760px;font-size:24px;font-weight:700;line-height:1.5;color:{GR}", "77의 펼치기로 복사한 다음 정렬하니<br>4500, 4800, 5000, 5500 순서예요", fade(4)))
W("x3", o, "세 번째 상황은 가격 낮은 순 버튼을 눌러도 순서가 그대로인 경우예요. 오류도 없고 값도 다 있어요. 코드를 보면 menus.sort로 정렬한 결과를 setMenus에 넘겨요. 71에서 본 것처럼 sort는 원래 배열을 고치고 그 배열을 그대로 돌려줘요. React는 set에 같은 배열이 오면 바뀐 것이 없다고 보고 다시 그리지 않아요. react.dev Learn의 Updating Arrays in State 표에 sorting은 reverse, sort를 피하고 먼저 복사하라고 적혀 있어요. 77의 펼치기로 대괄호 점 세 개 menus를 만들어 정렬하니 4500, 4800, 5000, 5500 순서로 바뀌었어요." + SHOT + PRET + " 표는 react.dev 원문 표의 세 줄을 옮겼어요.")

# =====================================================================================================================
# recap
# =====================================================================================================================
o = [sec("recap")] + head("정리", "증상을 보면 먼저 열 곳", INK)
REC = [("하얀 화면, 빨간 줄", "Console", CON, "첫 줄, 내 파일:줄"), ("안내 화면, 데이터가 안 옴", "Network", NET, "주소, 상태 번호, Response"),
       ("오류 없이 값이 이상함", "⚛ Components", RDT, "props와 state"), ("어느 줄에서 틀어지는지 모름", "Sources", SRC, "중단점, Scope"),
       ("왜 그런지 모름", "react.dev · MDN", DOC, "Reference, Pitfall, Troubleshooting"), ("혼자 막힘", "AI · 튜터", AIC, "기대, 실제, 해 본 것 → 문서로 확인")]
for k, (s_, t_, c_, d_) in enumerate(REC):
    y = 206 + k * 112
    o.append(f'<div{rise(1)}{DELAY(k * 70)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:100px;display:flex;flex-direction:row;align-items:center;border-bottom:2px solid {LINE}">'
             + p(f"width:620px;flex:none;font-size:30px;font-weight:700;color:{INK}", e(s_))
             + p(f"width:420px;flex:none;font-size:30px;font-weight:900;color:{c_};white-space:nowrap", e(t_))
             + p(f"flex:1;font-size:26px;color:{SUB}", e(d_)) + '</div>')
o.append(p(f"position:absolute;left:96px;top:{206 + 6 * 112 + 30}px;width:1728px;font-size:28px;line-height:1.5;color:{INK}", "한 번에 한 곳만 고치고 다시 봐요. 관련 챕터: 76 예외 처리, 88 state, 92 fetch, 93 loading과 error", fade(2)))
W("recap", o, "증상마다 먼저 열 곳을 정리했어요. 하얀 화면과 빨간 줄이면 Console에서 첫 줄과 내 파일의 줄을 봐요. 안내 화면만 뜨고 데이터가 안 오면 Network에서 주소, 상태 번호, Response를 봐요. 오류 없이 값이 이상하면 Components에서 props와 state를 봐요. 어느 줄에서 틀어지는지 모르면 Sources에 중단점을 걸어요. 왜 그런지 모르면 react.dev와 MDN의 Reference, Pitfall, Troubleshooting을 봐요. 그래도 막히면 기대, 실제, 해 본 것을 담아 AI나 튜터에게 묻고, 답은 문서로 확인해요. 그리고 한 번에 한 곳만 고치고 다시 봐요.")

# =====================================================================================================================
# order and toc
# =====================================================================================================================
PARTS = [("Lightbulb", INK, "왜 필요한가", "why", "big"), ("Warning", CON, "오류 메시지 읽기", "e1", "e4"), ("Search", NET, "브라우저 도구로 단서 모으기", "n1", "d3"),
         ("Book", DOC, "공식 문서 읽기", "r1", "r6"), ("Chat", AIC, "검색과 AI에게 묻기", "q1", "a3"), ("Star", PUR, "실제 상황", "x1", "x3")]
SECTIONS["intro"] = {"description": "들어가기", "start": "cover"}
SECTIONS["p1"] = {"description": "왜 필요한가", "start": "why"}
for k, (_, _, h, a_, _) in enumerate(PARTS[1:]):
    SECTIONS[f"p{k + 2}"] = {"description": h, "start": a_}
SECTIONS["wrap"] = {"description": "정리", "start": "recap"}
want = ["cover", "toc", "why", "why2", "big", "e1", "e2", "e3", "e4", "n1", "n2", "n3", "n4", "d1", "d2", "d3", "r1", "r2", "r3", "r4", "r5", "r6",
        "q1", "a1", "a2", "a3", "x1", "x2", "x3", "recap"]
if sorted(want) == sorted(ORDER):
    ORDER[:] = want
else:
    print("missing:", [w for w in want if w not in ORDER], "extra:", [w for w in ORDER if w not in want])
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a_, b_) in enumerate(PARTS):
    x, y = 96 + (i // 3) * 884, 230 + (i % 3) * 190
    rng = f"{page.get(a_, 0)}–{page.get(b_, 0)}쪽"
    t.append(f'<div{rise(1)}{DELAY(i * 70)} style="position:absolute;left:{x}px;top:{y}px;width:844px;height:160px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:38px;font-weight:700;color:{INK};white-space:nowrap">{e(h)}</p><p style="font-size:28px;color:{GRAY};white-space:nowrap">{rng}</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:880px;font-size:30px;color:{SUB}">{page.get("recap", 0)}쪽은 증상마다 먼저 열 곳을 모은 정리예요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트는 짐작으로 고치다 막히는 장면과 문제를 푸는 네 단계예요. 2파트는 Console 오류를 읽는 순서와 자주 보는 문장, 오류가 나오는 세 곳이에요. 3파트는 Network 탭, React 개발자 도구, 중단점으로 단서를 모아요. 4파트는 react.dev를 비롯한 공식 문서를 읽는 법이고, 5파트는 검색어 만들기와 AI, 튜터에게 묻는 법이에요. 6파트는 세 가지 실제 상황을 처음부터 끝까지 풀어요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-09T09:00:00Z"}, "lists": "js", "title": "React 번외 4: 공식 문서와 디버깅으로 문제 해결하기", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
