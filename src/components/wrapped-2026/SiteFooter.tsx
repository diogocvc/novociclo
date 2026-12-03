import Link from "next/link";

export default function SiteFooter() {
  return (
    <footer className="w26-footer">
      <Link href="/wrapped-2026" className="w26-logo" aria-label="Novo Ciclo Wrapped — voltar ao início">
        <span>Novo Ciclo</span>
        <span>Wrapped</span>
      </Link>
      <p>Novo Ciclo · Wrapped 2026</p>
      <div>
        <Link href="/wrapped-2026/numeros">Números da temporada</Link>
        <Link href="/wrapped-2026/creditos">Créditos</Link>
        <Link href="/wrapped">Edição 1</Link>
      </div>
    </footer>
  );
}
