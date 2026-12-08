import { useState } from "react";
import MenuCard from "./components/MenuCard";
import Cart, { type CartItem } from "./components/Cart";
import { menus } from "./data/menu";

function App() {
  const [cart, setCart] = useState<CartItem[]>([]);

  function handleAdd(id: number) {
    const inCart = cart.find((c) => c.id === id);
    if (inCart) {
      setCart(cart.map((c) => (c.id === id ? { ...c, qty: c.qty + 1 } : c)));
      return;
    }
    const menu = menus.find((m) => m.id === id);
    if (menu) {
      setCart([...cart, { id: menu.id, name: menu.name, price: menu.price, qty: 1 }]);
    }
  }

  function handleRemove(id: number) {
    setCart(cart.filter((c) => c.id !== id));
  }

  function handleClear() {
    setCart([]);
  }

  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <h1 className="text-center text-4xl font-bold text-amber-900">우리 카페 메뉴</h1>
      {menus.map((m) => (
        <MenuCard key={m.id} id={m.id} name={m.name} price={m.price} soldOut={m.soldOut} onAdd={handleAdd} />
      ))}
      <Cart items={cart} onRemove={handleRemove} onClear={handleClear} />
    </main>
  );
}

export default App;
