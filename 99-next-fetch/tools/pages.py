"""Writes every next-cafe state the deck (99) shows into tools/pages/NAME/ as the files the student types, with their
paths inside the project (app/..., components/..., data/...). tools/demo.js copies each state over a fresh copy of the
project 95 made (`npx create-next-app@latest next-cafe`, recommended defaults: TypeScript, ESLint, Tailwind CSS, App
Router, Cache Components), saves the files through Prettier, runs tsc, serves ~/cafe-server/api/menus.json (92) on port
8000, opens the pages in Chromium and keeps what the student sees.

Start (end of 96, 97, 98): app/menu/page.tsx is an async Server Component that gets the menus from 97's getMenus()
(data/menus.ts, a two-second stand-in for a server) and draws 98's MenuCard (Server Component) with its QtyButton
(Client Component). 97's app/menu/loading.tsx, error.tsx and app/menu/[id]/loading.tsx, not-found.tsx are there.
99 replaces the stand-in with a real fetch from the Python server 92 made."""
import json, os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "pages")
shutil.rmtree(OUT, ignore_errors=True)
S = {}

MAIN = "min-h-screen bg-amber-50 p-10"
H1 = "text-center text-4xl font-bold text-amber-900"
CARD = "mx-auto mt-6 max-w-sm rounded-2xl border border-amber-200 bg-white p-6 shadow-md"
H2 = "text-2xl font-bold text-amber-900"
PRICE = "mt-2 text-lg text-amber-700"
SOLD = "mt-4 font-bold text-gray-400"
LOAD = "mt-10 text-center text-lg text-amber-700"
ERRBOX = "mx-auto mt-10 max-w-sm rounded-xl bg-red-50 p-6 text-center"
RETRY = "mt-3 rounded-full bg-red-700 px-5 py-2 font-bold text-white"
URL = "http://localhost:8000/api/menus.json"

LAYOUT = """import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "우리 카페",
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="ko">
      <body>{children}</body>
    </html>
  );
}
"""
HOME = """import Link from "next/link";

export default function Home() {
  return (
    <main className="%s">
      <h1 className="%s">우리 카페</h1>
      <Link href="/menu">메뉴 보기</Link>
    </main>
  );
}
""" % (MAIN, H1)

CARD_TSX = f"""import QtyButton from "./QtyButton";

type MenuCardProps = {{
  name: string;
  price: number;
  soldOut: boolean;
}};

export default function MenuCard({{ name, price, soldOut }}: MenuCardProps) {{
  return (
    <div className="{CARD}">
      <h2 className="{H2}">{{name}}</h2>
      <p className="{PRICE}">{{price}}원</p>
      {{soldOut ? (
        <p className="{SOLD}">오늘은 품절이에요</p>
      ) : (
        <QtyButton price={{price}} />
      )}}
    </div>
  );
}}
"""
QTY_TSX = """"use client";

import { useState } from "react";

export default function QtyButton({ price }: { price: number }) {
  const [qty, setQty] = useState(0);

  return (
    <div className="mt-4 flex items-center gap-3">
      <button className="rounded-lg bg-amber-700 px-4 py-2 font-bold text-white" onClick={() => setQty(Math.max(0, qty - 1))}>
        −
      </button>
      <span className="text-lg font-bold">{qty}잔</span>
      <button className="rounded-lg bg-amber-700 px-4 py-2 font-bold text-white" onClick={() => setQty(qty + 1)}>
        +
      </button>
      <span className="ml-auto text-amber-700">{qty * price}원</span>
    </div>
  );
}
"""
TYPE = """export type Menu = {
  id: number;
  name: string;
  price: number;
  soldOut: boolean;
};
"""
MENUS_97 = TYPE + """
const serverOn = true;

const menus: Menu[] = [
  { id: 1, name: "아메리카노", price: 4500, soldOut: false },
  { id: 2, name: "라떼", price: 5000, soldOut: true },
  { id: 3, name: "모카", price: 5500, soldOut: false },
  { id: 4, name: "녹차", price: 4800, soldOut: false },
];

export function getMenus(): Promise<Menu[]> {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (serverOn) {
        resolve(menus);
      } else {
        reject(new Error("메뉴 서버가 꺼져 있어요"));
      }
    }, 2000);
  });
}
"""
LOADING = f"""export default function Loading() {{
  return <p className="{LOAD}">메뉴를 불러오는 중이에요…</p>;
}}
"""
ERROR = f""""use client";

export default function MenuError({{ error, retry }}: {{ error: unknown; retry: () => void }}) {{
  console.error(error);

  return (
    <div className="{ERRBOX}">
      <p className="font-bold text-red-700">메뉴를 불러오지 못했어요.</p>
      <button className="{RETRY}" onClick={{() => retry()}}>
        다시 시도
      </button>
    </div>
  );
}}
"""
NOTFOUND = f"""import Link from "next/link";

export default function NotFound() {{
  return (
    <div className="{ERRBOX}">
      <p className="font-bold text-red-700">찾는 메뉴가 없어요.</p>
      <Link className="mt-3 inline-block text-amber-800 underline" href="/menu">
        메뉴 목록으로
      </Link>
    </div>
  );
}}
"""


def page(body_top, fname="MenuPage", imports='import MenuCard from "@/components/MenuCard";\nimport type { Menu } from "@/data/menus";\n', is_async=True):
    a = "async " if is_async else ""
    return f"""{imports}
export default {a}function {fname}() {{
{body_top}
  return (
    <main className="{MAIN}">
      <h1 className="{H1}">우리 카페 메뉴</h1>
      {{menus.map((m) => (
        <MenuCard key={{m.id}} name={{m.name}} price={{m.price}} soldOut={{m.soldOut}} />
      ))}}
    </main>
  );
}}
"""


FETCH = f"""  const res = await fetch("{URL}");
  const menus: Menu[] = await res.json();
"""
FETCH_OK = f"""  const res = await fetch("{URL}");
  if (!res.ok) {{
    throw new Error(`메뉴 서버 응답 오류: ${{res.status}}`);
  }}
  const menus: Menu[] = await res.json();
"""

BASE = {"app/layout.tsx": LAYOUT, "app/page.tsx": HOME, "components/MenuCard.tsx": CARD_TSX, "components/QtyButton.tsx": QTY_TSX,
        "app/menu/loading.tsx": LOADING, "app/menu/error.tsx": ERROR}


def st(name, files, drop=()):
    f = dict(BASE)
    f.update(files)
    for d in drop:
        f.pop(d, None)
    S[name] = f


# 97 + 98 end: the stand-in getMenus
st("s97", {"data/menus.ts": MENUS_97,
           "app/menu/page.tsx": page("  const menus = await getMenus();\n", imports='import MenuCard from "@/components/MenuCard";\nimport { getMenus } from "@/data/menus";\n')})

# Part 1: the 93 way copied into Next (a Client Component, useEffect, three states, try/catch/finally)
OLD_LIST = f""""use client";

import {{ useEffect, useState }} from "react";
import MenuCard from "./MenuCard";
import type {{ Menu }} from "@/data/menus";

export default function MenuList() {{
  const [menus, setMenus] = useState<Menu[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {{
    async function loadMenus() {{
      try {{
        const res = await fetch("{URL}");
        if (!res.ok) {{
          throw new Error(`서버 응답 오류: ${{res.status}}`);
        }}
        const data = await res.json();
        setMenus(data);
      }} catch (err) {{
        console.error(err);
        setError("메뉴를 불러오지 못했어요");
      }} finally {{
        setLoading(false);
      }}
    }}

    loadMenus();
  }}, []);

  return (
    <section>
      {{loading && <p className="{LOAD}">메뉴를 불러오는 중이에요…</p>}}
      {{error && <p className="mx-auto mt-6 max-w-sm rounded-xl bg-red-50 p-4 text-center font-bold text-red-700">{{error}}</p>}}
      {{menus.map((m) => (
        <MenuCard key={{m.id}} name={{m.name}} price={{m.price}} soldOut={{m.soldOut}} />
      ))}}
    </section>
  );
}}
"""
OLD_PAGE = f"""import MenuList from "@/components/MenuList";

export default function MenuPage() {{
  return (
    <main className="{MAIN}">
      <h1 className="{H1}">우리 카페 메뉴</h1>
      <MenuList />
    </main>
  );
}}
"""
st("old", {"data/menus.ts": TYPE, "components/MenuList.tsx": OLD_LIST, "app/menu/page.tsx": OLD_PAGE})
st("old_rel", {"data/menus.ts": TYPE, "components/MenuList.tsx": OLD_LIST.replace(URL, "/api/menus.json"), "app/menu/page.tsx": OLD_PAGE})

# Part 2: the smallest server fetch, first without 97's loading.tsx and error.tsx, then with them
st("min", {"data/menus.ts": TYPE, "app/menu/page.tsx": page(FETCH)}, drop=("app/menu/loading.tsx", "app/menu/error.tsx"))
st("min_load", {"data/menus.ts": TYPE, "app/menu/page.tsx": page(FETCH)})
st("log", {"data/menus.ts": TYPE, "app/menu/page.tsx": page(FETCH + '  console.log("메뉴", menus.length, "개를 받았어요");\n')})

# Part 3: Suspense around one part; res.ok; the final page
LIST_SRV = f"""import MenuCard from "./MenuCard";
import type {{ Menu }} from "@/data/menus";

export default async function MenuList() {{
{FETCH}
  return (
    <section>
      {{menus.map((m) => (
        <MenuCard key={{m.id}} name={{m.name}} price={{m.price}} soldOut={{m.soldOut}} />
      ))}}
    </section>
  );
}}
"""
SUSP_PAGE = f"""import {{ Suspense }} from "react";
import MenuList from "@/components/MenuList";

export default function MenuPage() {{
  return (
    <main className="{MAIN}">
      <h1 className="{H1}">우리 카페 메뉴</h1>
      <Suspense fallback={{<p className="{LOAD}">메뉴를 불러오는 중이에요…</p>}}>
        <MenuList />
      </Suspense>
    </main>
  );
}}
"""
st("susp", {"data/menus.ts": TYPE, "components/MenuList.tsx": LIST_SRV, "app/menu/page.tsx": SUSP_PAGE}, drop=("app/menu/loading.tsx",))
st("final", {"data/menus.ts": TYPE, "app/menu/page.tsx": page(FETCH_OK)})
st("final404", {"data/menus.ts": TYPE, "app/menu/page.tsx": page(FETCH_OK.replace("menus.json", "menu.json"))})
st("noerr404", {"data/menus.ts": TYPE, "app/menu/page.tsx": page(FETCH.replace("menus.json", "menu.json"))})

# Part 5: traps
st("e_rel", {"data/menus.ts": TYPE, "app/menu/page.tsx": page(FETCH.replace(URL, "/api/menus.json"))}, drop=("app/menu/error.tsx",))
st("e_noawait", {"data/menus.ts": TYPE, "app/menu/page.tsx": page(FETCH.replace("= await res.json()", "= res.json()"))}, drop=("app/menu/error.tsx",))
st("e_async_client", {"data/menus.ts": TYPE, "app/menu/page.tsx": '"use client";\n\n' + page(FETCH)}, drop=("app/menu/error.tsx",))

# Part 6: one fetch for two pages (97's getMenus made real), the detail page, search on the client, a Route Handler
MENUS_REAL = TYPE + f"""
export async function getMenus(): Promise<Menu[]> {{
  const res = await fetch("{URL}");
  if (!res.ok) {{
    throw new Error(`메뉴 서버 응답 오류: ${{res.status}}`);
  }}
  return res.json();
}}
"""
DETAIL = f"""import {{ notFound }} from "next/navigation";
import {{ getMenus }} from "@/data/menus";

export default async function MenuDetail({{ params }}: {{ params: Promise<{{ id: string }}> }}) {{
  const {{ id }} = await params;
  const menus = await getMenus();
  const menu = menus.find((m) => m.id === Number(id));

  if (!menu) {{
    notFound();
  }}

  return (
    <main className="{MAIN}">
      <h1 className="{H1}">{{menu.name}}</h1>
      <p className="mt-4 text-center text-2xl text-amber-700">{{menu.price}}원</p>
    </main>
  );
}}
"""
LIST_PAGE_REAL = page("  const menus = await getMenus();\n", imports='import MenuCard from "@/components/MenuCard";\nimport { getMenus } from "@/data/menus";\n')
DETAIL_FILES = {"app/menu/[id]/page.tsx": DETAIL, "app/menu/[id]/loading.tsx": LOADING, "app/menu/[id]/not-found.tsx": NOTFOUND}
st("real", {"data/menus.ts": MENUS_REAL, "app/menu/page.tsx": LIST_PAGE_REAL, **DETAIL_FILES})

SEARCH = f""""use client";

import {{ useState }} from "react";
import MenuCard from "./MenuCard";
import type {{ Menu }} from "@/data/menus";

export default function MenuSearch({{ menus }}: {{ menus: Menu[] }}) {{
  const [keyword, setKeyword] = useState("");
  const shown = menus.filter((m) => m.name.includes(keyword.trim()));

  return (
    <section>
      <input
        className="mx-auto mt-6 block w-full max-w-sm rounded-lg border border-amber-300 bg-white px-4 py-2"
        placeholder="메뉴 찾기"
        value={{keyword}}
        onChange={{(e) => setKeyword(e.target.value)}}
      />
      {{shown.map((m) => (
        <MenuCard key={{m.id}} name={{m.name}} price={{m.price}} soldOut={{m.soldOut}} />
      ))}}
    </section>
  );
}}
"""
SEARCH_PAGE = f"""import MenuSearch from "@/components/MenuSearch";
import {{ getMenus }} from "@/data/menus";

export default async function MenuPage() {{
  const menus = await getMenus();

  return (
    <main className="{MAIN}">
      <h1 className="{H1}">우리 카페 메뉴</h1>
      <MenuSearch menus={{menus}} />
    </main>
  );
}}
"""
st("search", {"data/menus.ts": MENUS_REAL, "app/menu/page.tsx": SEARCH_PAGE, "components/MenuSearch.tsx": SEARCH, **DETAIL_FILES})

ROUTE = """import { getMenus } from "@/data/menus";

export async function GET() {
  const menus = await getMenus();
  return Response.json(menus.filter((m) => !m.soldOut));
}
"""
KIOSK = """"use client";

import { useEffect, useState } from "react";
import type { Menu } from "@/data/menus";

export default function KioskBoard() {
  const [menus, setMenus] = useState<Menu[]>([]);

  useEffect(() => {
    async function load() {
      const res = await fetch("/api/menus");
      setMenus(await res.json());
    }

    load();
  }, []);

  return (
    <ul className="mt-6 space-y-2 text-center text-2xl text-amber-900">
      {menus.map((m) => (
        <li key={m.id}>
          {m.name} {m.price}원
        </li>
      ))}
    </ul>
  );
}
"""
KIOSK_PAGE = f"""import KioskBoard from "@/components/KioskBoard";

export default function KioskPage() {{
  return (
    <main className="{MAIN}">
      <h1 className="{H1}">지금 주문할 수 있어요</h1>
      <KioskBoard />
    </main>
  );
}}
"""
st("route", {"data/menus.ts": MENUS_REAL, "app/menu/page.tsx": LIST_PAGE_REAL, **DETAIL_FILES, "app/api/menus/route.ts": ROUTE,
             "components/KioskBoard.tsx": KIOSK, "app/kiosk/page.tsx": KIOSK_PAGE})

# what each shot does: state, url, server mode (on, off, slow, slow-then-on), extra steps
SC = {
    "s97":      {"s97": {"url": "/menu", "wait": 3500}},
    "old":      {"old": {"url": "/menu", "wait": 3000, "source": True}},
    "old_rel":  {"old_rel": {"url": "/menu", "wait": 3000}},
    "min":      {"min": {"url": "/menu", "wait": 3000, "source": True, "py": True}, "min_issue": {"url": "/menu", "wait": 3000, "issue": True}},
    "min_load": {"min_load": {"url": "/menu", "wait": 3000, "py": True}, "min_load_slow": {"url": "/menu", "server": "slow", "times": [1000, 4200]}},
    "log":      {"log": {"url": "/menu", "wait": 3000, "py": True}},
    "susp":     {"susp_slow": {"url": "/menu", "server": "slow", "times": [1000, 4200]}},
    "final":    {"final": {"url": "/menu", "wait": 3000}, "final_off": {"url": "/menu", "server": "off", "wait": 3000, "retry": True},
                 "final_price": {"url": "/menu", "wait": 3000, "price": 4300}},
    "final404": {"final404": {"url": "/menu", "wait": 3000, "py": True}},
    "noerr404": {"noerr404": {"url": "/menu", "wait": 3000, "issue": True}},
    "e_rel":    {"e_rel": {"url": "/menu", "wait": 3000, "issue": True}},
    "e_noawait": {"e_noawait": {"url": "/menu", "wait": 3000, "issue": True}},
    "e_async_client": {"e_async_client": {"url": "/menu", "wait": 4000, "issue": True}},
    "real":     {"real_3": {"url": "/menu/3", "wait": 3000}, "real_9": {"url": "/menu/9", "wait": 3000}},
    "search":   {"search": {"url": "/menu", "wait": 3000, "type": "라"}},
    "route":    {"route_api": {"url": "/api/menus", "wait": 1500}, "route_kiosk": {"url": "/kiosk", "wait": 3000, "net": True}},
}
for name, files in S.items():
    for path, body in files.items():
        full = os.path.join(OUT, name, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        open(full, "w").write(body)
json.dump(SC, open(os.path.join(OUT, "scenarios.json"), "w"), ensure_ascii=False, indent=1)
print(len(S), "states")
