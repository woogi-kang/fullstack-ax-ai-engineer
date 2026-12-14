import Link from "next/link";

export default function NotFound() {
  return (
    <div className="mx-auto mt-10 max-w-sm rounded-xl bg-red-50 p-6 text-center">
      <p className="font-bold text-red-700">찾는 메뉴가 없어요.</p>
      <Link className="mt-3 inline-block text-amber-800 underline" href="/menu">
        메뉴 목록으로
      </Link>
    </div>
  );
}
