import { useEffect, useState } from "react";

function App() {
  const [seconds, setSeconds] = useState(0);

  useEffect(() => {
    const id = setInterval(() => {
      setSeconds((prev) => prev + 1);
    }, 1000);
    return () => clearInterval(id);
  }, []);

  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <p className="mt-6 text-center text-2xl text-amber-900">문 연 지 {seconds}초</p>
    </main>
  );
}

export default App;
