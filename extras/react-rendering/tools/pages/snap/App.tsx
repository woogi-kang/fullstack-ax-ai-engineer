import { useState } from "react";

function App() {
  const [count, setCount] = useState(0);
  console.log("App 렌더", count);

  function addThree() {
    setCount(count + 1);
    setCount(count + 1);
    setCount(count + 1);
    console.log("set 세 번 뒤 count", count);
  }

  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <p className="mt-6 text-center text-2xl text-amber-900">아메리카노 {count}잔</p>
      <div className="mt-4 text-center">
        <button className="rounded-full bg-green-700 px-5 py-2 font-bold text-white" onClick={addThree}>
          세 잔 더
        </button>
      </div>
    </main>
  );
}

export default App;
