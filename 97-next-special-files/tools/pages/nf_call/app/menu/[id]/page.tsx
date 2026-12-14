import { notFound } from "next/navigation";
import { menus } from "@/data/menus";

export default async function MenuDetail({
  params,
}: {
  params: Promise<{ id: string }>;
}) {
  const { id } = await params;
  const menu = menus.find((m) => m.id === Number(id));
  if (!menu) {
    notFound();
  }
  return (
    <div className="rounded-xl border border-amber-200 bg-white p-4 text-lg">
      <h2 className="text-2xl font-bold text-amber-900">{menu.name}</h2>
      <p className="mt-2 text-amber-700">{menu.price}원</p>
    </div>
  );
}
