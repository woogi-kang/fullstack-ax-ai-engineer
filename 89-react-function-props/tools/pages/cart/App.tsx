import { useState } from "react";
import MenuCard from "./components/MenuCard";
import { menus, type Menu } from "./data/menu";

function App() {
  const [cart, setCart] = useState<Menu[]>([]);

  function handleAdd(id: number) {
    const menu = menus.find((m) => m.id === id);
    if (menu) {
      setCart([...cart, menu]);
    }
  }

  const total = cart.reduce((sum, m) => sum + m.price, 0);

  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <h1 className="text-center text-4xl font-bold text-amber-900">우리 카페 메뉴</h1>
      <p className="mx-auto mt-6 max-w-sm rounded-xl bg-amber-900 p-4 text-center text-lg font-bold text-white">
        장바구니 {cart.length}잔 · {total}원
      </p>
      {menus.map((m) => (
        <MenuCard key={m.id} id={m.id} name={m.name} price={m.price} soldOut={m.soldOut} onAdd={handleAdd} />
      ))}
    </main>
  );
}

export default App;
