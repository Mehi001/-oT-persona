interface FailSafeBannerStubProps {
  active?: boolean;
}

export default function FailSafeBannerStub({
  active = false,
}: FailSafeBannerStubProps) {
  if (!active) return null;

  return (
    <aside
      role="alert"
      className="border-b border-red-500 bg-red-50 p-4 text-red-900"
    >
      <h2 className="font-semibold">
        Fail-Safe vəziyyəti
      </h2>

      <p className="mt-1 text-sm">
        Sistem təhlükəsizlik səbəbilə əməliyyatları
        dayandırıb. İdarəetmə bərpa siqnalı gözləyir.
      </p>

      <p className="mt-2 text-xs">
        Bu komponent yalnız vizual yer tutucudur.
      </p>
    </aside>
  );
}
