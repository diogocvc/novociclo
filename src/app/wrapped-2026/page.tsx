import type { Metadata } from "next";
import Link from "next/link";
import { edition, episodes } from "@/data/wrapped-2026-edition";
import SiteHeader from "@/components/wrapped-2026/SiteHeader";
import SiteFooter from "@/components/wrapped-2026/SiteFooter";
import EpisodeCard from "@/components/wrapped-2026/EpisodeCard";
import { ArrowRight } from "@/components/wrapped-2026/icons";

const description =
  "Seis episódios sobre o primeiro semestre do novo ciclo da Seleção Brasileira: 301 notícias únicas, 100 capítulos válidos e a busca por uma estrela rumo a 2030.";

export const metadata: Metadata = {
  title: "À Procura da Estrela — Novo Ciclo Wrapped 2026",
  description,
  alternates: { canonical: "/wrapped-2026" },
  openGraph: {
    title: "À Procura da Estrela — Novo Ciclo Wrapped 2026",
    description,
    url: "/wrapped-2026",
    type: "website",
    images: [
      {
        url: "/wrapped-2026/og.jpg",
        width: 1200,
        height: 630,
        alt: "Um jogador de costas, sozinho no centro de um estádio iluminado por refletores.",
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title: "À Procura da Estrela — Novo Ciclo Wrapped 2026",
    description,
    images: ["/wrapped-2026/og.jpg"],
  },
};

export default function Wrapped2026Home() {
  return (
    <>
      <SiteHeader current="episodios" />
      <main id="conteudo">
        <section className="w26-hero" aria-labelledby="wrapped-titulo">
          <div className="w26-hero__media">
            <picture>
              <source
                media="(max-width: 680px)"
                srcSet="/wrapped-2026/mobile-hero.webp"
                type="image/webp"
              />
              <img
                className="w26-hero__img"
                src="/wrapped-2026/34060.webp"
                alt="Um jogador de costas, sozinho no centro de um estádio iluminado por refletores."
                width={1672}
                height={941}
                fetchPriority="high"
              />
            </picture>
          </div>
          <div className="w26-hero__veil" aria-hidden="true" />

          <div className="w26-hero__inner">
            <div className="w26-hero__title">
              <p className="w26-kicker">{edition.kicker}</p>
              <h1 id="wrapped-titulo">
                {edition.heroTitleLead} <em>{edition.heroTitleEm}</em>
              </h1>
              <p className="w26-season">{edition.season}</p>
              <p className="w26-hero__intro">{edition.heroIntro}</p>
              <div className="w26-hero__actions">
                <a className="w26-button" href="#episodios">
                  Explorar episódios
                  <ArrowRight className="w26-arrow" />
                </a>
              </div>
            </div>

            <aside className="w26-callout" aria-label="Resumo em números">
              <p>A primeira temporada em números</p>
              <span>Descubra o que aconteceu nos primeiros meses do novo ciclo.</span>
              <Link className="w26-button" href="/wrapped-2026/numeros">
                Veja os números
                <ArrowRight className="w26-arrow" />
              </Link>
              <a className="w26-callout__episodes" href="#episodios">
                Explorar episódios
                <ArrowRight className="w26-arrow" />
              </a>
            </aside>
          </div>
        </section>

        <section
          className="w26-rail"
          id="episodios"
          aria-labelledby="episodios-titulo"
        >
          <div className="w26-section-intro">
            <p>Temporada 01 · 6 capítulos</p>
            <h2 id="episodios-titulo">Uma história em construção</h2>
          </div>
          <div className="w26-grid">
            {episodes.map((episode, index) => (
              <EpisodeCard key={episode.slug} episode={episode} index={index} />
            ))}
          </div>
        </section>
      </main>
      <SiteFooter />
    </>
  );
}
