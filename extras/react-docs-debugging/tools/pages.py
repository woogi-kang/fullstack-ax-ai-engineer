"""Writes every my-cafe state the extra deck (React 번외 4: 공식 문서와 디버깅) shows into tools/pages/NAME/ (only the files under src/ the student types;
main.tsx and index.css stay as 81 and 84 left them, vite.config.ts has the proxy 92 added). tools/demo.js copies each
state into a real Vite project, saves the files through Prettier, runs tsc, serves api/menus.json with
`python3 -m http.server 8000`, opens the page in Chromium and runs the steps each scenario lists (server on or off,
a slow answer, a click).
92 ends with App = Header, MenuList, Footer; MenuList keeps the search keyword and a menus state that useEffect fills
from /api/menus.json with an async function inside the effect. 93 starts there."""
import json, os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "pages")
shutil.rmtree(OUT, ignore_errors=True)

MAIN = "min-h-screen bg-amber-50 p-10"
H1 = "text-center text-4xl font-bold text-amber-900"
CARD = "mx-auto mt-6 max-w-sm rounded-2xl border border-amber-200 bg-white p-6 shadow-md hover:bg-amber-100"
H2 = "text-2xl font-bold text-amber-900"
PRICE = "mt-2 text-lg text-amber-700"
BTN = "mt-4 rounded-full bg-green-700 px-5 py-2 font-bold text-white"
SOLD = "mt-4 font-bold text-gray-400"
BADGE = "ml-2 rounded-full bg-red-100 px-3 py-1 text-sm font-bold text-red-700"
INPUT = "mx-auto mt-6 block w-full max-w-sm rounded-lg border border-amber-300 bg-white px-4 py-2"
TOTAL = "mt-6 text-center text-xl font-bold text-amber-900"
BAR = "mx-auto mt-6 max-w-sm rounded-xl bg-amber-900 p-4 text-center text-lg font-bold text-white"
QBTN = "rounded-lg bg-amber-700 px-4 py-2 font-bold text-white"

MENU_TS = """export type Menu = {
  id: number;
  name: string;
  price: number;
  soldOut: boolean;
};
"""
LOAD = "mt-6 text-center text-lg text-amber-700"
ERRBOX = "mx-auto mt-6 max-w-sm rounded-xl bg-red-50 p-4 text-center font-bold text-red-700"
RETRY = "mt-3 rounded-full bg-red-700 px-5 py-2 text-white"


CARD88 = f"""type MenuCardProps = {{
  name: string;
  price: number;
  soldOut: boolean;
  onAdd: () => void;
}};

function MenuCard({{ name, price, soldOut, onAdd }}: MenuCardProps) {{
  return (
    <div className="{CARD}">
      <h2 className="{H2}">
        {{name}}
        {{soldOut && <span className="{BADGE}">품절</span>}}
      </h2>
      <p className="{PRICE}">{{price}}원</p>
      {{soldOut ? (
        <p className="{SOLD}">오늘은 품절이에요</p>
      ) : (
        <button className="{BTN}" onClick={{onAdd}}>
          담기
        </button>
      )}}
    </div>
  );
}}

export default MenuCard;
"""

FOOTER_TS = """function Footer() {
  return (
    <footer className="mt-10 text-center text-sm text-amber-700">
      우리구 커피로 1 · 전화 02-123-4567
    </footer>
  );
}

export default Footer;
"""
HEADER = ("type HeaderProps = {\n  count: number;\n};\n\nexport default function Header({ count }: HeaderProps) {\n  return (\n    <header>\n"
          f'      <h1 className="{H1}">우리 카페 메뉴</h1>\n'
          '      <p className="mt-2 text-center text-amber-700">매일 9시부터 21시까지 열어요</p>\n'
          f'      <p className="{BAR}">장바구니 {{count}}잔</p>\n    </header>\n  );\n}}\n')
SEARCH_BLOCK = (f'      <input\n        className="{INPUT}"\n        placeholder="메뉴 찾기"\n        value={{keyword}}\n'
                '        onChange={(e) => setKeyword(e.target.value)}\n      />\n')
CARDS = '      {shown.map((m) => (\n        <MenuCard key={m.id} name={m.name} price={m.price} soldOut={m.soldOut} onAdd={onAdd} />\n      ))}\n'
EMPTY_PLAIN = f'      {{shown.length === 0 && <p className="mt-4 text-center text-amber-700">찾는 메뉴가 없어요</p>}}\n'
EMPTY_LOAD = f'      {{!loading && !error && shown.length === 0 && <p className="mt-4 text-center text-amber-700">찾는 메뉴가 없어요</p>}}\n'
LOADING_P = f'      {{loading && <p className="{LOAD}">메뉴를 불러오는 중이에요…</p>}}\n'
ERROR_P = f'      {{error && <p className="{ERRBOX}">{{error}}</p>}}\n'
ERROR_RETRY = (f'      {{error && (\n        <div className="{ERRBOX}">\n          <p>{{error}}</p>\n'
               f'          <button className="{RETRY}" onClick={{() => setTryCount(tryCount + 1)}}>\n            다시 시도\n          </button>\n        </div>\n      )}}\n')

PATH_OK = "/api/menus.json"


def load_fn(path=PATH_OK, mode="plain", logs=False):
    """The async function inside useEffect, in the shape each part of the deck shows."""
    fetch = f'      const res = await fetch("{path}");\n'
    ok = '      if (!res.ok) {\n        throw new Error(`서버 응답 오류: ${res.status}`);\n      }\n'
    body_ok = fetch + (ok if mode != "plain" and mode != "loading" else "") + "      const data = await res.json();\n      setMenus(data);\n"
    if mode == "plain":
        return "    async function loadMenus() {\n" + body_ok.replace("      ", "      ") + "    }\n"
    if mode == "loading":
        return "    async function loadMenus() {\n" + body_ok + "      setLoading(false);\n    }\n"
    ind = lambda s: "".join("  " + l + "\n" for l in s.rstrip("\n").split("\n"))
    start = ("    setLoading(true);\n    setError(null);\n" if mode == "retry" else "")
    return ("    async function loadMenus() {\n" + start + "      try {\n" + ind(body_ok.replace("      ", "      ", 1)).replace("        ", "        ")
            + "      } catch (err) {\n        console.error(err);\n        setError(\"메뉴를 불러오지 못했어요\");\n      } finally {\n        setLoading(false);\n      }\n    }\n")


PROPS = "type MenuListProps = {\n  onAdd: () => void;\n};\n\n"
TITLE_EFF = '  useEffect(() => {\n    document.title = keyword ? `${keyword} 찾는 중 - 우리 카페` : "우리 카페";\n  }, [keyword]);\n\n'


def menulist(mode="plain", path=PATH_OK, call="\n    loadMenus();\n", deps="[]", fn=None, jsx=None, extra_state="", reset=True):
    imp = 'import { useEffect, useState } from "react";\nimport MenuCard from "./MenuCard";\nimport type { Menu } from "../data/menu";\n\n'
    st = '  const [menus, setMenus] = useState<Menu[]>([]);\n  const [keyword, setKeyword] = useState("");\n'
    if mode != "plain":
        st += "  const [loading, setLoading] = useState(true);\n"
    if mode in ("full", "retry", "nook"):
        st += "  const [error, setError] = useState<string | null>(null);\n"
    st += extra_state
    st += "  const shown = menus.filter((m) => m.name.includes(keyword));\n"
    eff = "\n  useEffect(() => {\n" + (fn or load_fn(path, mode)) + call + f"  }}, {deps});\n\n" + TITLE_EFF
    shown = ""
    if jsx is None:
        if mode == "plain":
            jsx = EMPTY_PLAIN + CARDS
        elif mode == "loading":
            jsx = LOADING_P + EMPTY_PLAIN.replace("shown.length", "!loading && shown.length") + CARDS
        else:
            jsx = LOADING_P + (ERROR_RETRY if mode == "retry" else ERROR_P) + EMPTY_LOAD + CARDS
    return (imp + PROPS + "function MenuList({ onAdd }: MenuListProps) {\n" + st + eff + shown + "  return (\n    <section>\n" + SEARCH_BLOCK + jsx + "    </section>\n  );\n}\n\nexport default MenuList;\n")


def app(body="      <Header count={count} />\n      <MenuList onAdd={handleAdd} />\n"):
    return ('import { useState } from "react";\nimport Header from "./components/Header";\nimport MenuList from "./components/MenuList";\nimport Footer from "./components/Footer";\n\n'
            "function App() {\n  const [count, setCount] = useState(0);\n\n  function handleAdd() {\n    setCount(count + 1);\n  }\n\n  return (\n" + f'    <main className="{MAIN}">\n' + body + "      <Footer />\n    </main>\n  );\n}\n\nexport default App;\n")


COMMON = {"App.tsx": app(), "components/Header.tsx": HEADER, "components/Footer.tsx": FOOTER_TS,
          "components/MenuCard.tsx": CARD88, "data/menu.ts": MENU_TS}
S = {}


def state(name, list_tsx):
    S[name] = dict(COMMON, **{"components/MenuList.tsx": list_tsx})



# 93 ends here: loading, error, retry. This extra starts from that MenuList.
RETRY_EXTRA = "  const [tryCount, setTryCount] = useState(0);\n"
OK = menulist("retry", deps="[tryCount]", extra_state=RETRY_EXTRA)
state("ok", OK)
state("e_404", OK.replace('"/api/menus.json"', '"/api/menu.json"'))
state("e_nokey", OK.replace("<MenuCard key={m.id} ", "<MenuCard "))
state("e_prise", OK.replace("price={m.price}", "price={m.prise}"))
state("e_syntax", OK.replace("onAdd={onAdd} />", "onAdd={onAdd} >"))
state("debug", OK.replace("      const data = await res.json();\n", "      const data = await res.json();\n        debugger;\n"))
# real situation 3: a sort button. The wrong one sorts the state array in place (react.dev: Updating Arrays in State).
SORT_BTN = ('      <div className="mt-4 text-center">\n        <button className="{QB}" onClick={sortByPrice}>\n          가격 낮은 순\n        </button>\n      </div>\n').replace("{QB}", QBTN)
def sorted_list(body):
    t = OK.replace("  const shown = menus", "  function sortByPrice() {\n" + body + "  }\n\n  const shown = menus")
    return t.replace(SEARCH_BLOCK, SEARCH_BLOCK + SORT_BTN)
state("sort_bad", sorted_list("    setMenus(menus.sort((a, b) => a.price - b.price));\n"))
state("sort_ok", sorted_list("    setMenus([...menus].sort((a, b) => a.price - b.price));\n"))

SORT = "button:text-is('가격 낮은 순')"
STEPS = {
    "ok": {"ok": {"fiber": True, "net": True}, "ok_slow": {"latency": 2000, "early": True, "net": True}, "ok_down": {"server": "off", "net": True}},
    "e_shape": {"shape": {"api": "shape", "net": True}},
    "e_cost": {"cost": {"api": "cost", "fiber": True, "net": True}},
    "e_404": {"e404": {"net": True}},
    "e_nokey": {"nokey": {}},
    "e_prise": {"prise": {"fiber": True}},
    "e_syntax": {"syntax": {}},
    "debug": {"debug": {"pause": True}},
    "sort_bad": {"sort_bad": {"steps": [[SORT, 0]]}},
    "sort_ok": {"sort_ok": {"steps": [[SORT, 0]]}},
}
S["e_shape"] = S["ok"]
S["e_cost"] = S["ok"]

SCN = {}
for name, files in S.items():
    d = os.path.join(OUT, name)
    for f, txt in files.items():
        os.makedirs(os.path.dirname(os.path.join(d, f)), exist_ok=True)
        open(os.path.join(d, f), "w").write(txt)
    SCN[name] = {"files": sorted(files), "shots": STEPS.get(name, {name: {}})}
json.dump(SCN, open(os.path.join(OUT, "scenarios.json"), "w"), ensure_ascii=False, indent=1)

# the server folders: api/menus.json as 92 wrote it, and two changed answers for the real situations
MENUS = [{"id": 1, "name": "아메리카노", "price": 4500, "soldOut": False}, {"id": 2, "name": "라떼", "price": 5000, "soldOut": True},
         {"id": 3, "name": "모카", "price": 5500, "soldOut": False}, {"id": 4, "name": "녹차", "price": 4800, "soldOut": False}]
API = {"ok": MENUS, "shape": {"menus": MENUS}, "cost": [{("cost" if k == "price" else k): v for k, v in m.items()} for m in MENUS]}
for k, v in API.items():
    d = os.path.join(OUT, "_api", k, "api")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "menus.json"), "w").write(json.dumps(v, ensure_ascii=False, indent=2) + "\n")
print(len(S), "states")
