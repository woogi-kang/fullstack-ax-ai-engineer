import Link from "next/link";

export default function NotFound() {
  return (
    <div className="rounded-xl bg-white p-4">
      <p className="text-lg font-bold text-amber-900">찾는 메뉴가 없어요.</p>
      <Link href="/menu" className="mt-2 inline-block text-amber-700 underline">
        메뉴 목록으로
      </Link>
    </div>
  );
}
