"use client";

import { useState } from "react";

export default function QtyButton({ price }: { price: number }) {
  const [qty, setQty] = useState(0);

  return (
    <div className="mt-4 flex items-center gap-3">
      <button className="rounded-lg bg-amber-700 px-4 py-2 font-bold text-white" onClick={() => setQty(Math.max(0, qty - 1))}>
        −
      </button>
      <span className="text-lg font-bold">{qty}잔</span>
      <button className="rounded-lg bg-amber-700 px-4 py-2 font-bold text-white" onClick={() => setQty(qty + 1)}>
        +
      </button>
      <span className="ml-auto text-amber-700">{qty * price}원</span>
    </div>
  );
}
