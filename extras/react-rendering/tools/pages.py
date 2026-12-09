"""Writes every my-cafe state the 번외 deck "React 렌더링 원리" shows into tools/pages/NAME/ (only files under src/ that
the student types; main.tsx keeps StrictMode as create-vite left it, index.css is 84's @import "tailwindcss",
vite.config.ts has 92's proxy). tools/demo.js copies each state into a real Vite project, saves it through Prettier,
runs tsc, serves api/menus.json with `python3 -m http.server 8000`, opens the page in Chromium and runs each shot's steps.
The base is the cafe app as 93 left it (App keeps count, MenuList fetches /api/menus.json with loading and error),
with one console.log line added to each component the way a student would check who renders."""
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
BAR = "mx-auto mt-6 max-w-sm rounded-xl bg-amber-900 p-4 text-center text-lg font-bold text-white"
BIG = "mt-6 text-center text-2xl text-amber-900"
ROW = "mt-4 flex justify-center gap-3"
LOAD = "mt-6 text-center text-lg text-amber-700"
ERRBOX = "mx-auto mt-6 max-w-sm rounded-xl bg-red-50 p-4 text-center font-bold text-red-700"

MENU_TS = """export type Menu = {
  id: number;
  name: string;
  price: number;
  soldOut: boolean;
};
"""
MENUS = [{"id": 1, "name": "아메리카노", "price": 4500, "soldOut": False}, {"id": 2, "name": "라떼", "price": 5000, "soldOut": True},
         {"id": 3, "name": "모카", "price": 5500, "soldOut": False}, {"id": 4, "name": "녹차", "price": 4800, "soldOut": False}]

APP = """import { useState } from "react";
import Header from "./components/Header";
import MenuList from "./components/MenuList";
import Footer from "./components/Footer";

function App() {
  const [count, setCount] = useState(0);
  console.log("App 렌더", count);

  function handleAdd() {
    setCount(count + 1);
  }

  return (
    <main className="MAIN">
      <Header count={count} />
      <MenuList onAdd={handleAdd} />
      <Footer />
    </main>
  );
}

export default App;
""".replace("MAIN", MAIN)

HEADER = """type HeaderProps = {
  count: number;
};

export default function Header({ count }: HeaderProps) {
  console.log("Header 렌더", count);
  return (
    <header>
      <h1 className="H1">우리 카페 메뉴</h1>
      <p className="mt-2 text-center text-amber-700">매일 9시부터 21시까지 열어요</p>
      <p className="BAR">장바구니 {count}잔</p>
    </header>
  );
}
""".replace("H1", H1).replace("BAR", BAR)

FOOTER = """function Footer() {
  console.log("Footer 렌더");
  return (
    <footer className="mt-10 text-center text-sm text-amber-700">
      우리구 커피로 1 · 전화 02-123-4567
    </footer>
  );
}

export default Footer;
"""

CARDTSX = """type MenuCardProps = {
  name: string;
  price: number;
  soldOut: boolean;
  onAdd: () => void;
};

function MenuCard({ name, price, soldOut, onAdd }: MenuCardProps) {
  console.log("MenuCard 렌더", name);
  return (
    <div className="CARD">
      <h2 className="H2">
        {name}
        {soldOut && <span className="BADGE">품절</span>}
      </h2>
      <p className="PRICE">{price}원</p>
      {soldOut ? (
        <p className="SOLD">오늘은 품절이에요</p>
      ) : (
        <button className="BTN" onClick={onAdd}>
          담기
        </button>
      )}
    </div>
  );
}

export default MenuCard;
""".replace("CARD", CARD, 1).replace("H2", H2, 1).replace("BADGE", BADGE).replace("PRICE", PRICE, 1).replace("SOLD", SOLD, 1).replace("\"BTN\"", f"\"{BTN}\"")

LOADER = """  useEffect(() => {
    async function loadMenus() {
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

    loadMenus();
  }, []);
"""

LIST_HEAD = """import { useEffect, useState } from "react";
import MenuCard from "./MenuCard";
import type { Menu } from "../data/menu";

type MenuListProps = {
  onAdd: () => void;
};

function MenuList({ onAdd }: MenuListProps) {
  const [menus, setMenus] = useState<Menu[]>([]);
  const [keyword, setKeyword] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const shown = menus.filter((m) => m.name.includes(keyword));
"""
LIST_BODY = """
  return (
    <section>
      <input
        className="INPUT"
        placeholder="메뉴 찾기"
        value={keyword}
        onChange={(e) => setKeyword(e.target.value)}
      />
      {loading && <p className="LOAD">메뉴를 불러오는 중이에요…</p>}
      {error && <p className="ERRBOX">{error}</p>}
      {!loading && !error && shown.length === 0 && (
        <p className="mt-4 text-center text-amber-700">찾는 메뉴가 없어요</p>
      )}
      {shown.map((m) => (
        <MenuCard
          key={m.id}
          name={m.name}
          price={m.price}
          soldOut={m.soldOut}
          onAdd={onAdd}
        />
      ))}
    </section>
  );
}

export default MenuList;
""".replace("INPUT", INPUT).replace("\"LOAD\"", f"\"{LOAD}\"").replace("ERRBOX", ERRBOX)

TITLE_FX = """
  useEffect(() => {
    document.title = keyword ? `${keyword} 찾는 중 - 우리 카페` : "우리 카페";
  }, [keyword]);
"""


def menulist(log='  console.log("MenuList 렌더", keyword);\n', loader=LOADER, title=TITLE_FX):
    return LIST_HEAD + log + "\n" + loader + title + LIST_BODY


BASE = {"App.tsx": APP, "components/Header.tsx": HEADER, "components/MenuList.tsx": menulist(),
        "components/MenuCard.tsx": CARDTSX, "components/Footer.tsx": FOOTER, "data/menu.ts": MENU_TS}
STATES = {}


def state(name, files, shots, base=True):
    fs = dict(BASE) if base else {}
    fs.update(files)
    STATES[name] = {"files": sorted(fs), "shots": shots}
    for f, s in fs.items():
        path = os.path.join(OUT, name, f)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w").write(s)


CARD0 = 'button:has-text("담기")'
SEARCH = 'input[placeholder="메뉴 찾기"]'

# 1. the cafe app with a render log in every component
state("log", {}, {
    "log_load": {"muts": True},
    "log_type": {"steps": [["type", SEARCH, "모"]], "muts": True},
    "log_add": {"steps": [[CARD0, 0]], "muts": True},
    "log_fiber": {"fiber": True},
    "log_prod": {"prod": True},
})

# 2. the smallest example: one counter in App
COUNTER = """import { useState } from "react";

function App() {
  const [count, setCount] = useState(0);
  console.log("App 렌더", count);

  return (
    <main className="MAIN">
      <h1 className="H1">우리 카페</h1>
      <p className="BIG">아메리카노 {count}잔</p>
      <div className="mt-4 text-center">
        <button className="BTNX" onClick={() => setCount(count + 1)}>
          한 잔 더
        </button>
      </div>
    </main>
  );
}

export default App;
""".replace("MAIN", MAIN).replace("\"H1\"", f"\"{H1}\"").replace("BIG", BIG).replace("BTNX", "rounded-full bg-green-700 px-5 py-2 font-bold text-white")
BTN1 = 'button:has-text("한 잔 더")'
state("counter", {"App.tsx": COUNTER}, {
    "counter_0": {},
    "counter_1": {"steps": [[BTN1, 0]], "muts": True},
    "counter_3": {"steps": [[BTN1, 0], [BTN1, 0], [BTN1, 0]], "muts": True},
}, base=False)

# 3. a plain let inside the component next to a state
LETVAR = """import { useState } from "react";

function App() {
  const [count, setCount] = useState(0);
  let clicks = 0;
  console.log("App 렌더", "count:", count, "clicks:", clicks);

  function addClick() {
    clicks = clicks + 1;
    console.log("clicks를 올렸어요", clicks);
  }

  return (
    <main className="MAIN">
      <p className="BIG">state count: {count}</p>
      <p className="BIG">let clicks: {clicks}</p>
      <div className="ROW">
        <button className="BTNA" onClick={addClick}>
          clicks + 1
        </button>
        <button className="BTNB" onClick={() => setCount(count + 1)}>
          count + 1
        </button>
      </div>
    </main>
  );
}

export default App;
""".replace("MAIN", MAIN).replace("BIG", BIG).replace("ROW", ROW).replace("BTNA", "rounded-full bg-gray-600 px-5 py-2 font-bold text-white").replace("BTNB", "rounded-full bg-green-700 px-5 py-2 font-bold text-white")
BL_ = 'button:has-text("clicks + 1")'
BS_ = 'button:has-text("count + 1")'
state("letvar", {"App.tsx": LETVAR}, {
    "let_0": {},
    "let_clicks": {"steps": [[BL_, 0], [BL_, 0], [BL_, 0]]},
    "let_count": {"steps": [[BL_, 0], [BL_, 0], [BL_, 0], [BS_, 0]]},
}, base=False)

# 4. set does not change the value this render sees
SNAP = """import { useState } from "react";

function App() {
  const [count, setCount] = useState(0);
  console.log("App 렌더", count);

  function addThree() {
    setCount(count + 1);
    setCount(count + 1);
    setCount(count + 1);
    console.log("set 세 번 뒤 count", count);
  }

  return (
    <main className="MAIN">
      <p className="BIG">아메리카노 {count}잔</p>
      <div className="mt-4 text-center">
        <button className="BTNX" onClick={addThree}>
          세 잔 더
        </button>
      </div>
    </main>
  );
}

export default App;
""".replace("MAIN", MAIN).replace("BIG", BIG).replace("BTNX", "rounded-full bg-green-700 px-5 py-2 font-bold text-white")
state("snap", {"App.tsx": SNAP}, {"snap_1": {"steps": [['button:has-text("세 잔 더")', 0]]}}, base=False)

# 5. what a JSX expression is: an object
JSX = """function App() {
  const title = <h2 className="text-2xl font-bold">라떼</h2>;
  console.log(title);

  return <main className="MAIN">{title}</main>;
}

export default App;
""".replace("MAIN", MAIN)
state("jsx", {"App.tsx": JSX}, {"jsx_obj": {"objects": True}}, base=False)

# 6. a component declared inside another component
INSIDE = """import { useState } from "react";

function App() {
  const [keyword, setKeyword] = useState("");

  function SearchBox() {
    return (
      <input
        className="INPUT"
        placeholder="메뉴 찾기"
        value={keyword}
        onChange={(e) => setKeyword(e.target.value)}
      />
    );
  }

  return (
    <main className="MAIN">
      <SearchBox />
      <p className="BIG">찾는 글자: {keyword}</p>
    </main>
  );
}

export default App;
""".replace("MAIN", MAIN).replace("INPUT", INPUT).replace("BIG", BIG)
OUTSIDE = """import { useState } from "react";

type SearchBoxProps = {
  keyword: string;
  onSearch: (text: string) => void;
};

function SearchBox({ keyword, onSearch }: SearchBoxProps) {
  return (
    <input
      className="INPUT"
      placeholder="메뉴 찾기"
      value={keyword}
      onChange={(e) => onSearch(e.target.value)}
    />
  );
}

function App() {
  const [keyword, setKeyword] = useState("");

  return (
    <main className="MAIN">
      <SearchBox keyword={keyword} onSearch={setKeyword} />
      <p className="BIG">찾는 글자: {keyword}</p>
    </main>
  );
}

export default App;
""".replace("MAIN", MAIN).replace("INPUT", INPUT).replace("BIG", BIG)
state("inside", {"App.tsx": INSIDE}, {"inside_type": {"steps": [["typekeys", SEARCH, "모카"]], "muts": True}}, base=False)
state("outside", {"App.tsx": OUTSIDE}, {"outside_type": {"steps": [["typekeys", SEARCH, "모카"]], "muts": True}}, base=False)

# 7. keys: a memo box per card and a new menu put in front
MEMO = """import { useState } from "react";
import type { Menu } from "./data/menu";

const start: Menu[] = MENUS;

function App() {
  const [menus, setMenus] = useState<Menu[]>(start);

  function addNew() {
    const strawberry = { id: 5, name: "딸기라떼", price: 5800, soldOut: false };
    setMenus([strawberry, ...menus]);
  }

  return (
    <main className="MAIN">
      <div className="text-center">
        <button className="BTNX" onClick={addNew}>
          새 메뉴를 맨 앞에
        </button>
      </div>
      {menus.map((m, i) => (
        <div key={KEY} className="CARDM">
          <h2 className="text-xl font-bold text-amber-900">{m.name}</h2>
          <input className="RINPUT" placeholder="메모" />
        </div>
      ))}
    </main>
  );
}

export default App;
""".replace("MAIN", MAIN).replace("BTNX", "rounded-full bg-green-700 px-5 py-2 font-bold text-white").replace("CARDM", "mx-auto mt-4 flex max-w-sm items-center justify-between gap-4 rounded-2xl border border-amber-200 bg-white p-4").replace("RINPUT", "w-40 rounded-lg border border-amber-300 px-3 py-1").replace("MENUS", json.dumps(MENUS[:3], ensure_ascii=False).replace('"id"', 'id').replace('"name"', 'name').replace('"price"', 'price').replace('"soldOut"', 'soldOut').replace("false", "false").replace("true", "true"))
MEMO_IN = 'input[placeholder="메모"]'
for kname, key in (("keyidx", "i"), ("keyid", "m.id")):
    code = MEMO.replace("KEY", key) if key == "i" else MEMO.replace("KEY", key).replace("(m, i) =>", "(m) =>")
    state(kname, {"App.tsx": code, "data/menu.ts": MENU_TS}, {
        kname + "_typed": {"steps": [["type", MEMO_IN, "샷 추가"]]},
        kname + "_added": {"steps": [["type", MEMO_IN, "샷 추가"], ['button:has-text("새 메뉴를 맨 앞에")', 0]], "muts": True},
    }, base=False)

# 8. effect timeline: render, effect, cleanup
FX_LOG = '  console.log("MenuList 렌더", keyword);\n'
FX_TITLE = """
  useEffect(() => {
    console.log("effect 실행", keyword);
    document.title = keyword ? `${keyword} 찾는 중 - 우리 카페` : "우리 카페";
    return () => {
      console.log("effect 정리", keyword);
    };
  }, [keyword]);
"""
state("fx", {"components/MenuList.tsx": menulist(FX_LOG, LOADER, FX_TITLE)}, {
    "fx_load": {"title": True},
    "fx_type": {"steps": [["type", SEARCH, "모"]], "title": True},
}, base=True)

# 9. a fetch in the effect, on a time line
FT_LOG = '  console.log("렌더", "loading:", loading, "menus:", menus.length);\n'
FT_LOADER = """  useEffect(() => {
    console.log("effect: fetch를 보내요");
    async function loadMenus() {
      try {
        const res = await fetch("/api/menus.json");
        console.log("답이 왔어요", res.status);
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

    loadMenus();
  }, []);
"""
state("ft", {"components/MenuList.tsx": menulist(FT_LOG, FT_LOADER, TITLE_FX)}, {
    "ft_load": {"delay": 1000, "early": True, "wait": 1600},
}, base=True)

# 10. 93's class issue on the same time line: try around the call
TRY_LOADER = """  useEffect(() => {
    async function loadMenus() {
      const res = await fetch("/api/menus.json");
      console.log("3. 서버 답이 왔어요", res.status);
      if (!res.ok) {
        throw new Error(`서버 응답 오류: ${res.status}`);
      }
      const data = await res.json();
      setMenus(data);
    }

    try {
      console.log("1. try 시작");
      loadMenus();
      console.log("2. try 끝");
    } catch (err) {
      console.error("catch가 받았어요", err);
      setError("메뉴를 불러오지 못했어요");
    } finally {
      setLoading(false);
    }
  }, []);
"""
state("trytl", {"components/MenuList.tsx": menulist("", TRY_LOADER, TITLE_FX)}, {
    "trytl_404": {"api": "missing"},
}, base=True)

# 11. render changes something outside: a module level counter
IMPURE = CARDTSX.replace('function MenuCard(', 'let drawn = 0;\n\nfunction MenuCard(', 1).replace(
    '  console.log("MenuCard 렌더", name);\n', '  drawn = drawn + 1;\n').replace(
    '<p className="' + PRICE + '">{price}원</p>', '<p className="' + PRICE + '">{price}원 · {drawn}번째로 그린 카드</p>')
MENU_DATA = MENU_TS + """
export const menus: Menu[] = [
  { id: 1, name: "아메리카노", price: 4500, soldOut: false },
  { id: 2, name: "라떼", price: 5000, soldOut: true },
  { id: 3, name: "모카", price: 5500, soldOut: false },
  { id: 4, name: "녹차", price: 4800, soldOut: false },
];
"""
IMPURE_APP = """import MenuCard from "./components/MenuCard";
import { menus } from "./data/menu";

function App() {
  return (
    <main className="MAIN">
      {menus.map((m) => (
        <MenuCard key={m.id} name={m.name} price={m.price} soldOut={m.soldOut} onAdd={() => {}} />
      ))}
    </main>
  );
}

export default App;
""".replace("MAIN", MAIN)
state("impure", {"components/MenuCard.tsx": IMPURE, "App.tsx": IMPURE_APP, "data/menu.ts": MENU_DATA},
      {"impure_load": {}, "impure_prod": {"prod": True}}, base=False)

# 12. an interval that only sees the first render
STALE = """import { useEffect, useState } from "react";

function App() {
  const [seconds, setSeconds] = useState(0);

  useEffect(() => {
    const id = setInterval(() => {
      setSeconds(SET);
    }, 1000);
    return () => clearInterval(id);
  }, []);

  return (
    <main className="MAIN">
      <p className="BIG">문 연 지 {seconds}초</p>
    </main>
  );
}

export default App;
""".replace("MAIN", MAIN).replace("BIG", BIG)
state("stale", {"App.tsx": STALE.replace("SET", "seconds + 1")}, {"stale_4s": {"wait": 3500}}, base=False)
state("fresh", {"App.tsx": STALE.replace("SET", "(prev) => prev + 1")}, {"fresh_4s": {"wait": 3500}}, base=False)

# 13. push into the same array, then set it
PUSH = """import { useState } from "react";

function App() {
  const [cart, setCart] = useState<string[]>([]);
  console.log("App 렌더", cart.length);

  function addLatte() {
    ADD
    console.log("담았어요", cart.length);
  }

  return (
    <main className="MAIN">
      <p className="BIG">장바구니 {cart.length}잔</p>
      <div className="mt-4 text-center">
        <button className="BTNX" onClick={addLatte}>
          라떼 담기
        </button>
      </div>
    </main>
  );
}

export default App;
""".replace("MAIN", MAIN).replace("BIG", BIG).replace("BTNX", "rounded-full bg-green-700 px-5 py-2 font-bold text-white")
BP = 'button:has-text("라떼 담기")'
state("push", {"App.tsx": PUSH.replace("ADD", 'cart.push("라떼");\n    setCart(cart);')}, {"push_2": {"steps": [[BP, 0], [BP, 0]]}}, base=False)
state("spread", {"App.tsx": PUSH.replace("ADD", 'setCart([...cart, "라떼"]);')}, {"spread_2": {"steps": [[BP, 0], [BP, 0]]}}, base=False)

json.dump(STATES, open(os.path.join(OUT, "scenarios.json"), "w"), ensure_ascii=False, indent=1)
API = os.environ.get("API", "/tmp/work/cafe-server")
os.makedirs(os.path.join(API, "api"), exist_ok=True)
json.dump(MENUS, open(os.path.join(API, "api", "menus.json"), "w"), ensure_ascii=False, indent=2)
print("states:", len(STATES))
