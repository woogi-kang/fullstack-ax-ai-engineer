"""Writes every my-cafe state the deck (89) shows into tools/pages/NAME/ (only the files under src/ the student types;
main.tsx and index.css stay as 81 and 84 left them). tools/demo.js copies each state into a real Vite project, saves
the files through Prettier, runs tsc, opens the page in Chromium and presses the buttons each scenario lists.
88 ends with every MenuCard counting its own cups (useState inside the card); 89 starts there."""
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
SOLD = "mt-4 font-bold text-gray-500"
BAR = "mx-auto mt-6 max-w-sm rounded-xl bg-amber-900 p-4 text-center text-lg font-bold text-white"
QBTN = "rounded-lg bg-amber-700 px-4 py-2 font-bold text-white"

MENU_TS = """export type Menu = {
  id: number;
  name: string;
  price: number;
  soldOut: boolean;
};

export const menus: Menu[] = [
  { id: 1, name: "아메리카노", price: 4500, soldOut: false },
  { id: 2, name: "라떼", price: 5000, soldOut: true },
  { id: 3, name: "모카", price: 5500, soldOut: false },
  { id: 4, name: "녹차", price: 4800, soldOut: false },
];
"""

# ---------- 88's last MenuCard: every card counts its own cups ----------
CARD88 = f"""import {{ useState }} from "react";

type MenuCardProps = {{
  name: string;
  price: number;
  soldOut: boolean;
}};

function MenuCard({{ name, price, soldOut }}: MenuCardProps) {{
  const [qty, setQty] = useState(0);

  function minus() {{
    if (qty > 0) {{
      setQty(qty - 1);
    }}
  }}

  return (
    <div className="{CARD} hover:bg-amber-100">
      <h2 className="{H2}">
        {{name}}
        {{soldOut && <span className="ml-2 rounded-full bg-gray-200 px-3 py-1 text-sm text-gray-600">품절</span>}}
      </h2>
      <p className="{PRICE}">{{price}}원</p>
      {{soldOut ? (
        <p className="mt-4 font-bold text-gray-500">오늘은 품절이에요</p>
      ) : (
        <div className="mt-4">
          <button className="{QBTN}" onClick={{() => minus()}}>
            −
          </button>
          <span className="mx-4 text-xl font-bold text-amber-900">{{qty}}잔</span>
          <button className="{QBTN}" onClick={{() => setQty(qty + 1)}}>
            +
          </button>
        </div>
      )}}
    </div>
  );
}}

export default MenuCard;
"""

APP_IMPORTS = 'import MenuCard from "./components/MenuCard";\nimport { menus } from "./data/menu";\n\n'
H1_LINE = f'      <h1 className="{H1}">우리 카페 메뉴</h1>\n'


def app(body, before="", imports=APP_IMPORTS, state=""):
    return (f"{imports}function App() {{\n{state}  return (\n    <main className=\"{MAIN}\">\n{H1_LINE}{body}    </main>\n  );\n}}\n\nexport default App;\n")


MAP88 = "      {menus.map((m) => (\n        <MenuCard key={m.id} name={m.name} price={m.price} soldOut={m.soldOut} />\n      ))}\n"
S = {}
S["base88"] = {"App.tsx": app(MAP88), "components/MenuCard.tsx": CARD88, "data/menu.ts": MENU_TS}
# App wants the total, but qty lives inside each card
S["why"] = {"App.tsx": app(f'      <p className="{BAR}">장바구니 {{qty}}잔</p>\n' + MAP88), "components/MenuCard.tsx": CARD88, "data/menu.ts": MENU_TS}


# ---------- MenuCard that only tells (onAdd) ----------
def card(props_type, args, button, extra_types=""):
    return f"""type MenuCardProps = {{
  name: string;
  price: number;
  soldOut: boolean;
{extra_types}  onAdd: {props_type};
}};

function MenuCard({{ {args} }}: MenuCardProps) {{
  return (
    <div className="{CARD}">
      <h2 className="{H2}">{{name}}</h2>
      <p className="{PRICE}">{{price}}원</p>
      {{soldOut ? (
        <p className="{SOLD}">오늘은 품절이에요</p>
      ) : (
        {button}
      )}}
    </div>
  );
}}

export default MenuCard;
"""


CARD_MIN = card("() => void", "name, price, soldOut, onAdd", f'<button className="{BTN}" onClick={{onAdd}}>담기</button>')
CARD_ID = card("(id: number) => void", "id, name, price, soldOut, onAdd", f'<button className="{BTN}" onClick={{() => onAdd(id)}}>담기</button>', "  id: number;\n")

STATE_MIN = "  const [count, setCount] = useState(0);\n\n  function handleAdd() {\n    setCount(count + 1);\n  }\n\n"
IMP_STATE = 'import { useState } from "react";\n' + APP_IMPORTS
BAR_COUNT = f'      <p className="{BAR}">장바구니 {{count}}잔</p>\n'
MAP_MIN = "      {menus.map((m) => (\n        <MenuCard key={m.id} name={m.name} price={m.price} soldOut={m.soldOut} onAdd={handleAdd} />\n      ))}\n"
S["min"] = {"App.tsx": app(BAR_COUNT + MAP_MIN, imports=IMP_STATE, state=STATE_MIN), "components/MenuCard.tsx": CARD_MIN, "data/menu.ts": MENU_TS}
# the same with a log: which card was it?
STATE_LOG = '  const [count, setCount] = useState(0);\n\n  function handleAdd() {\n    console.log("담기를 눌렀어요");\n    setCount(count + 1);\n  }\n\n'
S["min_log"] = {"App.tsx": app(BAR_COUNT + MAP_MIN, imports=IMP_STATE, state=STATE_LOG), "components/MenuCard.tsx": CARD_MIN, "data/menu.ts": MENU_TS}
# onAdd={handleAdd()}: called while drawing
S["call_parent"] = {"App.tsx": app(BAR_COUNT + MAP_MIN.replace("onAdd={handleAdd}", "onAdd={handleAdd()}"), imports=IMP_STATE, state=STATE_MIN),
                    "components/MenuCard.tsx": CARD_MIN, "data/menu.ts": MENU_TS}

# ---------- with the id ----------
STATE_ID = '  const [count, setCount] = useState(0);\n\n  function handleAdd(id: number) {\n    console.log("담은 메뉴 번호:", id);\n    setCount(count + 1);\n  }\n\n'
MAP_ID = "      {menus.map((m) => (\n        <MenuCard key={m.id} id={m.id} name={m.name} price={m.price} soldOut={m.soldOut} onAdd={handleAdd} />\n      ))}\n"
S["id"] = {"App.tsx": app(BAR_COUNT + MAP_ID, imports=IMP_STATE, state=STATE_ID), "components/MenuCard.tsx": CARD_ID, "data/menu.ts": MENU_TS}

# ---------- a cart of menus and its total ----------
IMP_CART = 'import { useState } from "react";\nimport MenuCard from "./components/MenuCard";\nimport { menus, type Menu } from "./data/menu";\n\n'
STATE_CART = """  const [cart, setCart] = useState<Menu[]>([]);

  function handleAdd(id: number) {
    const menu = menus.find((m) => m.id === id);
    if (menu) {
      setCart([...cart, menu]);
    }
  }

  const total = cart.reduce((sum, m) => sum + m.price, 0);

"""
BAR_CART = f'      <p className="{BAR}">\n        장바구니 {{cart.length}}잔 · {{total}}원\n      </p>\n'
S["cart"] = {"App.tsx": app(BAR_CART + MAP_ID, imports=IMP_CART, state=STATE_CART), "components/MenuCard.tsx": CARD_ID, "data/menu.ts": MENU_TS}

# ---------- errors ----------
S["e_call_child"] = dict(S["id"], **{"components/MenuCard.tsx": CARD_ID.replace("onClick={() => onAdd(id)}", "onClick={onAdd(id)}")})
S["e_missing"] = dict(S["min"], **{"App.tsx": S["min"]["App.tsx"].replace(" onAdd={handleAdd}", "")})
S["e_name"] = dict(S["min"], **{"App.tsx": S["min"]["App.tsx"].replace("onAdd={handleAdd}", "onClick={handleAdd}")})
S["e_args"] = dict(S["id"], **{"components/MenuCard.tsx": CARD_ID.replace("onAdd: (id: number) => void;", "onAdd: () => void;")})
# ---------- real situations ----------
CART_TS = f"""export type CartItem = {{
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
IMP_X = 'import { useState } from "react";\nimport MenuCard from "./components/MenuCard";\nimport Cart, { type CartItem } from "./components/Cart";\nimport { menus } from "./data/menu";\n\n'
STATE_X = """  const [cart, setCart] = useState<CartItem[]>([]);

  function handleAdd(id: number) {
    const inCart = cart.find((c) => c.id === id);
    if (inCart) {
      setCart(cart.map((c) => (c.id === id ? { ...c, qty: c.qty + 1 } : c)));
      return;
    }
    const menu = menus.find((m) => m.id === id);
    if (menu) {
      setCart([...cart, { id: menu.id, name: menu.name, price: menu.price, qty: 1 }]);
    }
  }

  function handleRemove(id: number) {
    setCart(cart.filter((c) => c.id !== id));
  }

  function handleClear() {
    setCart([]);
  }

"""
CART_LINE = "      <Cart items={cart} onRemove={handleRemove} onClear={handleClear} />\n"
S["x_cart"] = {"App.tsx": app(MAP_ID + CART_LINE, imports=IMP_X, state=STATE_X),
               "components/MenuCard.tsx": CARD_ID, "components/Cart.tsx": CART_TS, "data/menu.ts": MENU_TS}

# the whole mini cafe: header count, search (88), menu cards, cart
HEADER_TS = f"""type HeaderProps = {{
  count: number;
}};

function Header({{ count }}: HeaderProps) {{
  return (
    <header>
      <h1 className="{H1}">우리 카페 메뉴</h1>
      <p className="{BAR}">장바구니 {{count}}잔</p>
    </header>
  );
}}

export default Header;
"""
SEARCH_TS = """type SearchBoxProps = {
  keyword: string;
  onSearch: (text: string) => void;
};

function SearchBox({ keyword, onSearch }: SearchBoxProps) {
  return (
    <input
      className="mx-auto mt-6 block w-full max-w-sm rounded-xl border border-amber-300 bg-white p-3 text-lg"
      placeholder="메뉴 찾기"
      value={keyword}
      onChange={(e) => onSearch(e.target.value)}
    />
  );
}

export default SearchBox;
"""
IMP_APP = ('import { useState } from "react";\nimport Header from "./components/Header";\nimport SearchBox from "./components/SearchBox";\n'
           'import MenuCard from "./components/MenuCard";\nimport Cart, { type CartItem } from "./components/Cart";\nimport { menus } from "./data/menu";\n\n')
STATE_APP = STATE_X.replace("  const [cart, setCart] = useState<CartItem[]>([]);\n", '  const [cart, setCart] = useState<CartItem[]>([]);\n  const [keyword, setKeyword] = useState("");\n') + \
    "  const shown = menus.filter((m) => m.name.includes(keyword));\n  const count = cart.reduce((sum, c) => sum + c.qty, 0);\n\n"
APP_FULL = (IMP_APP + "function App() {\n" + STATE_APP + "  return (\n" + f'    <main className="{MAIN}">\n'
            + "      <Header count={count} />\n      <SearchBox keyword={keyword} onSearch={setKeyword} />\n"
            + MAP_ID.replace("menus.map", "shown.map") + CART_LINE + "    </main>\n  );\n}\n\nexport default App;\n")
S["x_app"] = {"App.tsx": APP_FULL, "components/Header.tsx": HEADER_TS, "components/SearchBox.tsx": SEARCH_TS,
              "components/MenuCard.tsx": CARD_ID, "components/Cart.tsx": CART_TS, "data/menu.ts": MENU_TS}

# what demo.js presses: shot name -> list of steps; a step is [css selector, index among matches] or ["type", selector, text]
ADD = "button:text-is('담기')"
PLUS = "button:text-is('+')"
STEPS = {
    "base88": {"base88": [], "base88_c": [[PLUS, 0], [PLUS, 0], [PLUS, 1]]},
    "why": {"why": []},
    "min": {"min0": [], "min": [[ADD, 0], [ADD, 0], [ADD, 1]]},
    "min_log": {"min_log": [[ADD, 0], [ADD, 1], [ADD, 2]]},
    "call_parent": {"call_parent": []},
    "id": {"id": [[ADD, 0], [ADD, 1], [ADD, 2]]},
    "cart": {"cart0": [], "cart": [[ADD, 0], [ADD, 1], [ADD, 2]]},
    "e_call_child": {"e_call_child": []},
    "e_missing": {"e_missing": [[ADD, 0]]},
    "e_name": {"e_name": [[ADD, 0]]},
    "e_args": {"e_args": [[ADD, 1]]},
    "x_cart": {"x_cart0": [], "x_cart": [[ADD, 0], [ADD, 0], [ADD, 1], [ADD, 2]], "x_cart_rm": [[ADD, 0], [ADD, 0], [ADD, 1], [ADD, 2], ["button:text-is('빼기')", 1]],
               "x_cart_clear": [[ADD, 0], [ADD, 1], ["button:text-is('비우기')", 0]]},
    "x_app": {"x_app": [[ADD, 0], [ADD, 0], [ADD, 1], ["type", "input", "라"]], "x_app_full": [[ADD, 0], [ADD, 0], [ADD, 1]]},
}

SCN = {}
for name, files in S.items():
    d = os.path.join(OUT, name)
    for f, txt in files.items():
        os.makedirs(os.path.dirname(os.path.join(d, f)), exist_ok=True)
        open(os.path.join(d, f), "w").write(txt)
    SCN[name] = {"files": sorted(files), "shots": STEPS.get(name, {name: []})}
json.dump(SCN, open(os.path.join(OUT, "scenarios.json"), "w"), ensure_ascii=False, indent=1)
print(len(S), "states")
