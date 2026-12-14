"use client";

export default function Error({ retry }: { retry: () => void }) {
  return (
    <div className="rounded-xl bg-red-50 p-4 text-red-700">
      <p className="text-lg font-bold">메뉴를 불러오지 못했어요.</p>
      <button
        className="mt-3 rounded-full bg-red-700 px-5 py-2 text-white"
        onClick={() => retry()}
      >
        다시 시도
      </button>
    </div>
  );
}
