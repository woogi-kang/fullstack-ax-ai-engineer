import Link from "next/link";

export default function NotFound() {
  return (
    <div className="rounded-xl bg-white p-4">
      <p className="text-lg font-bold text-amber-900">없는 주소예요.</p>
      <Link href="/" className="mt-2 inline-block text-amber-700 underline">
        홈으로
      </Link>
    </div>
  );
}
