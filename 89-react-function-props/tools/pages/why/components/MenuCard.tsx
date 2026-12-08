import { useState } from "react";

type MenuCardProps = {
  name: string;
  price: number;
  soldOut: boolean;
};

function MenuCard({ name, price, soldOut }: MenuCardProps) {
  const [qty, setQty] = useState(0);

  return (
    <div className="mx-auto mt-6 max-w-sm rounded-2xl border border-amber-200 bg-white p-6 shadow-md">
      <h2 className="text-2xl font-bold text-amber-900">{name}</h2>
      <p className="mt-2 text-lg text-amber-700">{price}원</p>
      {soldOut ? (
        <p className="mt-4 font-bold text-red-700">품절</p>
      ) : (
        <p className="mt-4">
          <button className="rounded-full bg-amber-200 px-3 py-1 font-bold text-amber-900" onClick={() => setQty(qty - 1)}>−</button>
          <span className="mx-4 text-lg font-bold">{qty}잔</span>
          <button className="rounded-full bg-amber-200 px-3 py-1 font-bold text-amber-900" onClick={() => setQty(qty + 1)}>+</button>
        </p>
      )}
    </div>
  );
}

export default MenuCard;
