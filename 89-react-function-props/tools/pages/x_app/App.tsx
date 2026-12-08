import { useState } from "react";
import Header from "./components/Header";
import SearchBox from "./components/SearchBox";
import MenuCard from "./components/MenuCard";
import Cart, { type CartItem } from "./components/Cart";
import { menus } from "./data/menu";

function App() {
  const [cart, setCart] = useState<CartItem[]>([]);
  const [keyword, setKeyword] = useState("");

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

  const shown = menus.filter((m) => m.name.includes(keyword));
  const count = cart.reduce((sum, c) => sum + c.qty, 0);

  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <Header count={count} />
      <SearchBox keyword={keyword} onSearch={setKeyword} />
      {shown.map((m) => (
        <MenuCard key={m.id} id={m.id} name={m.name} price={m.price} soldOut={m.soldOut} onAdd={handleAdd} />
      ))}
      <Cart items={cart} onRemove={handleRemove} onClear={handleClear} />
    </main>
  );
}

export default App;
