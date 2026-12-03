import type { Metadata } from "next";
import "@/styles/wrapped-2026.css";

export const metadata: Metadata = {
  title: {
    default: "À Procura da Estrela — Novo Ciclo Wrapped 2026",
    template: "%s — Wrapped 2026",
  },
  description:
    "Seis episódios sobre o início do novo ciclo da Seleção Brasileira: 301 notícias únicas, 100 capítulos e a busca por uma estrela rumo a 2030.",
  openGraph: {
    siteName: "Novo Ciclo",
    locale: "pt_BR",
    type: "website",
  },
};

export default function Wrapped2026Layout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <div className="w26">
      <a className="w26-skip" href="#conteudo">
        Pular para o conteúdo
      </a>
      {children}
    </div>
  );
}
