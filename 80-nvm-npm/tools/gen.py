"""Build chapter 80 with the typography and VS Code surfaces used in chapter 78."""
import html
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "tools"))
from highlight import MARK, SLAM, STAGGER, box, keys, underline

SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
PAPER, INK, SUB, LINE = "#F6F5F1", "#1D2330", "#4A5262", "#E1DED6"
GOLD, BLUE, GREEN, RED, ORANGE = "#A67C00", "#2459C9", "#1F8A4C", "#A33131", "#B26A00"
SLIDES = ROOT / "slides"
SLIDES.mkdir(exist_ok=True)
order = []
parts = {}

def pos(x, y, w, h=None):
    height = "" if h is None else f"height:{h}px;"
    return f"position:absolute;left:{x}px;top:{y}px;width:{w}px;{height}"

def label(x, y, w, value, fs=30, color=INK, weight=500, *, mono=False, attrs="", raw=False):
    body = value if raw else html.escape(value)
    return (f'<p {attrs} style="{pos(x,y,w)}font-family:{MONO if mono else SANS};font-size:{fs}px;'
            f'line-height:1.4;font-weight:{weight};color:{color};white-space:pre; margin:0">{body}</p>')

def panel(x, y, w, h, children, bg, radius=14, border=""):
    return f'<div style="{pos(x,y,w,h)}background:{bg};border-radius:{radius}px;{border}">{children}</div>'

def rule(x, y, w):
    return f'<hr style="{pos(x,y,w)}border:0;border-top:2px solid {LINE};margin:0">'

def reveal(step=1):
    return f'data-build-in="fade order {step}"'

def mark(value):
    return f'<span {MARK(1)} style="background:#264C3F;color:#C8F1D5">{html.escape(value)}</span>'

def write(name, eyebrow, title, body, notes, section=None, footer="", why=False):
    if section:
        parts[section] = {"description": eyebrow, "start": name}
    order.append(name)
    if name == "cover":
        inside, bg = body, INK
    else:
        bg = PAPER
        inside = label(96,48,1728,eyebrow,26,GOLD,700)
        inside += f'<h2 id="title" style="{pos(96,92,1728)}font-size:52px;font-weight:700;line-height:1.2">{html.escape(title)}</h2>'+body
        if footer and why:
            inside += panel(96,906,1648,89,label(24,22,230,"왜 이렇게 쓰나요?",26,ORANGE,700)+label(285,22,1332,footer,27), "#FFFFFF",16,f"border:2px solid {LINE}")
        elif footer:
            inside += label(96,917,1720,footer,31,INK,700)
    doc = (f'<section id="s80-{name}" data-transition="fade" style="background:{bg};color:{INK};'
           f'font-family:{SANS};font-variant-ligatures:none;padding:96px">{inside}<aside>{html.escape(notes)}</aside></section>')
    (SLIDES/f"{name}.html").write_text(doc+"\n")

def terminal(x, y, w, rows, *, fs=36, step=66, shell="zsh"):
    """A VS Code terminal, with the visible tab, prompt and output colors of chapter 78."""
    chrome = label(24,8,126,"PROBLEMS",19,"#9D9D9D")
    chrome += label(165,8,100,"OUTPUT",19,"#9D9D9D")+label(281,8,140,"TERMINAL",19,"#E7E7E7",700)
    chrome += f'<hr style="{pos(281,44,98)}border:0;border-top:2px solid #E7E7E7;margin:0">'
    chrome += label(w-180,8,150,shell,19,"#BFC6D4",500)
    body = panel(0,0,w,48,chrome,"#1F1F1F",12)
    for i, (kind, val) in enumerate(rows):
        color = {"cmd":"#FFFFFF","out":"#CCCCCC","err":"#F48771","dim":"#9D9D9D","mark":"#CCCCCC"}[kind]
        body += label(30,72+i*step,w-60,mark(val) if kind=="mark" else val,fs,color,700 if kind=="cmd" else 500,mono=True,raw=kind=="mark")
    return panel(x,y,w,100+len(rows)*step,body,"#181818")

def syntax(line, filename):
    if filename.endswith(".js"):
        colors = {"console": "#9CDCFE", "log": "#DCDCAA"}
        return "".join(f'<span style="color:{colors.get(token, "#CE9178")}">{html.escape(token)}</span>'
                       if token in colors or token.startswith('"') else html.escape(token)
                       for token in re.findall(r'"[^"]*"|[A-Za-z_$]+|.', line))
    return re.sub(r'(&quot;(?:(?:\\&quot;)|(?!&quot;).)*?&quot;)(:)?',
                  lambda m: '<span style="color:'+('#9CDCFE' if m[2] else '#CE9178')+'">'+m[1]+'</span>'+(m[2] or ""),html.escape(line))

def editor(x,y,w,filename,rows,*,fs=34,step=60,start=1,focus=None):
    chrome=label(23,11,63,"JS" if filename.endswith(".js") else "{ }",22,"#CBCB41",700)
    chrome+=label(81,10,330,filename,25,"#FFFFFF")+label(w-206,12,188,"npm-practice",20,"#8B949E")
    chrome+=f'<hr style="{pos(0,1,275)}margin:0;border:0;border-top:3px solid #0078D4">'
    body=panel(0,0,w,56,chrome,"#181818",12)
    for i,line in enumerate(rows):
        line_y=78+i*step
        body+=label(23,line_y+4,54,str(start+i),int(fs*.78),"#858585",mono=True)
        code=syntax(line,filename)
        if focus == i:
            code=f'<span {MARK(1)} style="background:#294035">{code}</span>'
        body+=label(82,line_y,w-98,code,fs,"#D4D4D4",mono=True,raw=True)
    return panel(x,y,w,110+len(rows)*step,body,"#1F1F1F")

def rows_table(y, rows, *, gap=132):
    groups=[]
    for desc, command, result in rows:
        line='<div style="position:relative;height:'+str(gap)+'px;border-top:2px solid '+LINE+'">'
        line+=label(18,28,477,desc,32,INK,700)+label(508,29,590,command,32,BLUE,700,mono=True)+label(1130,31,570,result,29,SUB)
        groups.append(line+'</div>')
    return f'<div {STAGGER(1,90)} style="{pos(96,y,1728)}">'+''.join(groups)+'</div>'

def arrow_label(x,y,w,message,step=1,color=BLUE):
    return label(x,y,w,"←  "+message,29,color,700,attrs=reveal(step))

cover=label(128,241,862,"풀스택 AI/AX 엔지니어 · 80",28,"#F2C94C",700)
cover+=f'<h1 {SLAM(1)} style="{pos(128,330,900)}font-size:88px;line-height:1.14;font-weight:900;color:{PAPER}">nvm과 npm으로<br>프로젝트 준비하기</h1>'
cover+=label(128,601,850,"짝과 Node 버전을 맞추고\n카페 메뉴를 명령 하나로 출력해요.",38,"#BFC6D4")
cover+=label(1060,265,740,"npm-practice",27,"#BFC6D4",700,mono=True)
cover+=terminal(1060,335,734,[("cmd","$ npm run menu"),("out","> node menu.js"),("mark","오늘의 메뉴: 라떼")],fs=34,step=83)
write("cover","들어가기","",cover,"66번에서 node main.js로 파일을 실행했어요. 마지막에는 방금 본 메뉴 명령을 직접 만들어요.",section="intro")

body=terminal(96,255,1025,[("cmd","$ node -v"),("out","v24.11.1")],fs=48,step=94)
body+=label(1200,264,615,"짝의 터미널",28,SUB,700)+label(1200,334,620,"v26.14.0",64,BLUE,700,mono=True)
body+=underline(1,126,372,478, "#E0A24A",5)
body+=label(96,705,1650,"두 사람이 같은 버전에서 실행하려면 어디에서 바꿀까요?",43,INK,700)
write("why","시작 · 66번 실습에서","같은 파일을 열어도 Node 버전은 다를 수 있어요",body,"24.11.1은 전환 전 실습 Mac에서 확인한 값이에요. 같은 버전으로 다시 확인해야 할 때 무엇을 쓸지 물어보세요.",footer="이번 실습의 예시는 26.14.0이에요. 수업에서 지정한 버전이 있으면 그 숫자를 써요.")

body=rows_table(302,[("nvm","nvm use 26.14.0","사용할 Node 버전을 골라요."),("Node.js","node menu.js","JS 파일을 실행해요."),("npm","npm init","프로젝트 설정 파일을 만들어요.")],gap=142)
body+=label(114,222,462,"도구",25,SUB,700)+label(604,222,560,"터미널에서 쓸 명령",25,SUB,700)+label(1226,222,585,"무엇이 달라질까요?",25,SUB,700)
write("map","1. 도구 구분하기","버전을 고르는 도구와 파일을 실행하는 도구",body,"npm은 패키지 관리 도구예요. 오늘은 프로젝트 설정을 만들고 등록한 명령을 부르는 데 써요.",section="p1",footer="짝과 결과를 비교하려면 어떤 Node로 실행했는지 먼저 알아야 해요.",why=True)

body=label(96,227,800,"macOS",38,INK,700)+label(983,227,800,"Windows",38,INK,700)
body+=terminal(96,305,842,[("cmd","$ command -v nvm"),("cmd","$ nvm ls")],fs=36,step=80)
body+=terminal(983,305,841,[("cmd","PS> nvm version"),("cmd","PS> nvm list")],fs=36,step=80,shell="PowerShell")
body+=label(96,650,842,"nvm-sh/nvm 설치 후 새 터미널을 열어요.",30,SUB)+label(983,650,841,"NVM for Windows 설치 후 PowerShell을 열어요.",29,SUB)
write("platform","1. 도구 구분하기","내 PC에 설치한 nvm으로 버전 목록을 열어요",body,"설치 안내는 README에 있어요. Windows는 기존 Node 경로와 겹치는지도 확인해요. PS>와 $는 프롬프트예요.",footer="목록에서 수업에 쓸 버전을 찾으세요. 현재 선택한 버전은 node -v로 확인해요.")

body=terminal(96,210,1324,[("cmd","$ nvm use 26.14.0"),("out","Now using node v26.14.0 (npm v11.21.3)"),("cmd","$ node -v"),("out","v26.14.0"),("cmd","$ npm -v"),("out","11.21.3")],fs=36,step=75)
body+=arrow_label(420,507,400,"Node 버전",1,"#8FB4F5")+arrow_label(400,657,420,"npm 버전",2,"#91D8A2")
write("use","2. Node 버전 맞추기","버전을 바꾼 뒤 Node와 npm을 각각 확인해요",body,"macOS에서 실제로 선택한 결과예요. nvm use 뒤 두 명령을 따로 실행해 보세요.",section="p2",footer="Node가 여러 버전 설치돼 있어도 지금 이 터미널이 쓰는 버전은 하나예요.",why=True)

body=terminal(96,231,1086,[("cmd","$ cd ~"),("cmd","$ mkdir npm-practice"),("cmd","$ cd npm-practice"),("cmd","$ ls")],fs=40,step=78,shell="zsh / Git Bash")
body+=label(1270,260,540,"작업할 폴더",26,SUB,700)+label(1270,345,540,"~",48,INK,700,mono=True)+label(1270,450,545,"└ npm-practice",42,BLUE,700,mono=True)
body+=label(1270,574,535,"아직 파일이 없어서\nls 아래가 비어 있어요.",29,SUB,attrs=reveal())
write("folder","3. npm 프로젝트 시작하기","빈 폴더 npm-practice에 들어가요",body,"이미 같은 이름의 폴더가 있다면 내용을 확인하고, 비어 있는 다른 폴더에서 시작해요.",section="p3",footer="npm init은 지금 들어와 있는 폴더에 package.json을 만들어요.",why=True)

body=terminal(96,213,1280,[("cmd","$ npm init"),("out","package name: (npm-practice)"),("out","version: (1.0.0)"),("out","description:"),("out","entry point: (index.js)")],fs=38,step=80)
body+=arrow_label(815,367,490,"폴더 이름",1,"#8FB4F5")+arrow_label(530,447,500,"프로젝트 버전",1,"#8FB4F5")
body+=keys(2,1360,670,"Enter",30)
write("questions","3. npm 프로젝트 시작하기","괄호 안의 값을 쓰려면 Enter를 눌러요",body,"일부 질문만 보이고 있어요. 기본값으로 끝까지 진행하세요. npm 버전이나 개인 설정에 따라 질문은 달라질 수 있어요.",footer="질문에 적은 이름과 버전은 나중에 package.json을 열어 다시 볼 수 있어요.",why=True)

body=terminal(96,256,1030,[("out","Is this OK? (yes)"),("cmd","$ ls"),("out","package.json")],fs=42,step=80)
body+=label(1200,250,610,"탐색기",25,SUB,700)+rule(1200,318,608)+label(1200,347,620,"⌄  npm-practice",38,INK,700)
body+=label(1235,452,570,"{ }  package.json",35,BLUE,700,mono=True,attrs=reveal())
write("confirm","3. npm 프로젝트 시작하기","마지막 질문을 넘기면 package.json이 생겨요",body,"Is this OK?에서 Enter를 누른 다음 ls로 확인해요. main에 적힌 index.js는 npm init이 만들지 않아요.",footer="VS Code에서 npm-practice 폴더를 열고, 탐색기에서 package.json을 누르세요.")

body=editor(96,232,1180,"package.json",["{",'  "name": "npm-practice",','  "version": "1.0.0",','  "description": "",'],fs=40,step=85,focus=2)
body+=arrow_label(835,393,420,"프로젝트 이름",1,"#8FB4F5")+arrow_label(743,478,430,"프로젝트 버전",1,"#8FB4F5")
write("fields","3. npm 프로젝트 시작하기","1.0.0은 내가 만드는 프로젝트의 버전이에요",body,"파일의 처음 네 줄이에요. Node와 npm 버전을 바꿔도 이 파일의 version이 자동으로 달라지지는 않아요.",footer="72번에서 본 JSON이에요. name과 version의 키와 값 모두 큰따옴표로 감싸요.")

body=terminal(96,235,1728,[("cmd","$ npm run"),("out","Lifecycle scripts included in npm-practice@1.0.0:"),("out","  test"),("out",'    echo "Error: no test specified" && exit 1')],fs=37,step=82)
body+=label(96,736,1670,"test는 npm init이 기본으로 넣어 준 스크립트예요.",34,SUB)
body+=underline(1,169,260,515,"#E0A24A",5)
write("scripts","3. npm 프로젝트 시작하기","npm run으로 등록된 명령을 찾아요",body,"npm run에 이름을 붙이지 않으면 이 프로젝트에 등록된 명령을 볼 수 있어요.",footer="팀원이 만든 프로젝트도 package.json의 scripts에서 실행할 명령을 찾을 수 있어요.",why=True)

body=terminal(96,240,1390,[("cmd","$ npm run dev"),("err",'npm error Missing script: "dev"'),("cmd","$ npm run")],fs=42,step=95)
body+=box(1,117,400,865,72,"#F48771",4,8)
body+=label(96,727,1680,"이 폴더에 등록된 이름은 test예요. dev는 아직 없어요.",36,INK,700,attrs=reveal(2))
write("missing","4. 오류 읽기","dev를 찾을 수 없다면 scripts를 확인해요",body,"빈 프로젝트에서 직접 실행한 오류 중 읽을 한 줄이에요. 현재 폴더도 pwd와 ls로 확인하세요.",section="p4",footer="다음 Vite 실습에서 같은 명령을 실행하기 전에 두 프로젝트의 scripts를 비교해 보세요.")

body=terminal(96,215,1080,[("cmd","$ nvm ls"),("cmd","$ nvm install 26.14.0"),("cmd","$ nvm use 26.14.0"),("cmd","$ node -v"),("out","v26.14.0")],fs=36,step=83)
body+=arrow_label(1210,370,605,"목록에 없을 때만 설치",1,ORANGE)+arrow_label(1210,453,605,"설치한 버전 선택",2,BLUE)+arrow_label(1210,620,605,"짝의 결과와 비교",3,GREEN)
write("scenario-version","5. 실제 상황","짝의 Node 버전이 26.14.0이라면",body,"macOS에서 입력할 순서예요. nvm ls 출력은 생략했어요. Windows에서는 nvm list를 써요.",section="p5",footer="목록에 이미 있으면 설치 줄을 건너뛰고 nvm use부터 실행하세요.")

body=editor(96,224,1180,"menu.js",['console.log("오늘의 메뉴: 라떼");'],fs=41,step=70)
body+=terminal(448,534,1376,[("cmd","$ node menu.js"),("mark","오늘의 메뉴: 라떼")],fs=40,step=70)
body+=label(96,552,325,"저장한 뒤\n터미널에서 실행",32,BLUE,700)
write("menu-file","5. 실제 상황","카페 메뉴를 파일에 쓰고 터미널에서 실행해요",body,"npm-practice 안에 menu.js를 만들고 저장해요. 위 코드를 실행하면 아래 출력이 나와요.",footer="66번에서 main.js를 실행했을 때와 같아요. 이번 파일 이름은 menu.js예요.")

test='    "test": "echo \\"Error: no test specified\\" && exit 1",'
body=editor(96,242,1728,"package.json",['  "scripts": {',test,'    "menu": "node menu.js"','  }'],fs=36,step=90,start=9,focus=2)
body+=label(96,780,1700,"test 줄 끝에 쉼표를 찍고, 그 아래에 menu를 적어요.",35,INK,700)
write("menu-script","5. 실제 상황","node menu.js에 menu라는 이름을 붙여요",body,"기존 test를 남기고 menu를 추가해요. npm 버전에 따라 실제 줄 번호와 항목 순서는 달라질 수 있어요.",footer="팀원은 JS 파일 이름을 몰라도 npm run으로 실행할 명령을 찾을 수 있어요.",why=True)

body=terminal(96,234,1250,[("cmd","$ npm run menu"),("out","> npm-practice@1.0.0 menu"),("out","> node menu.js"),("out","오늘의 메뉴: 라떼")],fs=40,step=90)
body+=arrow_label(805,395,480,"등록한 이름",1,"#8FB4F5")+arrow_label(565,485,520,"실행된 명령",2,"#8FB4F5")+arrow_label(538,575,490,"파일의 출력",3,"#91D8A2")
write("menu-run","5. 실제 상황","npm이 실행한 명령과 메뉴가 차례로 나와요",body,"README 실습 마지막에서는 라떼를 모카로 고치고 같은 명령을 다시 실행해요.",footer="menu.js에서 라떼를 모카로 바꿔 보세요. npm run menu의 마지막 줄이 어떻게 바뀌나요?")

body=rows_table(247,[("짝과 버전을 맞출 때","node -v","현재 Node 버전 확인"),("빈 폴더에서 시작할 때","npm init","프로젝트 설정 만들기"),("실행할 이름을 찾을 때","npm run","등록된 스크립트 확인"),("메뉴 코드를 실행할 때","npm run menu","menu.js의 출력 확인")],gap=127)
body+=panel(96,812,1728,112,label(32,31,190,"이어서",28,"#E8590C",700)+label(210,29,1470,"다음 시간에는 Vite가 만든 package.json에서 dev를 찾아요.",32), "#FFFFFF",16,f"border:2px solid {LINE}")
write("recap","정리","이럴 때 이 명령을 써요",body,"오늘 만든 폴더를 남겨 두세요. Vite 프로젝트는 다른 폴더에서 만들고 두 설정 파일을 비교해요.",section="end")

(SLIDES/"deck.json").write_text(json.dumps({"v":4,"title":"nvm과 npm으로 프로젝트 준비하기","order":order,"sections":parts},ensure_ascii=False,indent=2)+"\n")
