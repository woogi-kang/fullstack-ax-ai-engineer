"""80번 슬라이드를 만든다. 챕터 폴더에서 python3 tools/gen.py로 실행한다."""
from html import escape
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
INK, GREEN, PAPER, MUTE = "#142F32", "#086C57", "#F7F5EF", "#516866"
MONO = "'JetBrains Mono',Menlo,'Apple SD Gothic Neo',monospace"
SANS = "'Noto Sans KR','Apple SD Gothic Neo',Arial,sans-serif"
TITLE = "nvm과 npm으로 프로젝트 준비하기"
slides = {}

def rect(x, y, w, h):
    return f"position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;"

def words(s):
    return escape(s).replace("\n", "<br>")

def label(x, y, w, h, msg, size=38, color=INK, weight=500, font=SANS, more=""):
    return (f'<p style="{rect(x,y,w,h)}font-family:{font};font-size:{size}px;'
            f'line-height:1.34;font-weight:{weight};color:{color};{more}">{words(msg)}</p>')

def slide(key, body, note, bg=PAPER):
    slides[key] = (f'<section id="s80-{key}" style="background-color:{bg};font-family:{SANS};color:{INK}">'
                   f'{body}<aside>{escape(note)}</aside></section>')

def heading(part, title):
    return label(104,70,1712,52,part,29,GREEN,700)+label(104,145,1720,125,title,66,INK,800)

def hint(msg):
    return label(105,929,1680,65,msg,32,GREEN,650,more="border-left:6px solid #5BB79C;padding-left:24px")

def panel(x, y, w, h, title, rows, paper=False, size=39, spacing=74):
    bg, fg = ("#E7EDE6",INK) if paper else ("#182F32","#F7FAF4")
    accent = GREEN if paper else "#9DE1C3"
    lines = [label(40,24,w-80,53,title,26,accent,700)]
    for n,(kind,val) in enumerate(rows):
        color = {"cmd":fg,"out":accent,"err":"#FFB8A5","muted":MUTE if paper else "#B3C7C3"}.get(kind,fg)
        lines.append(label(40,98+n*spacing,w-80,spacing-2,val,size,color,550,MONO,more="white-space:pre"))
    return f'<div style="{rect(x,y,w,h)}background:{bg};border-radius:20px">{"".join(lines)}</div>'

def term(key, part, title, left, explain, tab, rows, note, foot="", paper=False, size=36, spacing=67, effect=None):
    text = heading(part,title)+label(104,328,600,215,left,55,INK,750)+label(106,568,574,260,explain,35,MUTE)
    panel_h = 150 + len(rows)*spacing
    panel_y = 293 + (568 - panel_h)//2
    text += panel(745,panel_y,1065,panel_h,tab,rows,paper,size,spacing)
    if effect:
        kind,row = effect
        yy=panel_y+98+spacing*row
        length = {"why":172,"confirm":239,"fields":389,"missing":640,"menu-script":450}.get(key,330)
        if kind=="underline":
            text += (f'<svg data-build-in="draw order 1" style="{rect(785,yy+size*1.4,length,12)}" viewBox="0 0 345 12" preserveAspectRatio="none">'
                     '<path d="M 4 7 Q 154 2 338 6" fill="none" stroke="#E5A945" stroke-width="5"/></svg>')
        elif kind=="pointer":
            text += label(785 + (445 if key=="questions" else 362),yy,125,58,"←",40,"#E5A945",750).replace("<p ", '<p data-build-in="slide order 1" data-dx="24" ')
    if key in {"use","menu-file"}:
        result = rows[-1][1]
        original = words(result)+"</p>"
        text = text.replace(original, '<span data-build-in="mark order 1" style="background:rgba(109,225,180,.2)">'+words(result)+"</span></p>")
    if foot: text+=hint(foot)
    slide(key,text,note)

def roles(key,part,title,rows,note,foot):
    text=heading(part,title)
    for i,(name,what,action) in enumerate(rows):
        y=308+166*i
        text+=label(106,y,372,88,name,53,GREEN,750)
        text+=label(515,y+2,642,95,what,44,INK,700)
        text+=label(1190,y+8,610,100,action,34,MUTE)
        text+=f'<hr style="{rect(106,y+116,1680,1)}border:0;background:#BDCCC4;margin:0">'
    slide(key,text+hint(foot),note)

slide("cover",
      label(112,93,1500,62,"풀스택 AI/AX 엔지니어 · 80",33,"#9DE1C3",700)+
      label(103,240,1720,180,"nvm과 npm으로",122,"#F7F5EF",800)+
      label(103,406,1720,180,"프로젝트 준비하기",122,"#F7F5EF",800)+
      label(112,690,1700,100,"Node 버전을 고르고, 빈 폴더에 package.json을 만들어요.",44,"#BBE1D2"),
      "66번에서 node main.js로 파일을 실행했어요. 오늘은 반 친구와 Node 버전을 맞추고 폴더에 프로젝트 이름과 실행 명령을 남겨요.", "#142F32")

term("why","시작 · 66번 실습에서","내 터미널은 어떤 Node를 쓰고 있을까요?",
     "같은 main.js를\n열었어요.","짝과 맞춰 볼 버전은\n26.14.0이에요. 내 터미널에서\n먼저 버전을 찍어 봐요.",
     "터미널 · 버전을 바꾸기 전",[("cmd","$ node -v"),("out","v24.11.1")],
     "실습용 Mac에서 nvm으로 전환하기 전의 출력이에요. 숫자가 다르다고 코드가 꼭 실패하지는 않아요. 서로 같은 버전으로 결과를 비교하고 싶을 때가 있어요.",
     "이 덱의 재현 예시는 26.14.0이에요. 수업에서 버전을 지정하면 그 숫자를 써요.",effect=("underline",1))

roles("map","1 · 도구 구분하기","무엇을 고르고, 무엇을 실행할까요?",
      [("nvm","Node 버전을 골라요.","nvm use 26.14.0"),("Node.js","JS 파일을 실행해요.","node menu.js"),("npm","프로젝트 설정을 만들어요.","npm init")],
      "먼저 nvm으로 쓸 버전을 정해요. 선택한 Node와 함께 쓸 npm의 버전도 확인해요. npm init이 만드는 파일을 열어 보고 마지막에는 자주 쓰는 명령에 이름을 붙여요.",
      "왜 이렇게 쓰나요?  프로젝트마다 맞춰야 할 Node 버전과 실행 명령이 다를 수 있어요.")

roles("platform","1 · 도구 구분하기","내 운영체제에 맞는 nvm을 열어요",
      [("macOS","nvm-sh/nvm","목록 보기   nvm ls"),("Windows","NVM for Windows","목록 보기   nvm list"),("두 환경","현재 Node 확인","node -v")],
      "macOS에서는 공식 설치 안내를 따른 뒤 VS Code 터미널을 새로 열어요. Windows는 Windows용 설치 안내를 따르고 목록과 전환은 PowerShell에서 확인해요. 실습 폴더 명령은 Git Bash로 돌아와 실행해요. 설치 링크와 기존 Node가 먼저 잡힐 때 확인할 경로는 README에 있어요.",
      "66번에서 Node를 설치했어도 nvm은 별도로 준비해야 해요.")

term("use","2 · Node 버전 맞추기","버전을 고른 뒤 두 숫자를 확인해요",
     "Node와 npm의\n버전은 달라요.","node -v는 실행기 버전,\nnpm -v는 npm 버전을 보여 줘요.",
     "macOS 터미널 · 설치된 버전 선택",[("cmd","$ nvm use 26.14.0"),("out","Now using node v26.14.0 (npm v11.21.3)"),("cmd","$ node -v"),("out","v26.14.0"),("cmd","$ npm -v"),("out","11.21.3")],
     "목록에 없는 버전이면 nvm install 26.14.0으로 먼저 받아요. OS나 설치한 버전에 따라 안내 문구는 달라요. node -v로 현재 결과를 확인해요.",
     "왜 이렇게 쓰나요?  설치한 버전이 여러 개여도 이 터미널에서 쓸 버전은 하나예요.",size=36,spacing=65)

term("folder","3 · npm 프로젝트 시작하기","빈 연습 폴더에서 시작해요",
     "npm-practice","VS Code 터미널에서 홈으로 간 뒤\n연습 폴더를 만들어요. ls가 아무것도\n찍지 않으면 다음 장으로 가요.",
     "macOS 터미널 또는 Windows Git Bash",[("cmd","$ cd ~"),("cmd","$ mkdir npm-practice"),("cmd","$ cd npm-practice"),("cmd","$ ls")],
     "이미 같은 이름의 폴더가 있으면 내용을 먼저 확인해요. 연습 파일이 남아 있으면 새 빈 폴더에 다른 이름을 붙여요. npm이 제안하는 기본 이름도 그 폴더에 맞춰 달라져요.",
     "왜 이렇게 쓰나요?  지금 들어와 있는 폴더에 package.json을 만들기 때문이에요.")

term("questions","3 · npm 프로젝트 시작하기","괄호 안의 값을 쓰려면 Enter를 눌러요",
     "질문을 한 줄씩\n읽어요.","이름에는 폴더 이름을, 버전에는\n1.0.0을 제안해요. 이번에는\n끝까지 기본값을 받아요.",
     "npm init · 질문 일부",[("cmd","$ npm init"),("out","package name: (npm-practice)"),("out","version: (1.0.0)"),("out","description:"),("out","entry point: (index.js)")],
     "name은 프로젝트 이름이고 version은 내 프로젝트의 버전이에요. description처럼 기본값이 보이지 않는 선택 항목은 그냥 넘겨도 돼요. 질문 순서와 항목은 npm 설정과 버전에 따라 달라요.",
     "왜 이렇게 쓰나요?  프로젝트 이름과 버전을 묻고, 그 답을 파일에 남겨요.",effect=("pointer",2))

term("confirm","3 · npm 프로젝트 시작하기","마지막 확인을 마치면 파일이 생겨요",
     "Is this OK?","위에 나온 내용을 확인하고 Enter를\n눌러요. 터미널에 명령을 다시 칠 수\n있으면 ls로 파일을 확인해요.",
     "터미널 · 마지막 질문과 저장 뒤 목록",[("out","Is this OK? (yes)"),("cmd","$ ls"),("out","package.json")],
     "npm init이 만든 파일은 package.json이에요. entry point에 index.js가 보였지만 index.js 파일 자체가 생기지는 않아요. VS Code 탐색기에서도 같은 파일을 찾아요.",
     "확인하기   지금 생긴 파일을 VS Code에서 열어 보세요.",effect=("underline",2))

term("fields","3 · npm 프로젝트 시작하기","1.0.0은 내 프로젝트의 버전이에요",
     "누구의 버전인지\n읽어 봐요.","name은 프로젝트 이름이에요.\nversion은 내가 만드는 프로젝트에\n붙인 번호예요.",
     "package.json · 파일에서 고른 두 줄",[("out",'"name": "npm-practice",'),("out",'"version": "1.0.0",')],
     "26.14.0은 Node의 버전이고, 11.21.3은 이 예제의 npm 버전이에요. 1.0.0은 npm init에서 내 프로젝트에 붙인 번호예요. 이 두 줄은 전체 파일 가운데 일부예요.",
     "72번 JSON과 같아요. 키와 문자열은 큰따옴표로 감싸요.",paper=True,effect=("underline",1))

term("scripts","3 · npm 프로젝트 시작하기","scripts에 적힌 이름을 찾아요",
     "npm run","이름 없이 실행하면 이 폴더에서\n쓸 수 있는 스크립트를 보여 줘요.\n방금 만든 파일에는 test가 있어요.",
     "터미널 · 기본값으로 만든 프로젝트",[("cmd","$ npm run"),("out","Lifecycle scripts included in"),("out","npm-practice@1.0.0:"),("out","  test"),("muted",'    echo "Error: no test specified" && exit 1')],
     "scripts에는 명령 이름과 실제 실행할 명령이 짝으로 들어 있어요. 출력 첫 줄은 칸에 맞춰 접었어요. test는 npm이 채운 예시이고 오늘 만든 테스트는 없어요.",
     "왜 이렇게 쓰나요?  자주 쓰는 명령을 짧은 이름으로 부를 수 있어요.",size=31)

term("missing","4 · 오류 읽기","dev가 없다면 어느 이름을 쓸 수 있을까요?",
     "파일을 먼저 봐요.","npm run dev는 scripts에서 dev를\n찾아요. 지금 있는 이름은 npm run으로\n확인할 수 있어요.",
     "터미널 · 오류에서 볼 줄",[("cmd","$ npm run dev"),("err",'npm error Missing script: "dev"'),("cmd","$ npm run")],
     "빈 프로젝트의 기본값으로 직접 실행한 오류예요. 다른 프로젝트에서 복사한 명령을 쓰기 전에는 내 package.json을 열고 scripts에 그 이름이 있는지 봐요.",
     "다른 폴더에 들어와 있다면 pwd와 ls로 package.json이 있는 위치부터 확인해요.",effect=("underline",1))

term("scenario-version","5 · 실제 상황","짝의 Node 버전에 맞춰요",
     "짝이 알려 준 버전\n26.14.0","목록에 그 버전이 있으면 골라요.\n목록에 없을 때만 먼저 설치해요.",
     "순서 · macOS 예시",[("cmd","$ nvm ls"),("muted","목록에 없을 때"),("cmd","$ nvm install 26.14.0"),("cmd","$ nvm use 26.14.0"),("cmd","$ node -v"),("out","v26.14.0")],
     "두 사람이 각각 node -v를 실행해 마지막 한 줄을 비교해요. 수업 버전이 다르면 예시의 숫자를 바꿔요. Windows에서는 nvm list로 설치 목록을 봐요.",
     "실습   새 터미널을 열어도 같은 버전이 선택되는지 node -v로 확인해요.",spacing=64)

term("menu-file","5 · 실제 상황","오늘의 메뉴를 한 줄로 출력해요",
     "먼저 파일을\n직접 실행해요.","npm-practice 안에 menu.js를\n만들고 첫 줄을 저장해요. 66번에서\n배운 node 명령으로 실행해요.",
     "menu.js와 실행 결과",[("out",'console.log("오늘의 메뉴: 라떼");'),("cmd","$ node menu.js"),("out","오늘의 메뉴: 라떼")],
     "맨 위 줄만 menu.js에 적고 저장해요. 달러 표시가 붙은 줄은 터미널에 쳐요. 다음 장에서는 이 명령에 menu라는 이름을 붙여요.",
     "파일을 실행한 결과를 기억해 두세요. 다음 장에서 같은 한 줄이 나와야 해요.")

term("menu-script","5 · 실제 상황","같은 명령에 menu라는 이름을 붙여요",
     "scripts에\n한 줄 더해요.","기존 test 줄 끝에 쉼표를 찍고,\n그 아래에 menu 줄을 넣어요.\n파일을 저장한 뒤 터미널로 돌아가요.",
     "package.json · scripts에 추가할 한 줄",[("out",'"menu": "node menu.js"')],
     "menu는 내가 정한 이름이고 node menu.js는 방금 실행한 명령이에요. 마지막 항목 뒤에는 쉼표를 붙이지 않아요. README에 scripts 전체를 복사할 수 있는 예가 있어요.",
     "왜 이렇게 쓰나요?  팀원이 npm run으로 이 프로젝트의 실행 명령을 찾을 수 있어요.",paper=True,effect=("underline",0))

term("menu-run","5 · 실제 상황","npm이 어떤 명령을 실행했는지 읽어요",
     "이름과 실제 명령이\n차례로 나와요.","첫 줄에는 프로젝트 이름·버전과\n스크립트 이름이 보여요. 그 아래가\nnpm이 실행한 명령이에요.",
     "터미널 · 실행 결과",[("cmd","$ npm run menu"),("out","> npm-practice@1.0.0 menu"),("out","> node menu.js"),("out","오늘의 메뉴: 라떼")],
     "menu.js의 라떼를 모카로 바꿔 저장하고 같은 명령을 다시 쳐 보세요. 명령은 그대로이고 마지막 출력만 달라져야 해요.",
     "확인하기   메뉴를 바꿀 때 고칠 파일과 명령 이름을 바꿀 때 고칠 파일을 각각 짚어 보세요.",effect=("pointer",2))

roles("recap","정리","터미널을 열면 어디부터 확인할까요?",
      [("버전이 다르면","현재 Node를 확인해요.","node -v"),("빈 폴더라면","프로젝트 설정을 만들어요.","npm init"),("실행법 찾기","등록한 명령을 읽어요.","npm run")],
      "다음 실습은 별도 폴더에서 Vite가 만들어 주는 package.json을 열어요. 오늘 연습한 폴더는 그대로 두고 두 파일의 scripts를 비교해요.",
      "다음 실습에서는 Vite가 만든 package.json에서 dev를 찾아요.")

folder = ROOT / "slides"
folder.mkdir(exist_ok=True)
for name, html in slides.items():
    (folder / f"{name}.html").write_text(html+"\n",encoding="utf-8")
parts = {"intro":("들어가기","cover"),"p1":("도구 구분하기","map"),"p2":("Node 버전 맞추기","use"),
         "p3":("npm 프로젝트 시작하기","folder"),"p4":("오류 읽기","missing"),
         "p5":("실제 상황","scenario-version"),"end":("정리","recap")}
deck = {"v":4,"title":TITLE,"order":list(slides),"sections":{k:{"description":v[0],"start":v[1]} for k,v in parts.items()}}
(folder/"deck.json").write_text(json.dumps(deck,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
