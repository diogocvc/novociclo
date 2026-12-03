import type { Metadata } from "next";
import Link from "next/link";
import { numbers } from "@/data/wrapped-2026-edition";
import SiteHeader from "@/components/wrapped-2026/SiteHeader";
import SiteFooter from "@/components/wrapped-2026/SiteFooter";
import {
  BarChart,
  Discoveries,
  MiniLines,
  MonthStrip,
  OverlapPanel,
  SourceList,
  SourceMonthChart,
  ThemeMultiples,
} from "@/components/wrapped-2026/charts";
import { ArrowRight } from "@/components/wrapped-2026/icons";

const description =
  "Os números do Wrapped 2026: protagonistas, temas, descobertas e fontes dos primeiros 148 dias do novo ciclo da Seleção Brasileira.";

export const metadata: Metadata = {
  title: "A temporada em números",
  description,
  alternates: { canonical: "/wrapped-2026/numeros" },
  openGraph: {
    title: "A temporada em números — Wrapped 2026",
    description,
    url: "/wrapped-2026/numeros",
    type: "article",
    images: [
      {
        url: "/wrapped-2026/og.jpg",
        width: 1200,
        height: 630,
        alt: "Um jogador de costas, sozinho no centro de um estádio iluminado por refletores.",
      },
    ],
  },
};

export default function NumerosPage() {
  return (
    <>
      <SiteHeader solid current="numeros" />
      <main id="conteudo">
        <header className="w26-data-hero">
          <p className="w26-kicker">Novo Ciclo · Wrapped 2026</p>
          <h1>
            A temporada
            <br />
            <em>em números</em>
          </h1>
          <p>
            Uma retrospectiva quantitativa dos primeiros meses do novo ciclo da Seleção
            Brasileira.
          </p>
          <small>05 de julho — 29 de novembro de 2026</small>
        </header>

        <section className="w26-overview" aria-label="Visão geral da temporada">
          {numbers.overview.map((item) => (
            <div key={item.label}>
              <strong>{item.value}</strong>
              <span>{item.label}</span>
            </div>
          ))}
        </section>

        <p className="w26-method">
          As 353 menções representam a presença das notícias nos capítulos. Após deduplicação por
          URL, a base reúne 301 notícias únicas em 100 capítulos válidos. A classificação temática
          é uma aproximação editorial por palavras-semente — presença não é protagonismo.
        </p>

        <section className="w26-data-section" aria-labelledby="protagonistas-titulo">
          <header>
            <span aria-hidden="true">01</span>
            <div>
              <p>Os protagonistas</p>
              <h2 id="protagonistas-titulo">Quem apareceu mais?</h2>
            </div>
          </header>

          <BarChart
            rows={numbers.protagonists}
            max={85}
            label="Notícias únicas e dias com presença por protagonista"
          />
          <p className="w26-caption">
            Aparecer em uma notícia não significa necessariamente ser seu protagonista principal.
          </p>

          <div className="w26-comparison">
            <div className="w26-panel">
              <h3>A trajetória de Ancelotti</h3>
              <MiniLines
                title="Participação de Ancelotti no mês"
                labels={numbers.trajectories.labels}
                sets={[
                  { name: "Ancelotti", values: numbers.trajectories.ancelotti },
                ]}
              />
            </div>
            <div className="w26-panel">
              <h3>Vini Jr. × Endrick</h3>
              <MiniLines
                title="Participação de Vini Jr. e Endrick no mês"
                labels={numbers.trajectories.labels}
                sets={[
                  { name: "Vini Jr.", values: numbers.trajectories.vini },
                  { name: "Endrick", values: numbers.trajectories.endrick },
                ]}
              />
            </div>
          </div>
        </section>

        <section className="w26-data-section" aria-labelledby="temas-titulo">
          <header>
            <span aria-hidden="true">02</span>
            <div>
              <p>Os temas</p>
              <h2 id="temas-titulo">O que ocupou a cobertura?</h2>
            </div>
          </header>

          <BarChart
            rows={numbers.themes.map((theme) => ({ name: theme.name, news: theme.news }))}
            max={91}
            label="Notícias únicas por tema"
          />
          <p className="w26-caption">
            91 notícias de reconstrução em 301 — 30,2% do total. A classificação é single-label:
            299 notícias entram nos seis temas e 2 ficam em “Outros”.
          </p>

          <MonthStrip />

          <h3 className="w26-subhead">Cinco meses, seis temas</h3>
          <p className="w26-caption">
            A participação de cada tema no mês. Agosto é o buraco da reconstrução e o pico da FIFA;
            setembro é a volta dos dois temas que definem o ciclo.
          </p>
          <ThemeMultiples />
        </section>

        <section className="w26-data-section" aria-labelledby="descobertas-titulo">
          <header>
            <span aria-hidden="true">03</span>
            <div>
              <p>As descobertas</p>
              <h2 id="descobertas-titulo">O que os números revelam</h2>
            </div>
          </header>
          <Discoveries />
        </section>

        <section className="w26-data-section" aria-labelledby="fontes-titulo">
          <header>
            <span aria-hidden="true">04</span>
            <div>
              <p>As fontes</p>
              <h2 id="fontes-titulo">Quem contou a história?</h2>
            </div>
          </header>

          <SourceList />

          <h3 className="w26-subhead">Quem contou cada mês</h3>
          <SourceMonthChart />
          <aside className="w26-note">
            <b>Nota metodológica</b>
            A distribuição muda significativamente por mês: a Band concentra agosto, o Placar
            domina setembro e novembro, o ge abre o ciclo em julho. Estes dados representam a
            cobertura das fontes monitoradas, não toda a imprensa ou a população brasileira.
          </aside>
        </section>

        <section className="w26-data-section" aria-labelledby="tese-titulo">
          <header>
            <span aria-hidden="true">05</span>
            <div>
              <p>A tese</p>
              <h2 id="tese-titulo">O que os temas têm em comum</h2>
            </div>
          </header>
          <OverlapPanel />
        </section>

        <section className="w26-closing" aria-labelledby="fechamento-titulo">
          <h2 id="fechamento-titulo">
            Os números contam uma história.
            <br />
            <em>Mas não contam tudo.</em>
          </h2>
          <Link className="w26-button" href="/wrapped-2026">
            Voltar à temporada
            <ArrowRight className="w26-arrow" />
          </Link>
        </section>

      </main>
      <SiteFooter />
    </>
  );
}
