import { notFound } from "next/navigation";
import { getMenus } from "@/data/menus";

export default async function MenuDetail({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const menus = await getMenus();
  const menu = menus.find((m) => m.id === Number(id));

  if (!menu) {
    notFound();
  }

  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <h1 className="text-center text-4xl font-bold text-amber-900">{menu.name}</h1>
      <p className="mt-4 text-center text-2xl text-amber-700">{menu.price}원</p>
    </main>
  );
}
