import Link from "next/link";

export default function Home() {
  return (
    <div>
      <header className="border-b border-amber-200 pb-4">
        <h1 className="text-3xl font-bold text-amber-900">우리 카페</h1>
        <nav className="mt-3 flex gap-6 text-lg text-amber-800">
          <Link href="/">홈</Link>
          <Link href="/menu">메뉴</Link>
          <Link href="/about">소개</Link>
        </nav>
      </header>
      <p className="mt-6 text-lg text-amber-900">어서 오세요. 오늘도 9시에 열어요.</p>
    </div>
  );
}
