import { useState } from "react";

function App() {
  const [count, setCount] = useState(0);
  console.log("App 렌더", count);

  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <h1 className="text-center text-4xl font-bold text-amber-900">우리 카페</h1>
      <p className="mt-6 text-center text-2xl text-amber-900">아메리카노 {count}잔</p>
      <div className="mt-4 text-center">
        <button className="rounded-full bg-green-700 px-5 py-2 font-bold text-white" onClick={() => setCount(count + 1)}>
          한 잔 더
        </button>
      </div>
    </main>
  );
}

export default App;
