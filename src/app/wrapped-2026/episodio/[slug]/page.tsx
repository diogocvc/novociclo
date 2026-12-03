import type { Metadata } from "next";
import Image from "next/image";
import { notFound } from "next/navigation";
import {
  episodes,
  getEpisode,
  getEpisodeIndex,
  getEpisodeNews,
} from "@/data/wrapped-2026-edition";
import SiteHeader from "@/components/wrapped-2026/SiteHeader";
import SiteFooter from "@/components/wrapped-2026/SiteFooter";
import NewsList from "@/components/wrapped-2026/NewsList";
import EpisodeNav from "@/components/wrapped-2026/EpisodeNav";

type EpisodePageProps = {
  params: Promise<{ slug: string }>;
};

export function generateStaticParams() {
  return episodes.map((episode) => ({ slug: episode.slug }));
}

export async function generateMetadata({ params }: EpisodePageProps): Promise<Metadata> {
  const { slug } = await params;
  const episode = getEpisode(slug);
  if (!episode) return {};

  return {
    title: `${episode.title} — ${episode.eyebrow}`,
    description: episode.lead,
    alternates: { canonical: `/wrapped-2026/episodio/${episode.slug}` },
    openGraph: {
      title: `${episode.title} — ${episode.eyebrow}`,
      description: episode.lead,
      url: `/wrapped-2026/episodio/${episode.slug}`,
      type: "article",
      images: [
        {
          url: "/wrapped-2026/og.jpg",
          width: 1200,
          height: 630,
          alt: `${episode.title} — Wrapped 2026`,
        },
      ],
    },
  };
}

export default async function EpisodePage({ params }: EpisodePageProps) {
  const { slug } = await params;
  const episode = getEpisode(slug);
  if (!episode) notFound();

  const index = getEpisodeIndex(slug);
  const news = getEpisodeNews(episode);
  const total = String(episodes.length).padStart(2, "0");

  return (
    <>
      <SiteHeader solid />
      <main id="conteudo">
        <article>
          <header className="w26-ep-hero">
            <div className="w26-ep-hero__bg">
              <Image
                src={episode.header}
                alt=""
                fill
                priority
                sizes="100vw"
                style={{ objectFit: "cover" }}
              />
            </div>
            <div className="w26-ep-hero__overlay" aria-hidden="true" />
            <div className="w26-ep-hero__content">
              <p className="w26-kicker">
                {episode.eyebrow} · {episode.period}
              </p>
              <h1>{episode.title}</h1>
              <p>{episode.theme}</p>
              <span className="w26-ep-hero__count">
                Episódio {String(index + 1).padStart(2, "0")} / {total}
              </span>
            </div>
          </header>

          <section className="w26-opening" aria-labelledby="abertura-titulo">
            <p className="w26-label">Abertura</p>
            <h2 id="abertura-titulo">{episode.lead}</h2>
            <div className="w26-opening__copy">
              {episode.intro.map((paragraph) => (
                <p key={paragraph}>{paragraph}</p>
              ))}
            </div>
          </section>

          <section
            className="w26-bigstat"
            aria-label={`Número do episódio: ${episode.stat}`}
          >
            <strong>{episode.stat}</strong>
            <p>{episode.statLabel}</p>
          </section>

          <div className="w26-story">
            {episode.sections.map((section, sectionIndex) => (
              <section
                key={section.title}
                className={
                  sectionIndex % 2 === 1 ? "w26-block w26-block--offset" : "w26-block"
                }
              >
                <p className="w26-label">{String(sectionIndex + 1).padStart(2, "0")}</p>
                <h2>{section.title}</h2>
                {section.body?.map((paragraph) => (
                  <p key={paragraph}>{paragraph}</p>
                ))}
                {section.bullets && (
                  <ul>
                    {section.bullets.map((bullet) => (
                      <li key={bullet}>{bullet}</li>
                    ))}
                  </ul>
                )}
                {section.note && (
                  <aside className="w26-note">
                    <b>Nota editorial</b>
                    {section.note}
                  </aside>
                )}
              </section>
            ))}
          </div>

          <NewsList items={news} period={episode.period} />

          <blockquote className="w26-quote">{episode.closing}</blockquote>

          <EpisodeNav index={index} />
        </article>
      </main>
      <SiteFooter />
    </>
  );
}
