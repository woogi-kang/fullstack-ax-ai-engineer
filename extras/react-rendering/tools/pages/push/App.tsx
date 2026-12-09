import { useState } from "react";

function App() {
  const [cart, setCart] = useState<string[]>([]);
  console.log("App 렌더", cart.length);

  function addLatte() {
    cart.push("라떼");
    setCart(cart);
    console.log("담았어요", cart.length);
  }

  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <p className="mt-6 text-center text-2xl text-amber-900">장바구니 {cart.length}잔</p>
      <div className="mt-4 text-center">
        <button className="rounded-full bg-green-700 px-5 py-2 font-bold text-white" onClick={addLatte}>
          라떼 담기
        </button>
      </div>
    </main>
  );
}

export default App;
