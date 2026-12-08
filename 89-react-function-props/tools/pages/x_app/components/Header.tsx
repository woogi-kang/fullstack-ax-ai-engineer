type HeaderProps = {
  count: number;
};

function Header({ count }: HeaderProps) {
  return (
    <header>
      <h1 className="text-center text-4xl font-bold text-amber-900">우리 카페 메뉴</h1>
      <p className="mx-auto mt-6 max-w-sm rounded-xl bg-amber-900 p-4 text-center text-lg font-bold text-white">장바구니 {count}잔</p>
    </header>
  );
}

export default Header;
