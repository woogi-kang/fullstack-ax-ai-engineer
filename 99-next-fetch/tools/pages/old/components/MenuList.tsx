"use client";

import { useEffect, useState } from "react";
import MenuCard from "./MenuCard";
import type { Menu } from "@/data/menus";

export default function MenuList() {
  const [menus, setMenus] = useState<Menu[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    async function loadMenus() {
      try {
        const res = await fetch("http://localhost:8000/api/menus.json");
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

  return (
    <section>
      {loading && <p className="mt-10 text-center text-lg text-amber-700">메뉴를 불러오는 중이에요…</p>}
      {error && <p className="mx-auto mt-6 max-w-sm rounded-xl bg-red-50 p-4 text-center font-bold text-red-700">{error}</p>}
      {menus.map((m) => (
        <MenuCard key={m.id} name={m.name} price={m.price} soldOut={m.soldOut} />
      ))}
    </section>
  );
}
