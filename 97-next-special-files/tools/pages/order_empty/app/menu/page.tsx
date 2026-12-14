import Link from "next/link";
import { menus } from "@/data/menus";

export default function MenuPage() {
  return (
    <ul className="space-y-3">
      {menus.map((m) => (
        <li key={m.id} className="rounded-xl border border-amber-200 bg-white p-4 text-lg">
          <Link href={`/menu/${m.id}`}>
            {m.name} {m.price}원
          </Link>
        </li>
      ))}
    </ul>
  );
}
