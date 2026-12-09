import { useState } from "react";

function App() {
  const [keyword, setKeyword] = useState("");

  function SearchBox() {
    return (
      <input
        className="mx-auto mt-6 block w-full max-w-sm rounded-lg border border-amber-300 bg-white px-4 py-2"
        placeholder="메뉴 찾기"
        value={keyword}
        onChange={(e) => setKeyword(e.target.value)}
      />
    );
  }

  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <SearchBox />
      <p className="mt-6 text-center text-2xl text-amber-900">찾는 글자: {keyword}</p>
    </main>
  );
}

export default App;
