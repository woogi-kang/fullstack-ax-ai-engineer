import QtyButton from "./QtyButton";

type MenuCardProps = {
  name: string;
  price: number;
  soldOut: boolean;
};

export default function MenuCard({ name, price, soldOut }: MenuCardProps) {
  return (
    <div className="mx-auto mt-6 max-w-sm rounded-2xl border border-amber-200 bg-white p-6 shadow-md">
      <h2 className="text-2xl font-bold text-amber-900">{name}</h2>
      <p className="mt-2 text-lg text-amber-700">{price}원</p>
      {soldOut ? (
        <p className="mt-4 font-bold text-gray-400">오늘은 품절이에요</p>
      ) : (
        <QtyButton price={price} />
      )}
    </div>
  );
}
