import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "우리 카페",
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="ko">
      <body>{children}</body>
    </html>
  );
}
