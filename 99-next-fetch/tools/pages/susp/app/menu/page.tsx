import { Suspense } from "react";
import MenuList from "@/components/MenuList";

export default function MenuPage() {
  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <h1 className="text-center text-4xl font-bold text-amber-900">우리 카페 메뉴</h1>
      <Suspense fallback={<p className="mt-10 text-center text-lg text-amber-700">메뉴를 불러오는 중이에요…</p>}>
        <MenuList />
      </Suspense>
    </main>
  );
}
