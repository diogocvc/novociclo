import Link from "next/link";
import { episodes } from "@/data/wrapped-2026-edition";

export default function EpisodeNav({ index }: { index: number }) {
  const previous = index > 0 ? episodes[index - 1] : null;
  const next = index < episodes.length - 1 ? episodes[index + 1] : null;

  return (
    <nav className="w26-epnav" aria-label="Navegação entre episódios">
      <div>
        {previous && (
          <Link href={`/wrapped-2026/episodio/${previous.slug}`}>
            <small>Anterior</small>
            {previous.title}
          </Link>
        )}
      </div>
      <Link href="/wrapped-2026" className="w26-epnav__home">
        Início
      </Link>
      <div className="w26-epnav__next">
        {next && (
          <Link href={`/wrapped-2026/episodio/${next.slug}`}>
            <small>Próximo</small>
            {next.title}
          </Link>
        )}
        {!next && (
          <Link href="/wrapped-2026/numeros">
            <small>Rever</small>
            A temporada em números
          </Link>
        )}
      </div>
    </nav>
  );
}
