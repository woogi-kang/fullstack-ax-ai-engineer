import { useEffect, useState } from "react";
import Header from "./components/Header";
import MenuList from "./components/MenuList";
import Cart, { type CartItem } from "./components/Cart";
import Footer from "./components/Footer";
import type { Menu } from "./data/menu";

function App() {
  const [cart, setCart] = useState<CartItem[]>(() => {
    const saved = localStorage.getItem("cart");
    return saved ? JSON.parse(saved) : [];
  });
  const [favs, setFavs] = useState<number[]>(() => {
    const saved = localStorage.getItem("favs");
    return saved ? JSON.parse(saved) : [];
  });

  useEffect(() => {
    localStorage.setItem("cart", JSON.stringify(cart));
  }, [cart]);

  useEffect(() => {
    localStorage.setItem("favs", JSON.stringify(favs));
  }, [favs]);

  function handleAdd(menu: Menu) {
    const inCart = cart.find((c) => c.id === menu.id);
    if (inCart) {
      setCart(cart.map((c) => (c.id === menu.id ? { ...c, qty: c.qty + 1 } : c)));
    } else {
      setCart([...cart, { id: menu.id, name: menu.name, price: menu.price, qty: 1 }]);
    }
  }

  function handleRemove(id: number) {
    setCart(cart.filter((c) => c.id !== id));
  }

  function handleClear() {
    setCart([]);
  }

  function toggleFav(id: number) {
    setFavs(favs.includes(id) ? favs.filter((f) => f !== id) : [...favs, id]);
  }

  const count = cart.reduce((sum, c) => sum + c.qty, 0);

  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <Header count={count} favCount={favs.length} />
      <MenuList onAdd={handleAdd} favs={favs} onFav={toggleFav} />
      <Cart items={cart} onRemove={handleRemove} onClear={handleClear} />
      <Footer />
    </main>
  );
}

export default App;
