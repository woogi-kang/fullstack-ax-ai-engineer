import { useState } from "react";

type SearchBoxProps = {
  keyword: string;
  onSearch: (text: string) => void;
};

function SearchBox({ keyword, onSearch }: SearchBoxProps) {
  return (
    <input
      className="mx-auto mt-6 block w-full max-w-sm rounded-lg border border-amber-300 bg-white px-4 py-2"
      placeholder="메뉴 찾기"
      value={keyword}
      onChange={(e) => onSearch(e.target.value)}
    />
  );
}

function App() {
  const [keyword, setKeyword] = useState("");

  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <SearchBox keyword={keyword} onSearch={setKeyword} />
      <p className="mt-6 text-center text-2xl text-amber-900">찾는 글자: {keyword}</p>
    </main>
  );
}

export default App;
