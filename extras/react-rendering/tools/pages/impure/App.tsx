import MenuCard from "./components/MenuCard";
import { menus } from "./data/menu";

function App() {
  return (
    <main className="min-h-screen bg-amber-50 p-10">
      {menus.map((m) => (
        <MenuCard key={m.id} name={m.name} price={m.price} soldOut={m.soldOut} onAdd={() => {}} />
      ))}
    </main>
  );
}

export default App;
