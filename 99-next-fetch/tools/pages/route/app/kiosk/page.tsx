import KioskBoard from "@/components/KioskBoard";

export default function KioskPage() {
  return (
    <main className="min-h-screen bg-amber-50 p-10">
      <h1 className="text-center text-4xl font-bold text-amber-900">지금 주문할 수 있어요</h1>
      <KioskBoard />
    </main>
  );
}
