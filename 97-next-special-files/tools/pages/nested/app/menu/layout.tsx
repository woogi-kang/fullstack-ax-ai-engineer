export default function MenuLayout({ children }: LayoutProps<"/menu">) {
  return (
    <section>
      <h2 className="text-2xl font-bold text-amber-900">메뉴판</h2>
      <p className="mb-4 text-amber-700">아메리카노는 샷 추가가 무료예요</p>
      {children}
    </section>
  );
}
