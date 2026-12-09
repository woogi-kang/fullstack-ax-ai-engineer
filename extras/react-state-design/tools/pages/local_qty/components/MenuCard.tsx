import { useState } from "react";

type MenuCardProps = {
  name: string;
  price: number;
  soldOut: boolean;
  onAdd: (qty: number) => void;
};

function MenuCard({ name, price, soldOut, onAdd }: MenuCardProps) {
  const [qty, setQty] = useState(1);

  return (
    <div className="mx-auto mt-6 max-w-sm rounded-2xl border border-amber-200 bg-white p-6 shadow-md">
      <h2 className="text-2xl font-bold text-amber-900">
        {name}
        {soldOut && <span className="ml-2 rounded-full bg-red-100 px-3 py-1 text-sm font-bold text-red-700">품절</span>}
      </h2>
      <p className="mt-2 text-lg text-amber-700">{price}원</p>
      {soldOut ? (
        <p className="mt-4 font-bold text-gray-400">오늘은 품절이에요</p>
      ) : (
        <div className="mt-4 flex items-center gap-3">
          <button className="rounded-lg bg-amber-200 px-3 py-1 font-bold text-amber-900" onClick={() => setQty(qty - 1)} disabled={qty === 1}>
            −
          </button>
          <span className="text-lg font-bold text-amber-900">{qty}잔</span>
          <button className="rounded-lg bg-amber-200 px-3 py-1 font-bold text-amber-900" onClick={() => setQty(qty + 1)}>
            +
          </button>
          <button className="rounded-full bg-green-700 px-5 py-2 font-bold text-white" onClick={() => onAdd(qty)}>
            담기
          </button>
        </div>
      )}
    </div>
  );
}

export default MenuCard;
