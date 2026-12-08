import { useState } from "react";
import MenuCard from "./components/MenuCard";
import { menus } from "./data/menu";

function App() {
  const [count, setCount] = useState(0);

  function handleAdd() {
    console.log("담기를 눌렀어요");
    setCount(count + 1);
  }

  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <h1 className="text-center text-4xl font-bold text-amber-900">우리 카페 메뉴</h1>
      <p className="mx-auto mt-6 max-w-sm rounded-xl bg-amber-900 p-4 text-center text-lg font-bold text-white">장바구니 {count}잔</p>
      {menus.map((m) => (
        <MenuCard key={m.id} name={m.name} price={m.price} soldOut={m.soldOut} onAdd={handleAdd} />
      ))}
    </main>
  );
}

export default App;
