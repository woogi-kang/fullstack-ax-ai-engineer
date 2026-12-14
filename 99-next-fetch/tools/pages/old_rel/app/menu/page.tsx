import MenuList from "@/components/MenuList";

export default function MenuPage() {
  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <h1 className="text-center text-4xl font-bold text-amber-900">우리 카페 메뉴</h1>
      <MenuList />
    </main>
  );
}
