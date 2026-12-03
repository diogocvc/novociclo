import type { Metadata } from "next";
import Link from "next/link";
import { credits } from "@/data/wrapped-2026-edition";
import SiteHeader from "@/components/wrapped-2026/SiteHeader";
import SiteFooter from "@/components/wrapped-2026/SiteFooter";
import { ArrowRight } from "@/components/wrapped-2026/icons";

const description =
  "Ficha, método e fontes do Wrapped 2026 — À Procura da Estrela, uma produção editorial independente do Novo Ciclo.";

export const metadata: Metadata = {
  title: "Créditos",
  description,
  alternates: { canonical: "/wrapped-2026/creditos" },
  openGraph: {
    title: "Créditos — Wrapped 2026",
    description,
    url: "/wrapped-2026/creditos",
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
  twitter: {
    card: "summary_large_image",
    title: "Créditos — Wrapped 2026",
    description,
    images: ["/wrapped-2026/og.jpg"],
  },
};

export default function CreditosPage() {
  return (
    <>
      <SiteHeader solid current="creditos" />
      <main id="conteudo">
        <div className="w26-credits">
          <header className="w26-credits__header">
            <p>Novo Ciclo · Wrapped 2026 · Temporada 01</p>
            <h1>Créditos</h1>
            <h2>À Procura da Estrela</h2>
            <span>Uma produção editorial independente.</span>
          </header>

          <section aria-labelledby="ficha-titulo">
            <p className="w26-label" id="ficha-titulo">
              Ficha da série
            </p>
            <dl>
              {credits.ficha.map((row) => (
                <div key={row.label}>
                  <dt>{row.label}</dt>
                  <dd>{row.value}</dd>
                </div>
              ))}
            </dl>
          </section>

          <section className="w26-credits__feature" aria-labelledby="direcao-titulo">
            <p className="w26-label">Direção e roteiro</p>
            <h2 id="direcao-titulo">Diogo Carvalho</h2>
            <h3>Direção, roteiro, estratégia de produto e design.</h3>
            <p>
              Designer e líder de produto com mais de 20 anos de experiência em projetos digitais,
              estratégia, design e tecnologia.
            </p>
            <p>
              À Procura da Estrela transforma acompanhamento editorial, pesquisa e dados em uma
              experiência narrativa digital.
            </p>
          </section>

          <section aria-labelledby="sobre-titulo">
            <p className="w26-label">Sobre o Novo Ciclo</p>
            <h2 id="sobre-titulo">Um registro contínuo da construção de uma nova Seleção.</h2>
            <p>
              O Novo Ciclo é um projeto editorial independente dedicado a acompanhar a Seleção
              Brasileira em sua jornada rumo à Copa do Mundo de 2030.
            </p>
            <p>
              O Wrapped é uma edição especial que transforma esse acompanhamento em uma
              retrospectiva narrativa e visual.
            </p>
          </section>

          <section aria-labelledby="metodo-titulo">
            <p className="w26-label">Pesquisa e metodologia</p>
            <h2 id="metodo-titulo">
              301 notícias únicas.
              <br />
              100 capítulos válidos.
              <br />
              13 fontes monitoradas.
            </h2>
            <p>
              A base considera o período de 5 de julho a 29 de novembro de 2026 e foi construída a
              partir dos capítulos publicados no Novo Ciclo.
            </p>
            <aside className="w26-note">
              <b>Nota metodológica</b>
              Presença em notícia não significa protagonismo. A classificação temática utiliza
              palavras-semente e critérios de pontuação, portanto representa uma aproximação
              editorial e quantitativa.
            </aside>
          </section>

          <section aria-labelledby="tecnologia-titulo">
            <p className="w26-label" id="tecnologia-titulo">
              Tecnologia e desenvolvimento
            </p>
            <dl>
              {credits.tech.map((row) => (
                <div key={row.label}>
                  <dt>{row.label}</dt>
                  <dd>{row.value}</dd>
                </div>
              ))}
            </dl>
          </section>

          <section aria-labelledby="fontes-titulo">
            <p className="w26-label" id="fontes-titulo">
              Fontes
            </p>
            <p>{credits.sources}</p>
            <p>
              A edição anterior do Wrapped continua disponível em{" "}
              <Link href="/wrapped">/wrapped</Link>.
            </p>
          </section>

          <footer>
            <h2>
              Uma história em construção.
              <br />
              Um ciclo que vai até 2030.
            </h2>
            <p>A sexta estrela ainda está distante. Mas a busca já começou.</p>
            <Link className="w26-button" href="/wrapped-2026">
              Voltar para o início
              <ArrowRight className="w26-arrow" />
            </Link>
          </footer>
        </div>
      </main>
      <SiteFooter />
    </>
  );
}
