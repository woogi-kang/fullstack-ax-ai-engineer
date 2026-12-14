"""Writes every next-cafe state the deck (97) shows into tools/pages/NAME/ plus tools/pages/scenarios.json.
Each state lists the files under app/ and data/ the student has at that moment (globals.css and favicon.ico stay as
create-next-app 16.5.1 made them; next.config.ts keeps its recommended defaults with Cache Components on).
tools/demo.js copies each state into a real Next.js project, saves the files through Prettier, runs tsc, starts
`npm run dev` and lets Chromium open the addresses each shot lists.
96 ends with app/layout.tsx (a header with three Links: 홈, 메뉴, 소개), app/page.tsx, app/about/page.tsx,
app/menu/page.tsx (menus.map with Links) and app/menu/[id]/page.tsx (await params, find, and an if that returns
"없는 메뉴예요"). data/menus.ts holds the Menu type and four menus. 97 starts there."""
import json, os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "pages")
shutil.rmtree(OUT, ignore_errors=True)

H1 = "text-3xl font-bold text-amber-900"
NAV = "mt-3 flex gap-6 text-lg text-amber-800"
BODY = "min-h-screen bg-amber-50 p-8"
P = "text-lg text-amber-900"

MENUS = """export type Menu = {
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


def menus_ts(on=True):
    return MENUS + f"""
const serverOn = {"true" if on else "false"};

export async function getMenus() {{
  await new Promise((resolve) => setTimeout(resolve, 2000));
  if (!serverOn) {{
    throw new Error("메뉴 서버가 꺼져 있어요");
  }}
  return menus;
}}
"""


HEADER = f"""<header className="border-b border-amber-200 pb-4">
          <h1 className="{H1}">우리 카페</h1>
          <nav className="{NAV}">
            <Link href="/">홈</Link>
            <Link href="/menu">메뉴</Link>
            <Link href="/about">소개</Link>
          </nav>{{SEARCH}}
        </header>"""
SEARCH = '\n          <input className="mt-3 rounded-lg border border-amber-300 bg-white px-3 py-1" placeholder="메뉴 검색" />'


def layout(search=False, html=True, header=True):
    hd = HEADER.replace("{SEARCH}", SEARCH if search else "")
    inner = (hd + "\n        " if header else "") + '<main className="mt-6">{children}</main>'
    if html:
        body = f"""    <html lang="ko">
      <body className="{BODY}">
        {inner}
      </body>
    </html>"""
    else:
        body = f"""    <div className="{BODY}">
        {inner}
    </div>"""
    return f"""import type {{ Metadata }} from "next";
import Link from "next/link";
import "./globals.css";

export const metadata: Metadata = {{
  title: "우리 카페",
}};

export default function RootLayout({{ children }}: LayoutProps<"/">) {{
  return (
{body}
  );
}}
"""


HOME = f"""export default function Home() {{
  return <p className="{P}">어서 오세요. 오늘도 9시에 열어요.</p>;
}}
"""
ABOUT = f"""export default function About() {{
  return <p className="{P}">우리구 커피로 1 · 전화 02-123-4567</p>;
}}
"""
LI = "rounded-xl border border-amber-200 bg-white p-4 text-lg"
MENU_SYNC = f"""import Link from "next/link";
import {{ menus }} from "@/data/menus";

export default function MenuPage() {{
  return (
    <ul className="space-y-3">
      {{menus.map((m) => (
        <li key={{m.id}} className="{LI}">
          <Link href={{`/menu/${{m.id}}`}}>
            {{m.name}} {{m.price}}원
          </Link>
        </li>
      ))}}
    </ul>
  );
}}
"""
MENU_ASYNC = f"""import Link from "next/link";
import {{ getMenus }} from "@/data/menus";

export default async function MenuPage() {{
  const list = await getMenus();
  return (
    <ul className="space-y-3">
      {{list.map((m) => (
        <li key={{m.id}} className="{LI}">
          <Link href={{`/menu/${{m.id}}`}}>
            {{m.name}} {{m.price}}원
          </Link>
        </li>
      ))}}
    </ul>
  );
}}
"""


def detail(mode):
    """mode: 'if' (96: an if returns a sentence), 'forgot' (no check), 'notfound' (notFound())."""
    imp = 'import { notFound } from "next/navigation";\n' if mode == "notfound" else ""
    chk = {"if": "  if (!menu) {\n    return <p>없는 메뉴예요</p>;\n  }\n",
           "forgot": "",
           "notfound": "  if (!menu) {\n    notFound();\n  }\n"}[mode]
    return f"""{imp}import {{ menus }} from "@/data/menus";

export default async function MenuDetail({{
  params,
}}: {{
  params: Promise<{{ id: string }}>;
}}) {{
  const {{ id }} = await params;
  const menu = menus.find((m) => m.id === Number(id));
{chk}  return (
    <div className="{LI}">
      <h2 className="text-2xl font-bold text-amber-900">{{menu.name}}</h2>
      <p className="mt-2 text-amber-700">{{menu.price}}원</p>
    </div>
  );
}}
"""


LOADING = """export default function Loading() {
  return <p className="text-lg text-amber-700">메뉴를 불러오는 중이에요…</p>;
}
"""
LOADING_ID = """export default function Loading() {
  return <p className="text-lg text-amber-700">메뉴를 찾는 중이에요…</p>;
}
"""


def error_tsx(use_client=True):
    uc = '"use client";\n\n' if use_client else ""
    return uc + """export default function Error({ retry }: { retry: () => void }) {
  return (
    <div className="rounded-xl bg-red-50 p-4 text-red-700">
      <p className="text-lg font-bold">메뉴를 불러오지 못했어요.</p>
      <button
        className="mt-3 rounded-full bg-red-700 px-5 py-2 text-white"
        onClick={() => retry()}
      >
        다시 시도
      </button>
    </div>
  );
}
"""


NOTFOUND_ID = """import Link from "next/link";

export default function NotFound() {
  return (
    <div className="rounded-xl bg-white p-4">
      <p className="text-lg font-bold text-amber-900">찾는 메뉴가 없어요.</p>
      <Link href="/menu" className="mt-2 inline-block text-amber-700 underline">
        메뉴 목록으로
      </Link>
    </div>
  );
}
"""
NOTFOUND_ROOT = """import Link from "next/link";

export default function NotFound() {
  return (
    <div className="rounded-xl bg-white p-4">
      <p className="text-lg font-bold text-amber-900">없는 주소예요.</p>
      <Link href="/" className="mt-2 inline-block text-amber-700 underline">
        홈으로
      </Link>
    </div>
  );
}
"""
MENU_LAYOUT = """export default function MenuLayout({ children }: LayoutProps<"/menu">) {
  return (
    <section>
      <h2 className="text-2xl font-bold text-amber-900">메뉴판</h2>
      <p className="mb-4 text-amber-700">아메리카노는 샷 추가가 무료예요</p>
      {children}
    </section>
  );
}
"""
ORDER = f"""export default function Order() {{
  return <p className="{P}">주문은 카운터에서 받아요.</p>;
}}
"""


def copy_page(body, nav_menu="메뉴"):
    hd = (f"""<header className="border-b border-amber-200 pb-4">
        <h1 className="{H1}">우리 카페</h1>
        <nav className="{NAV}">
          <Link href="/">홈</Link>
          <Link href="/menu">{nav_menu}</Link>
          <Link href="/about">소개</Link>
        </nav>
      </header>""")
    return hd, body


def copy_home(nav_menu):
    return f"""import Link from "next/link";

export default function Home() {{
  return (
    <div>
      <header className="border-b border-amber-200 pb-4">
        <h1 className="{H1}">우리 카페</h1>
        <nav className="{NAV}">
          <Link href="/">홈</Link>
          <Link href="/menu">{nav_menu}</Link>
          <Link href="/about">소개</Link>
        </nav>
      </header>
      <p className="mt-6 {P}">어서 오세요. 오늘도 9시에 열어요.</p>
    </div>
  );
}}
"""


def copy_about(nav_menu):
    return f"""import Link from "next/link";

export default function About() {{
  return (
    <div>
      <header className="border-b border-amber-200 pb-4">
        <h1 className="{H1}">우리 카페</h1>
        <nav className="{NAV}">
          <Link href="/">홈</Link>
          <Link href="/menu">{nav_menu}</Link>
          <Link href="/about">소개</Link>
        </nav>
      </header>
      <p className="mt-6 {P}">우리구 커피로 1 · 전화 02-123-4567</p>
    </div>
  );
}}
"""


LAYOUT_BARE = f"""import type {{ Metadata }} from "next";
import "./globals.css";

export const metadata: Metadata = {{
  title: "우리 카페",
}};

export default function RootLayout({{ children }}: LayoutProps<"/">) {{
  return (
    <html lang="ko">
      <body className="{BODY}">{{children}}</body>
    </html>
  );
}}
"""


def base(**over):
    f = {"app/layout.tsx": layout(), "app/page.tsx": HOME, "app/about/page.tsx": ABOUT, "app/menu/page.tsx": MENU_SYNC,
         "app/menu/[id]/page.tsx": detail("if"), "data/menus.ts": MENUS}
    for k, v in over.items():
        k = k.replace("__", "/").replace("_ID_", "[id]")
        if v is None:
            f.pop(k, None)
        else:
            f[k] = v
    return f


def files(**kw):
    return base(**{k: v for k, v in kw.items()})


SLOW = {"data/menus.ts": menus_ts(True), "app/menu/page.tsx": MENU_ASYNC}
LOADS = {"app/menu/loading.tsx": LOADING, "app/menu/[id]/loading.tsx": LOADING_ID}


def st(extra=None, drop=(), **kw):
    f = {"app/layout.tsx": layout(), "app/page.tsx": HOME, "app/about/page.tsx": ABOUT, "app/menu/page.tsx": MENU_SYNC,
         "app/menu/[id]/page.tsx": detail("if"), "data/menus.ts": MENUS}
    f.update(extra or {})
    for d in drop:
        f.pop(d, None)
    return f


# name: (files, empty folders, shots); a shot is {url, steps, ...} read by demo.js
STATES = {
    # 96 end shape
    "base": (st(), [], {
        "base_home": {"url": "/"},
        "base_menu": {"url": "/menu"},
        "base_id": {"url": "/menu/1", "indicator": True},
        "base_99": {"url": "/menu/99"},
    }),
    # page.tsx: a folder alone is no address
    "order_empty": (st(), ["app/order"], {"order_404": {"url": "/order"}}),
    "order_page": (st({"app/order/page.tsx": ORDER}), [], {"order_ok": {"url": "/order"}}),
    "order_Page": (st({"app/order/Page.tsx": ORDER}), [], {"order_Page": {"url": "/order"}}),
    # layout.tsx: a header copied into every page
    "copy": (st({"app/layout.tsx": LAYOUT_BARE, "app/page.tsx": copy_home("메뉴"), "app/about/page.tsx": copy_about("메뉴판")}), [], {
        "copy_home": {"url": "/"},
        "copy_about": {"url": "/about"},
    }),
    "search": (st({"app/layout.tsx": layout(search=True)}), [], {
        "search_typed": {"url": "/", "steps": [["type", "input", "라떼"]]},
        "search_moved": {"url": "/", "steps": [["type", "input", "라떼"], ["click", "nav a", 1], ["wait", 1200]]},
    }),
    "nested": (st({"app/menu/layout.tsx": MENU_LAYOUT}), [], {
        "nested_menu": {"url": "/menu"},
        "nested_id": {"url": "/menu/3"},
        "nested_about": {"url": "/about"},
    }),
    "no_html": (st({"app/layout.tsx": layout(html=False)}), [], {"no_html": {"url": "/", "overlay": True}}),
    "no_layout": (st(drop=["app/layout.tsx"]), [], {"no_layout": {"url": "/", "overlay": True}}),
    # loading.tsx
    "slow": (st(SLOW), [], {
        "slow_nav": {"url": "/", "steps": [["click", "nav a", 1], ["wait", 500]], "noidle": True},
        "slow_done": {"url": "/", "steps": [["click", "nav a", 1], ["wait", 3000]]},
        "slow_issue": {"url": "/menu", "overlay": True, "pill": True},
    }),
    "loading": (st({**SLOW, **LOADS}), [], {
        "load_nav": {"url": "/", "steps": [["click", "nav a", 1], ["wait", 500]], "noidle": True},
        "load_first": {"url": "/menu", "early": 700},
        "load_done": {"url": "/menu"},
        "load_id": {"url": "/menu/1"},
    }),
    "Loading": (st({**SLOW, "app/menu/Loading.tsx": LOADING}), [], {"Loading_nav": {"url": "/", "steps": [["click", "nav a", 1], ["wait", 500]], "noidle": True}}),
    "load_noexport": (st({**SLOW, **LOADS, "app/menu/loading.tsx": LOADING.replace("export default function", "function")}), [], {
        "load_noexport": {"url": "/menu", "overlay": True}}),
    # error.tsx
    "err_none": (st({**SLOW, **LOADS, "data/menus.ts": menus_ts(False)}), [], {
        "err_none_dev": {"url": "/menu", "overlay": True},
        "err_none_page": {"url": "/menu", "hide_overlay": True},
    }),
    "err_nouse": (st({**SLOW, **LOADS, "data/menus.ts": menus_ts(False), "app/menu/error.tsx": error_tsx(False)}), [], {
        "err_nouse": {"url": "/menu", "overlay": True}}),
    "err_use": (st({**SLOW, **LOADS, "data/menus.ts": menus_ts(False), "app/menu/error.tsx": error_tsx(True)}), [], {
        "err_use": {"url": "/menu"},
        "err_retry": {"url": "/menu", "steps": [["serveron"], ["click", "button", 0], ["wait", 500]], "noidle": True},
        "err_retry_done": {"url": "/menu", "steps": [["serveron"], ["click", "button", 0], ["wait", 3200]]},
    }),
    # not-found.tsx
    "nf_forgot": (st({**SLOW, **LOADS, "app/menu/error.tsx": error_tsx(True), "app/menu/[id]/page.tsx": detail("forgot")}), [], {
        "nf_forgot": {"url": "/menu/99"}}),
    "nf_call": (st({**SLOW, **LOADS, "app/menu/error.tsx": error_tsx(True), "app/menu/[id]/page.tsx": detail("notfound")}), [], {
        "nf_call": {"url": "/menu/99"}}),
    "nf_custom": (st({**SLOW, **LOADS, "app/menu/error.tsx": error_tsx(True), "app/menu/[id]/page.tsx": detail("notfound"),
                      "app/menu/[id]/not-found.tsx": NOTFOUND_ID}), [], {
        "nf_custom": {"url": "/menu/99"},
        "nf_abc": {"url": "/menu/abc"},
        "nf_nothing": {"url": "/nothing"},
        "final_id": {"url": "/menu/3"},
    }),
    "nf_root": (st({**SLOW, **LOADS, "app/menu/error.tsx": error_tsx(True), "app/menu/[id]/page.tsx": detail("notfound"),
                    "app/menu/[id]/not-found.tsx": NOTFOUND_ID, "app/not-found.tsx": NOTFOUND_ROOT}), [], {
        "nfr_nothing": {"url": "/nothing"},
        "nfr_99": {"url": "/menu/99"},
    }),
}

scen = {}
for name, (fs, dirs, shots) in STATES.items():
    d = os.path.join(OUT, name)
    for f, txt in fs.items():
        os.makedirs(os.path.dirname(os.path.join(d, f)), exist_ok=True)
        with open(os.path.join(d, f), "w") as fh:
            fh.write(txt)
    scen[name] = {"files": sorted(fs), "dirs": dirs, "shots": shots}
with open(os.path.join(OUT, "scenarios.json"), "w") as fh:
    json.dump(scen, fh, ensure_ascii=False, indent=1)
print(len(STATES), "states,", sum(len(v[2]) for v in STATES.values()), "shots")
