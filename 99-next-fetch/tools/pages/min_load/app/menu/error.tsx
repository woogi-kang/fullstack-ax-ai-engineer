"use client";

export default function MenuError({ error, retry }: { error: unknown; retry: () => void }) {
  console.error(error);

  return (
    <div className="mx-auto mt-10 max-w-sm rounded-xl bg-red-50 p-6 text-center">
      <p className="font-bold text-red-700">메뉴를 불러오지 못했어요.</p>
      <button className="mt-3 rounded-full bg-red-700 px-5 py-2 font-bold text-white" onClick={() => retry()}>
        다시 시도
      </button>
    </div>
  );
}
