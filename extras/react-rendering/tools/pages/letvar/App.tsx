import { useState } from "react";

function App() {
  const [count, setCount] = useState(0);
  let clicks = 0;
  console.log("App 렌더", "count:", count, "clicks:", clicks);

  function addClick() {
    clicks = clicks + 1;
    console.log("clicks를 올렸어요", clicks);
  }

  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <p className="mt-6 text-center text-2xl text-amber-900">state count: {count}</p>
      <p className="mt-6 text-center text-2xl text-amber-900">let clicks: {clicks}</p>
      <div className="mt-4 flex justify-center gap-3">
        <button className="rounded-full bg-gray-600 px-5 py-2 font-bold text-white" onClick={addClick}>
          clicks + 1
        </button>
        <button className="rounded-full bg-green-700 px-5 py-2 font-bold text-white" onClick={() => setCount(count + 1)}>
          count + 1
        </button>
      </div>
    </main>
  );
}

export default App;
