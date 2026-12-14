"use client";

import { useState } from "react";
import MenuCard from "./MenuCard";
import type { Menu } from "@/data/menus";

export default function MenuSearch({ menus }: { menus: Menu[] }) {
  const [keyword, setKeyword] = useState("");
  const shown = menus.filter((m) => m.name.includes(keyword.trim()));

  return (
    <section>
      <input
        className="mx-auto mt-6 block w-full max-w-sm rounded-lg border border-amber-300 bg-white px-4 py-2"
        placeholder="메뉴 찾기"
        value={keyword}
        onChange={(e) => setKeyword(e.target.value)}
      />
      {shown.map((m) => (
        <MenuCard key={m.id} name={m.name} price={m.price} soldOut={m.soldOut} />
      ))}
    </section>
  );
}
