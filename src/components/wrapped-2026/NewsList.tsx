import type { SelectedNews } from "@/data/wrapped-2026-edition";
import { ExternalArrow } from "./icons";

type NewsListProps = {
  items: SelectedNews[];
  period: string;
};

export default function NewsList({ items, period }: NewsListProps) {
  if (items.length === 0) {
    return (
      <section className="w26-news" aria-labelledby="noticias-titulo">
        <p className="w26-label" id="noticias-titulo">
          Notícias selecionadas
        </p>
        <p className="w26-news__empty">
          As referências originais deste capítulo serão adicionadas à base editorial.
        </p>
      </section>
    );
  }

  return (
    <section className="w26-news" aria-labelledby="noticias-titulo">
      <p className="w26-label" id="noticias-titulo">
        Notícias selecionadas
      </p>
      <div className="w26-news__head">
        <p>
          {items.length} {items.length === 1 ? "reportagem" : "reportagens"} que sustentam
          este episódio, da origem ao desfecho.
        </p>
        <p>Fontes monitoradas · {period}</p>
      </div>
      <ul className="w26-news__list">
        {items.map((item) => (
          <li key={item.id} className="w26-news__item">
            <a href={item.url} target="_blank" rel="noopener noreferrer">
              <span className="w26-news__meta">
                <span className="w26-news__role">{item.role}</span>
                <span className="w26-news__date">{item.date}</span>
              </span>
              <span>
                <span className="w26-news__title">{item.title}</span>
                <span className="w26-news__source">{item.source}</span>
                <span className="w26-visually-hidden"> (abre em nova aba)</span>
              </span>
              <ExternalArrow className="w26-news__icon" />
            </a>
          </li>
        ))}
      </ul>
    </section>
  );
}
