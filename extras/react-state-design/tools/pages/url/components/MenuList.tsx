import { useEffect, useState } from "react";
import MenuCard from "./MenuCard";
import type { Menu } from "../data/menu";

function readUrl(name: string, fallback: string) {
  return new URLSearchParams(location.search).get(name) ?? fallback;
}

const categories = ["전체", "커피", "차", "디저트"];
const activeBtn = "rounded-full bg-amber-700 px-4 py-1 font-bold text-white";
const idleBtn = "rounded-full bg-amber-200 px-4 py-1 font-bold text-amber-900";

type MenuListProps = {
  onAdd: (menu: Menu) => void;
};

function MenuList({ onAdd }: MenuListProps) {
  const [menus, setMenus] = useState<Menu[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [keyword, setKeyword] = useState(() => readUrl("q", ""));
  const [category, setCategory] = useState(() => readUrl("cat", "전체"));

  useEffect(() => {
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

  useEffect(() => {
    const params = new URLSearchParams();
    if (keyword) params.set("q", keyword);
    if (category !== "전체") params.set("cat", category);
    const query = params.toString();
    history.replaceState(null, "", query ? "?" + query : "/");
  }, [keyword, category]);

  const shown = menus.filter((m) => {
    const matchName = m.name.includes(keyword.trim());
    const matchCategory = category === "전체" || m.category === category;
    return matchName && matchCategory;
  });

  return (
    <section>
      <input
        className="mx-auto mt-6 block w-full max-w-sm rounded-lg border border-amber-300 bg-white px-4 py-2"
        placeholder="메뉴 찾기"
        value={keyword}
        onChange={(e) => setKeyword(e.target.value)}
      />
      <div className="mt-4 flex justify-center gap-2">
        {categories.map((c) => (
          <button key={c} className={category === c ? activeBtn : idleBtn} onClick={() => setCategory(c)}>
            {c}
          </button>
        ))}
      </div>
      {loading && <p className="mt-6 text-center text-lg text-amber-700">메뉴를 불러오는 중이에요…</p>}
      {error && <p className="mx-auto mt-6 max-w-sm rounded-xl bg-red-50 p-4 text-center font-bold text-red-700">{error}</p>}
      {!loading && !error && shown.length === 0 && <p className="mt-4 text-center text-amber-700">찾는 메뉴가 없어요</p>}
      {shown.map((m) => (
        <MenuCard key={m.id} name={m.name} price={m.price} soldOut={m.soldOut} onAdd={() => onAdd(m)} />
      ))}
    </section>
  );
}

export default MenuList;
