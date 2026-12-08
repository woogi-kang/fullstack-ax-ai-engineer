type MenuCardProps = {
  name: string;
  price: number;
  soldOut: boolean;
  id: number;
  onAdd: (id: number) => void;
};

function MenuCard({ id, name, price, soldOut, onAdd }: MenuCardProps) {
  return (
    <div className="mx-auto mt-6 max-w-sm rounded-2xl border border-amber-200 bg-white p-6 shadow-md">
      <h2 className="text-2xl font-bold text-amber-900">{name}</h2>
      <p className="mt-2 text-lg text-amber-700">{price}원</p>
      {soldOut ? (
        <p className="mt-4 font-bold text-gray-500">오늘은 품절이에요</p>
      ) : (
        <button className="mt-4 rounded-full bg-green-700 px-5 py-2 font-bold text-white" onClick={() => onAdd(id)}>담기</button>
      )}
    </div>
  );
}

export default MenuCard;
