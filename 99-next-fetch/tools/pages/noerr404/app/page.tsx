import Link from "next/link";

export default function Home() {
  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <h1 className="text-center text-4xl font-bold text-amber-900">우리 카페</h1>
      <Link href="/menu">메뉴 보기</Link>
    </main>
  );
}
