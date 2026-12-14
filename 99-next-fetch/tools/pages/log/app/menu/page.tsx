import MenuCard from "@/components/MenuCard";
import type { Menu } from "@/data/menus";

export default async function MenuPage() {
  const res = await fetch("http://localhost:8000/api/menus.json");
  const menus: Menu[] = await res.json();
  console.log("메뉴", menus.length, "개를 받았어요");

  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <h1 className="text-center text-4xl font-bold text-amber-900">우리 카페 메뉴</h1>
      {menus.map((m) => (
        <MenuCard key={m.id} name={m.name} price={m.price} soldOut={m.soldOut} />
      ))}
    </main>
  );
}
