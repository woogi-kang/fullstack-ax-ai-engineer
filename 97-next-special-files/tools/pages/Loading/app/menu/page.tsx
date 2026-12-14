import Link from "next/link";
import { getMenus } from "@/data/menus";

export default async function MenuPage() {
  const list = await getMenus();
  return (
    <ul className="space-y-3">
      {list.map((m) => (
        <li key={m.id} className="rounded-xl border border-amber-200 bg-white p-4 text-lg">
          <Link href={`/menu/${m.id}`}>
            {m.name} {m.price}원
          </Link>
        </li>
      ))}
    </ul>
  );
}
