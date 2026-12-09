"""Writes every my-cafe state the deck (React 번외 3: 상태 관리 설계) shows into tools/pages/NAME/ (only the files under
src/ the student types; main.tsx and index.css stay as 81 and 84 left them, vite.config.ts has the proxy 92 added).
tools/demo.js copies each state into a real Vite project, saves the files through Prettier, runs tsc, serves
api/menus.json with `python3 -m http.server 8000`, opens the page in Chromium and runs the steps each scenario lists
(a click, a reload, a price changed in menus.json on the server while the page is open).

The base is the cafe app as 90 to 93 left it, put together: App keeps the cart (89) and saves it in localStorage (91),
Header shows the count, MenuList fetches /api/menus.json (92) with loading and error (93) and filters by keyword and
category (90), MenuCard draws one menu, Cart lists what is in the cart. Every other state changes one thing in it."""
import json, os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "pages")
shutil.rmtree(OUT, ignore_errors=True)

MAIN = "min-h-screen bg-amber-50 p-10"
H1 = "text-center text-4xl font-bold text-amber-900"
CARD = "mx-auto mt-6 max-w-sm rounded-2xl border border-amber-200 bg-white p-6 shadow-md"
H2 = "text-2xl font-bold text-amber-900"
PRICE = "mt-2 text-lg text-amber-700"
BTN = "mt-4 rounded-full bg-green-700 px-5 py-2 font-bold text-white"
SOLD = "mt-4 font-bold text-gray-400"
BADGE = "ml-2 rounded-full bg-red-100 px-3 py-1 text-sm font-bold text-red-700"
INPUT = "mx-auto mt-6 block w-full max-w-sm rounded-lg border border-amber-300 bg-white px-4 py-2"
BAR = "mx-auto mt-6 max-w-sm rounded-xl bg-amber-900 p-4 text-center text-lg font-bold text-white"
LOAD = "mt-6 text-center text-lg text-amber-700"
ERRBOX = "mx-auto mt-6 max-w-sm rounded-xl bg-red-50 p-4 text-center font-bold text-red-700"
ACTIVE = "rounded-full bg-amber-700 px-4 py-1 font-bold text-white"
IDLE = "rounded-full bg-amber-200 px-4 py-1 font-bold text-amber-900"
QBTN = "rounded-lg bg-amber-200 px-3 py-1 font-bold text-amber-900"

MENU_TS = """export type Menu = {
  id: number;
  name: string;
  price: number;
  soldOut: boolean;
  category: string;
};
"""

FOOTER = """function Footer() {
  return (
    <footer className="mt-10 text-center text-sm text-amber-700">
      우리구 커피로 1 · 전화 02-123-4567
    </footer>
  );
}

export default Footer;
"""


def header(extra_prop="", extra_line=""):
    props = "  count: number;\n" + extra_prop
    args = "count" + (", favCount" if extra_prop else "")
    return ("type HeaderProps = {\n" + props + "};\n\nfunction Header({ " + args + " }: HeaderProps) {\n  return (\n    <header>\n"
            f'      <h1 className="{H1}">우리 카페 메뉴</h1>\n'
            '      <p className="mt-2 text-center text-amber-700">매일 9시부터 21시까지 열어요</p>\n'
            f'      <p className="{BAR}">장바구니 {{count}}잔{extra_line}</p>\n    </header>\n  );\n}}\n\nexport default Header;\n')


HEADER = header()


def card(state_lines="", price_expr="price", props_extra="", args_extra="", body_extra="", button=None):
    btn = button or f'        <button className="{BTN}" onClick={{onAdd}}>\n          담기\n        </button>\n'
    return ("type MenuCardProps = {\n  name: string;\n  price: number;\n  soldOut: boolean;\n" + props_extra + "  onAdd: () => void;\n};\n\n"
            "function MenuCard({ name, price, soldOut" + args_extra + ", onAdd }: MenuCardProps) {\n" + state_lines + "  return (\n"
            f'    <div className="{CARD}">\n      <h2 className="{H2}">\n        {{name}}\n'
            f'        {{soldOut && <span className="{BADGE}">품절</span>}}\n      </h2>\n'
            f'      <p className="{PRICE}">{{{price_expr}}}원</p>\n' + body_extra +
            f'      {{soldOut ? (\n        <p className="{SOLD}">오늘은 품절이에요</p>\n      ) : (\n' + btn + '      )}\n    </div>\n  );\n}\n\nexport default MenuCard;\n')


CARD_BASE = card()

CART = f"""export type CartItem = {{
  id: number;
  name: string;
  price: number;
  qty: number;
}};

type CartProps = {{
  items: CartItem[];
  onRemove: (id: number) => void;
  onClear: () => void;
}};

function Cart({{ items, onRemove, onClear }}: CartProps) {{
  const total = items.reduce((sum, c) => sum + c.price * c.qty, 0);

  return (
    <section className="mx-auto mt-6 max-w-sm rounded-2xl bg-white p-6 shadow-md">
      <h2 className="{H2}">장바구니</h2>
      {{items.length === 0 && <p className="mt-2 text-amber-700">아직 담은 메뉴가 없어요</p>}}
      <ul>
        {{items.map((c) => (
          <li key={{c.id}} className="mt-3 text-lg">
            {{c.name}} × {{c.qty}} · {{c.price * c.qty}}원
            <button className="ml-3 rounded-full bg-amber-200 px-3 py-1 text-sm font-bold text-amber-900" onClick={{() => onRemove(c.id)}}>빼기</button>
          </li>
        ))}}
      </ul>
      <p className="mt-4 text-xl font-bold text-amber-900">합계 {{total}}원</p>
      <button className="mt-4 rounded-full bg-amber-900 px-5 py-2 font-bold text-white" onClick={{onClear}}>비우기</button>
    </section>
  );
}}

export default Cart;
"""
# the why scene: total is a state of App and Cart only shows it
CART_TOTALPROP = (CART.replace("  onClear: () => void;\n};", "  onClear: () => void;\n  total: number;\n};")
                  .replace("{ items, onRemove, onClear }", "{ items, onRemove, onClear, total }")
                  .replace("  const total = items.reduce((sum, c) => sum + c.price * c.qty, 0);\n\n", ""))

LOAD_FN = """    async function loadMenus() {
      try {
        const res = await fetch("/api/menus.json");
        if (!res.ok) {
          throw new Error(`서버 응답 오류: ${res.status}`);
        }
        const data = await res.json();
        setMenus(data);
      } catch (err) {
        console.error(err);
        setError("메뉴를 불러오지 못했어요");
      } finally {
        setLoading(false);
      }
    }
"""

FILTER_STATE = '  const [keyword, setKeyword] = useState("");\n  const [category, setCategory] = useState("전체");\n'
CATS = f"""      <div className="mt-4 flex justify-center gap-2">
        {{categories.map((c) => (
          <button key={{c}} className={{category === c ? activeBtn : idleBtn}} onClick={{() => setCategory(c)}}>
            {{c}}
          </button>
        ))}}
      </div>
"""
SEARCH = (f'      <input\n        className="{INPUT}"\n        placeholder="메뉴 찾기"\n        value={{keyword}}\n'
          '        onChange={(e) => setKeyword(e.target.value)}\n      />\n')
CARDS = "      {shown.map((m) => (\n        <MenuCard key={m.id} name={m.name} price={m.price} soldOut={m.soldOut} onAdd={() => onAdd(m)} />\n      ))}\n"


def menulist(filter_state=FILTER_STATE, effect=None, deps="[]", extra_state="", extra_effects="", top="", jsx_extra="", cards=CARDS, props_extra="", args_extra=""):
    imp = 'import { useEffect, useState } from "react";\nimport MenuCard from "./MenuCard";\nimport type { Menu } from "../data/menu";\n\n'
    consts = f'const categories = ["전체", "커피", "차", "디저트"];\nconst activeBtn = "{ACTIVE}";\nconst idleBtn = "{IDLE}";\n\n'
    props = "type MenuListProps = {\n  onAdd: (menu: Menu) => void;\n" + props_extra + "};\n\n"
    st = ("  const [menus, setMenus] = useState<Menu[]>([]);\n  const [loading, setLoading] = useState(true);\n"
          "  const [error, setError] = useState<string | null>(null);\n" + filter_state + extra_state)
    eff = "\n  useEffect(() => {\n" + (effect or (LOAD_FN + "\n    loadMenus();\n")) + f"  }}, {deps});\n" + extra_effects
    shown = ("\n  const shown = menus.filter((m) => {\n    const matchName = m.name.includes(keyword.trim());\n"
             '    const matchCategory = category === "전체" || m.category === category;\n    return matchName && matchCategory;\n  });\n\n')
    jsx = (SEARCH + CATS + jsx_extra + f'      {{loading && <p className="{LOAD}">메뉴를 불러오는 중이에요…</p>}}\n'
           f'      {{error && <p className="{ERRBOX}">{{error}}</p>}}\n'
           '      {!loading && !error && shown.length === 0 && <p className="mt-4 text-center text-amber-700">찾는 메뉴가 없어요</p>}\n' + cards)
    return (imp + top + consts + props + "function MenuList({ onAdd" + args_extra + " }: MenuListProps) {\n" + st + eff + shown
            + "  return (\n    <section>\n" + jsx + "    </section>\n  );\n}\n\nexport default MenuList;\n")


ML_BASE = menulist()

ADD = """  function handleAdd(menu: Menu) {
    const inCart = cart.find((c) => c.id === menu.id);
    if (inCart) {
      setCart(cart.map((c) => (c.id === menu.id ? { ...c, qty: c.qty + 1 } : c)));
    } else {
      setCart([...cart, { id: menu.id, name: menu.name, price: menu.price, qty: 1 }]);
    }
  }
"""
REMOVE = """  function handleRemove(id: number) {
    setCart(cart.filter((c) => c.id !== id));
  }
"""
CLEAR = """  function handleClear() {
    setCart([]);
  }
"""
LS_STATE = """  const [cart, setCart] = useState<CartItem[]>(() => {
    const saved = localStorage.getItem("cart");
    return saved ? JSON.parse(saved) : [];
  });
"""
LS_EFFECT = """  useEffect(() => {
    localStorage.setItem("cart", JSON.stringify(cart));
  }, [cart]);
"""


def app(state=LS_STATE, effects=LS_EFFECT, add=ADD, remove=REMOVE, clear=CLEAR, calc="  const count = cart.reduce((sum, c) => sum + c.qty, 0);\n",
        header_jsx="      <Header count={count} />\n", list_jsx="      <MenuList onAdd={handleAdd} />\n",
        cart_jsx="      <Cart items={cart} onRemove={handleRemove} onClear={handleClear} />\n", react_imp="useEffect, useState"):
    imp = (f'import {{ {react_imp} }} from "react";\nimport Header from "./components/Header";\nimport MenuList from "./components/MenuList";\n'
           'import Cart, { type CartItem } from "./components/Cart";\nimport Footer from "./components/Footer";\nimport type { Menu } from "./data/menu";\n\n')
    body = state + ("\n" + effects if effects else "") + "\n" + add + "\n" + remove + "\n" + clear + "\n" + calc + "\n"
    return (imp + "function App() {\n" + body + "  return (\n" + f'    <main className="{MAIN}">\n' + header_jsx + list_jsx + cart_jsx
            + "      <Footer />\n    </main>\n  );\n}\n\nexport default App;\n")


APP_BASE = app()

COMMON = {"App.tsx": APP_BASE, "components/Header.tsx": HEADER, "components/Footer.tsx": FOOTER, "components/MenuCard.tsx": CARD_BASE,
          "components/MenuList.tsx": ML_BASE, "components/Cart.tsx": CART, "data/menu.ts": MENU_TS}
S = {}


def state(name, **files):
    S[name] = dict(COMMON, **{k.replace("__", "/").replace("_tsx", ".tsx").replace("_ts", ".ts"): v for k, v in files.items()})


state("base")

# ---- why: the total as one more state of App ------------------------------------------------------------------------
ADD_T = ADD.replace("  function handleAdd(menu: Menu) {\n", "  function handleAdd(menu: Menu) {\n    setTotal(total + menu.price);\n")
state("why_total",
      App_tsx=app(state=LS_STATE + "  const [total, setTotal] = useState(0);\n", add=ADD_T,
                  cart_jsx="      <Cart items={cart} total={total} onRemove={handleRemove} onClear={handleClear} />\n"),
      components__Cart_tsx=CART_TOTALPROP)

# ---- local: the cups a card is choosing stay in that card ------------------------------------------------------------
QTY_BTN = (f'        <div className="mt-4 flex items-center gap-3">\n'
           f'          <button className="{QBTN}" onClick={{() => setQty(qty - 1)}} disabled={{qty === 1}}>\n            −\n          </button>\n'
           '          <span className="text-lg font-bold text-amber-900">{qty}잔</span>\n'
           f'          <button className="{QBTN}" onClick={{() => setQty(qty + 1)}}>\n            +\n          </button>\n'
           f'          <button className="rounded-full bg-green-700 px-5 py-2 font-bold text-white" onClick={{() => onAdd(qty)}}>\n            담기\n          </button>\n        </div>\n')
CARD_QTY = (card(state_lines="  const [qty, setQty] = useState(1);\n\n", button=QTY_BTN)
            .replace("  onAdd: () => void;", "  onAdd: (qty: number) => void;"))
CARD_QTY = 'import { useState } from "react";\n\n' + CARD_QTY
ADD_Q = (ADD.replace("handleAdd(menu: Menu)", "handleAdd(menu: Menu, qty: number)").replace("qty: c.qty + 1", "qty: c.qty + qty")
         .replace("price: menu.price, qty: 1", "price: menu.price, qty"))
state("local_qty", App_tsx=app(add=ADD_Q),
      components__MenuCard_tsx=CARD_QTY,
      components__MenuList_tsx=menulist(cards=CARDS.replace("onAdd={() => onAdd(m)}", "onAdd={(qty) => onAdd(m, qty)}"), props_extra="").replace(
          "onAdd: (menu: Menu) => void;", "onAdd: (menu: Menu, qty: number) => void;"))

# ---- url: keyword and category kept in the address ------------------------------------------------------------------
URL_TOP = """function readUrl(name: string, fallback: string) {
  return new URLSearchParams(location.search).get(name) ?? fallback;
}

"""
URL_STATE = '  const [keyword, setKeyword] = useState(() => readUrl("q", ""));\n  const [category, setCategory] = useState(() => readUrl("cat", "전체"));\n'
URL_EFFECT = """
  useEffect(() => {
    const params = new URLSearchParams();
    if (keyword) params.set("q", keyword);
    if (category !== "전체") params.set("cat", category);
    const query = params.toString();
    history.replaceState(null, "", query ? "?" + query : "/");
  }, [keyword, category]);
"""
state("url", components__MenuList_tsx=menulist(filter_state=URL_STATE, top=URL_TOP, extra_effects=URL_EFFECT))

# ---- traps ------------------------------------------------------------------------------------------------------------
# 1. a card copies its price prop into its own state; the list can fetch again (새로 받기)
RELOAD_STATE = "  const [reloadCount, setReloadCount] = useState(0);\n"
RELOAD_BTN = ('      <button className="mx-auto mt-4 block rounded-lg border border-amber-300 px-4 py-1 text-amber-900" onClick={() => setReloadCount(reloadCount + 1)}>\n'
              '        새로 받기\n      </button>\n')
ML_RELOAD = menulist(extra_state=RELOAD_STATE, deps="[reloadCount]", jsx_extra=RELOAD_BTN)
CARD_COPY = 'import { useState } from "react";\n\n' + card(state_lines="  const [cardPrice] = useState(price);\n\n", price_expr="cardPrice")
state("trap_copy", components__MenuList_tsx=ML_RELOAD, components__MenuCard_tsx=CARD_COPY)
state("fix_copy", components__MenuList_tsx=ML_RELOAD)

# 2. the menus from the server kept in localStorage and read first
CACHE_EFFECT = """    const saved = localStorage.getItem("menus");
    if (saved) {
      setMenus(JSON.parse(saved));
      setLoading(false);
      return;
    }

""" + LOAD_FN.replace("        setMenus(data);\n", '        setMenus(data);\n        localStorage.setItem("menus", JSON.stringify(data));\n') + "\n    loadMenus();\n"
state("trap_cache", components__MenuList_tsx=menulist(effect=CACHE_EFFECT))

# 3. the cart kept inside Cart: Header, its sibling, cannot see it
HEADER_SIB = ("function Header() {\n  return (\n    <header>\n"
              f'      <h1 className="{H1}">우리 카페 메뉴</h1>\n'
              f'      <p className="{BAR}">장바구니 {{cart.length}}잔</p>\n    </header>\n  );\n}}\n\nexport default Header;\n')
CART_SIB = ('import { useState } from "react";\n\n' + CART.replace("type CartProps = {\n  items: CartItem[];\n  onRemove: (id: number) => void;\n  onClear: () => void;\n};\n\n", "")
            .replace("function Cart({ items, onRemove, onClear }: CartProps) {\n", "function Cart() {\n  const [cart, setCart] = useState<CartItem[]>([]);\n")
            .replace("items.", "cart.").replace("onClick={() => onRemove(c.id)}", "onClick={() => setCart(cart.filter((x) => x.id !== c.id))}")
            .replace("onClick={onClear}", "onClick={() => setCart([])}"))
APP_SIB = ('import Header from "./components/Header";\nimport MenuList from "./components/MenuList";\nimport Cart from "./components/Cart";\nimport Footer from "./components/Footer";\n\n'
           "function App() {\n  return (\n" + f'    <main className="{MAIN}">\n' + "      <Header />\n      <MenuList onAdd={() => {}} />\n      <Cart />\n      <Footer />\n    </main>\n  );\n}\n\nexport default App;\n")
state("trap_sibling", App_tsx=APP_SIB, components__Header_tsx=HEADER_SIB, components__Cart_tsx=CART_SIB)

# ---- real case: favorites (a heart on each card, the count in Header, kept after F5) ---------------------------------
FAV_STATE = LS_STATE + """  const [favs, setFavs] = useState<number[]>(() => {
    const saved = localStorage.getItem("favs");
    return saved ? JSON.parse(saved) : [];
  });
"""
FAV_EFFECT = LS_EFFECT + """
  useEffect(() => {
    localStorage.setItem("favs", JSON.stringify(favs));
  }, [favs]);
"""
FAV_FN = """  function toggleFav(id: number) {
    setFavs(favs.includes(id) ? favs.filter((f) => f !== id) : [...favs, id]);
  }
"""
FAV_BTN = ('      <button className="mt-2 block text-lg font-bold text-red-600" onClick={onFav}>\n'
           '        {fav ? "♥ 즐겨찾기" : "♡ 즐겨찾기"}\n      </button>\n')
CARD_FAV = card(props_extra="  fav: boolean;\n  onFav: () => void;\n", args_extra=", fav, onFav", body_extra=FAV_BTN)
ML_FAV = menulist(props_extra="  favs: number[];\n  onFav: (id: number) => void;\n", args_extra=", favs, onFav",
                  cards="      {shown.map((m) => (\n        <MenuCard key={m.id} name={m.name} price={m.price} soldOut={m.soldOut} fav={favs.includes(m.id)}"
                        " onFav={() => onFav(m.id)} onAdd={() => onAdd(m)} />\n      ))}\n")
state("fav",
      App_tsx=app(state=FAV_STATE, effects=FAV_EFFECT, clear=CLEAR + "\n" + FAV_FN,
                  header_jsx="      <Header count={count} favCount={favs.length} />\n",
                  list_jsx="      <MenuList onAdd={handleAdd} favs={favs} onFav={toggleFav} />\n"),
      components__Header_tsx=header("  favCount: number;\n", " · ♥ {favCount}"),
      components__MenuCard_tsx=CARD_FAV, components__MenuList_tsx=ML_FAV)

ADD_BTN = "button:text-is('담기')"
RM_BTN = "button:text-is('빼기')"
COFFEE = "button:text-is('커피')"
TEA = "button:text-is('차')"
STEPS = {
    "base": {"base_top": {}, "fix_total": {"steps": [[COFFEE, 0], [ADD_BTN, 0], [ADD_BTN, 1], [RM_BTN, 0]]},
             "url_none": {"steps": [[COFFEE, 0]]}, "url_none_f5": {"steps": [[COFFEE, 0], ["reload"]]},
             "stale_open": {"steps": [["edit"]]}, "stale_f5": {"steps": [["edit"], ["reload"]]},
             "ls_a": {"steps": [[ADD_BTN, 0], [ADD_BTN, 1], ["reload"]]}, "ls_b": {}},
    "why_total": {"why_total": {"steps": [[COFFEE, 0], [ADD_BTN, 0], [ADD_BTN, 1], [RM_BTN, 0]]},
                  "why_total_f5": {"steps": [[COFFEE, 0], [ADD_BTN, 0], [ADD_BTN, 1], ["reload"]]}},
    "local_qty": {"local_qty": {"steps": [["button:text-is('+')", 0], ["button:text-is('+')", 0]]}},
    "url": {"url_cat": {"steps": [[COFFEE, 0]]}, "url_cat_f5": {"steps": [[COFFEE, 0], ["reload"]]},
            "url_link": {"path": "/?cat=%EC%B0%A8"}},
    "trap_copy": {"copy": {"steps": [[COFFEE, 0], ["edit"], ["button:text-is('새로 받기')", 0], [ADD_BTN, 0]]}},
    "fix_copy": {"copy_fix": {"steps": [[COFFEE, 0], ["edit"], ["button:text-is('새로 받기')", 0], [ADD_BTN, 0]]}},
    "trap_cache": {"cache": {"steps": [["edit"], ["reload"], ["reload"]]}, "cache_first": {}},
    "trap_sibling": {},
    "fav": {"fav": {"steps": [["button:text-is('♡ 즐겨찾기')", 0], ["button:text-is('♡ 즐겨찾기')", 1], ["reload"]]}},
}

SCN = {}
for name, files in S.items():
    d = os.path.join(OUT, name)
    for f, txt in files.items():
        os.makedirs(os.path.dirname(os.path.join(d, f)), exist_ok=True)
        open(os.path.join(d, f), "w").write(txt)
    SCN[name] = {"files": sorted(files), "shots": STEPS.get(name, {})}
json.dump(SCN, open(os.path.join(OUT, "scenarios.json"), "w"), ensure_ascii=False, indent=1)
print(len(S), "states")
