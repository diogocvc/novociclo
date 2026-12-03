import Link from "next/link";

type SiteHeaderProps = {
  solid?: boolean;
  current?: "episodios" | "numeros" | "creditos";
};

const NAV = [
  { key: "episodios" as const, href: "/wrapped-2026#episodios", label: "Episódios" },
  { key: "numeros" as const, href: "/wrapped-2026/numeros", label: "Números" },
  { key: "creditos" as const, href: "/wrapped-2026/creditos", label: "Créditos" },
];

export default function SiteHeader({ solid = false, current }: SiteHeaderProps) {
  return (
    <header className={`w26-header${solid ? " w26-header--solid" : ""}`}>
      <Link href="/wrapped-2026" className="w26-logo" aria-label="Novo Ciclo Wrapped — ir para o início">
        <span>Novo Ciclo</span>
        <span>Wrapped</span>
      </Link>
      <nav className="w26-nav" aria-label="Navegação do Wrapped 2026">
        {NAV.map((item) => (
          <Link
            key={item.key}
            href={item.href}
            aria-current={current === item.key ? "page" : undefined}
          >
            {item.label}
          </Link>
        ))}
      </nav>
    </header>
  );
}
