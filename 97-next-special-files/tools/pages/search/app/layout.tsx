import type { Metadata } from "next";
import Link from "next/link";
import "./globals.css";

export const metadata: Metadata = {
  title: "우리 카페",
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="ko">
      <body className="min-h-screen bg-amber-50 p-8">
        <header className="border-b border-amber-200 pb-4">
          <h1 className="text-3xl font-bold text-amber-900">우리 카페</h1>
          <nav className="mt-3 flex gap-6 text-lg text-amber-800">
            <Link href="/">홈</Link>
            <Link href="/menu">메뉴</Link>
            <Link href="/about">소개</Link>
          </nav>
          <input className="mt-3 rounded-lg border border-amber-300 bg-white px-3 py-1" placeholder="메뉴 검색" />
        </header>
        <main className="mt-6">{children}</main>
      </body>
    </html>
  );
}
