import { useState } from "react";
import type { Menu } from "./data/menu";

const start: Menu[] = [{id: 1, name: "아메리카노", price: 4500, soldOut: false}, {id: 2, name: "라떼", price: 5000, soldOut: true}, {id: 3, name: "모카", price: 5500, soldOut: false}];

function App() {
  const [menus, setMenus] = useState<Menu[]>(start);

  function addNew() {
    const strawberry = { id: 5, name: "딸기라떼", price: 5800, soldOut: false };
    setMenus([strawberry, ...menus]);
  }

  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <div className="text-center">
        <button className="rounded-full bg-green-700 px-5 py-2 font-bold text-white" onClick={addNew}>
          새 메뉴를 맨 앞에
        </button>
      </div>
      {menus.map((m) => (
        <div key={m.id} className="mx-auto mt-4 flex max-w-sm items-center justify-between gap-4 rounded-2xl border border-amber-200 bg-white p-4">
          <h2 className="text-xl font-bold text-amber-900">{m.name}</h2>
          <input className="w-40 rounded-lg border border-amber-300 px-3 py-1" placeholder="메모" />
        </div>
      ))}
    </main>
  );
}

export default App;
