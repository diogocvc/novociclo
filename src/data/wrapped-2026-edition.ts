/**
 * Conteúdo editorial da edição "À Procura da Estrela" — Wrapped 2026.
 *
 * Fonte narrativa: docs/wrapped-2026-investigacao-editorial.md
 * Números conferidos contra data/wrapped_investigation.json (301 notícias
 * únicas, 353 menções, 100 capítulos válidos, 148 dias, 13 fontes).
 */

export type NewsRole = "Origem" | "Auge" | "Virada" | "Conclusão" | "Virada/conclusão";

export type SelectedNews = {
  id: number;
  date: string;
  source: string;
  role: NewsRole;
  title: string;
  url: string;
};

export type EpisodeSection = {
  title: string;
  body?: string[];
  bullets?: string[];
  note?: string;
};

export type Episode = {
  slug: string;
  eyebrow: string;
  title: string;
  period: string;
  theme: string;
  lead: string;
  intro: string[];
  stat: string;
  statLabel: string;
  cover: string;
  header: string;
  tagline: string;
  sections: EpisodeSection[];
  closing: string;
  newsIds: number[];
};

export const edition = {
  name: "À Procura da Estrela",
  season: "1ª temporada",
  period: "05 de julho — 29 de novembro de 2026",
  kicker: "Novo Ciclo · Wrapped 2026",
  heroTitleLead: "À procura de uma",
  heroTitleEm: "estrela",
  heroIntro:
    "Toda seleção tem seus protagonistas. Toda conquista tem sua estrela. Depois de 2026, uma nova história começa.",
} as const;

export const selectedNews: SelectedNews[] = [
  {
    id: 1,
    date: "05/07/2026",
    source: "ge",
    role: "Origem",
    title:
      "Rodrigo Caetano garante Ancelotti como treinador da seleção brasileira até a Copa do Mundo de 2030",
    url: "https://ge.globo.com/futebol/copa-do-mundo/noticia/2026/07/05/rodrigo-caetano-garante-ancelotti-como-treinador-da-selecao-brasileira-ate-a-copa-do-mundo-de-2030.ghtml",
  },
  {
    id: 2,
    date: "09/09/2026",
    source: "ge",
    role: "Auge",
    title: "Convocação de Ancelotti traz ruptura sem fazer revolução",
    url: "https://ge.globo.com/blogs/blog-do-alliatti/post/2026/09/09/convocacao-de-ancelotti-traz-ruptura-sem-fazer-revolucao.ghtml",
  },
  {
    id: 3,
    date: "14/11/2026",
    source: "Placar",
    role: "Virada/conclusão",
    title: "Ancelotti renova Seleção e reduz média de idade em quase seis anos",
    url: "https://placar.com.br/selecao-brasileira/ancelotti-renova-selecao-e-reduz-media-de-idade-em-quase-seis-anos?source=mooh&media=tv&content=geral",
  },
  {
    id: 4,
    date: "28/07/2026",
    source: "UOL Esporte",
    role: "Origem",
    title:
      "Países europeus ameaçam boicotar Copa de 2030 se Fifa seguir com plano comercial",
    url: "https://www.uol.com.br/esporte/ultimas-noticias/agencia/2026/07/28/paises-europeus-ameacam-boicotar-copa-de-2030-se-fifa-seguir-com-plano-comercial.htm",
  },
  {
    id: 5,
    date: "04/08/2026",
    source: "Placar",
    role: "Auge",
    title: "Infantino marca reunião para tentar conter crise na presidência da Fifa",
    url: "https://placar.com.br/copa-do-mundo/infantino-marca-reuniao-para-tentar-conter-crise-na-presidencia-da-fifa?source=mooh&media=tv&content=geral",
  },
  {
    id: 6,
    date: "27/08/2026",
    source: "Band Esportes",
    role: "Virada",
    title: "Uefa desiste de boicote à Fifa após garantia da entidade máxima do futebol",
    url: "https://www.band.com.br/esportes/uefa-desiste-de-boicote-apos-receber-garantia-de-que-fifa-nao-vendera-acoes-da-copa-202608261100",
  },
  {
    id: 7,
    date: "03/08/2026",
    source: "Band Esportes",
    role: "Origem",
    title: "Com futuro indefinido, Vini Jr. se reapresenta ao Real Madrid; veja fotos",
    url: "https://www.band.com.br/esportes/com-futuro-indefinido-vini-jr-se-reapresenta-ao-real-madrid-veja-fotos-202608031021",
  },
  {
    id: 8,
    date: "10/08/2026",
    source: "ge",
    role: "Auge",
    title:
      "A pedido de Mourinho, Real Madrid deseja manter Endrick e afasta possível transferência",
    url: "https://ge.globo.com/futebol/futebol-internacional/noticia/2026/08/10/a-pedido-de-mourinho-real-madrid-deseja-manter-endrick-e-afasta-possivel-transferencia.ghtml",
  },
  {
    id: 9,
    date: "09/10/2026",
    source: "Placar",
    role: "Virada",
    title: "Endrick aceita empréstimo ao Milan em janeiro, diz jornal",
    url: "https://placar.com.br/futebol-europeu/endrick-aceita-emprestimo-ao-milan-em-janeiro-diz-jornal?source=mooh&media=tv&content=geral",
  },
  {
    id: 10,
    date: "09/09/2026",
    source: "ge",
    role: "Origem",
    title:
      "Zagueiro Jair Cunha celebra primeira convocação para a Seleção: “Sonho de uma vida”",
    url: "https://ge.globo.com/futebol/selecao-brasileira/noticia/2026/09/09/zagueiro-jair-cunha-celebra-primeira-convocacao-para-a-selecao-sonho-de-uma-vida.ghtml",
  },
  {
    id: 11,
    date: "13/11/2026",
    source: "ge",
    role: "Auge",
    title:
      "Integração com Seleção principal acelera impacto imediato em renovação e resultados na Sub-20",
    url: "https://ge.globo.com/futebol/selecao-brasileira/noticia/2026/11/12/integracao-com-selecao-principal-acelera-impacto-imediato-em-renovacao-e-resultados-na-sub-20.ghtml",
  },
  {
    id: 12,
    date: "28/11/2026",
    source: "ge",
    role: "Conclusão",
    title:
      "Mundial Sub-17: quem são as joias da Seleção para Ancelotti ficar de olho para 2030",
    url: "https://ge.globo.com/futebol/selecao-brasileira/noticia/2026/11/27/mundial-sub-17-quem-sao-as-joias-da-selecao-para-ancelotti-ficar-de-olho-para-2030.ghtml",
  },
  {
    id: 13,
    date: "05/07/2026",
    source: "ge",
    role: "Origem",
    title: "Brasil eliminado da Copa 2026: pior campanha desde 1990",
    url: "https://ge.globo.com/futebol/copa-do-mundo/noticia/2026/07/05/brasil-e-eliminado-com-sua-pior-campanha-em-copas-do-mundo-desde-1990.ghtml",
  },
  {
    id: 14,
    date: "06/07/2026",
    source: "ge",
    role: "Auge",
    title:
      "Análise: plano de Ancelotti falha, e mudanças pioram Seleção em eliminação da Copa",
    url: "https://ge.globo.com/futebol/copa-do-mundo/noticia/2026/07/06/analise-plano-de-ancelotti-falha-e-mudancas-pioram-selecao-em-eliminacao-da-copa.ghtml",
  },
  {
    id: 15,
    date: "27/10/2026",
    source: "UOL Esporte",
    role: "Virada/conclusão",
    title: "Mbappé em 2º, Messi no top 5 e mais: veja ranking completo da Bola de Ouro",
    url: "https://www.uol.com.br/esporte/futebol/ultimas-noticias/2026/10/26/bola-de-ouro-top-10.ghtm",
  },
  {
    id: 16,
    date: "13/07/2026",
    source: "Folha",
    role: "Origem",
    title:
      "Brasil volta a campo em setembro contra a Austrália; veja calendário após a Copa",
    url: "https://www1.folha.uol.com.br/esporte/2026/07/brasil-volta-a-campo-em-setembro-contra-a-australia-veja-calendario-apos-a-copa.shtml",
  },
  {
    id: 17,
    date: "30/09/2026",
    source: "Placar",
    role: "Auge",
    title: "Brasil vence Austrália em amistoso de muitos gols",
    url: "https://placar.com.br/placar/brasil-vence-australia-em-amistoso-de-muitos-gols?source=mooh&media=tv&content=geral",
  },
  {
    id: 18,
    date: "19/11/2026",
    source: "ge",
    role: "Virada",
    title: "A goleada da Seleção Brasileira não mostrou evolução tática significativa",
    url: "https://ge.globo.com/blogs/completando-a-jogada/post/2026/11/18/a-goleada-da-selecao-brasileira-nao-mostrou-evolucao-tatica-significativa.ghtml",
  },
];

export const episodes: Episode[] = [
  {
    slug: "dia-zero",
    eyebrow: "Episódio 01",
    title: "O Dia Zero",
    period: "Julho de 2026",
    theme: "O fim de um ciclo e o começo de outro",
    lead: "Toda história tem um começo. A nossa começou com um fim.",
    intro: [
      "No dia 5 de julho de 2026, o Brasil foi eliminado da Copa do Mundo pela Noruega.",
      "No mesmo dia, enquanto a eliminação ainda repercutia, Carlo Ancelotti falava sobre o princípio de um novo ciclo. A CBF garantia sua continuidade até 2030.",
      "O fim e o começo aconteceram praticamente ao mesmo tempo.",
    ],
    stat: "05.07.26",
    statLabel: "O dia em que um ciclo terminou e outro começou.",
    cover: "/wrapped-2026/episode-01.webp",
    header: "/wrapped-2026/episode-01-header.webp",
    tagline: "O fim de uma Copa. O começo de uma reconstrução.",
    sections: [
      {
        title: "O fim e o começo",
        bullets: [
          "50 notícias únicas em julho",
          "21 notícias classificadas como reconstrução",
          "21 notícias classificadas como fim de ciclo",
          "Os dois temas representaram 42% das notícias cada",
        ],
      },
      {
        title: "Ancelotti até 2030",
        body: [
          "A garantia institucional de continuidade do treinador transforma a ideia de um novo ciclo em um compromisso de longo prazo.",
        ],
      },
      {
        title: "Neymar: o fim sem despedida",
        body: [
          "Neymar aparece em 11 notícias no período analisado. Sua última aparição na base é em 29 de setembro. Não há notícias sobre ele em outubro ou novembro.",
        ],
        note: "A ausência é parte da narrativa, mas não representa uma confirmação de aposentadoria ou despedida formal.",
      },
    ],
    closing:
      "O Brasil já tinha um treinador e um destino. Faltava descobrir quem construiria o caminho até lá.",
    newsIds: [13, 14, 1],
  },
  {
    slug: "o-sequestro",
    eyebrow: "Episódio 02",
    title: "O Sequestro",
    period: "Agosto de 2026",
    theme: "A crise da FIFA e o mercado de transferências",
    lead: "Por um momento, a história deixou de ser sobre futebol.",
    intro: [
      "Agosto foi o mês mais intenso da cobertura monitorada. Mas a Seleção não foi o assunto principal.",
      "A crise envolvendo a FIFA e Gianni Infantino tomou conta das notícias. Enquanto isso, o mercado movimentava Vini Jr. e Endrick.",
    ],
    stat: "104",
    statLabel: "notícias únicas — 34,6% de toda a investigação",
    cover: "/wrapped-2026/episode-02.webp",
    header: "/wrapped-2026/episode-02-header.webp",
    tagline: "A crise nos bastidores toma conta da história.",
    sections: [
      {
        title: "A crise toma conta",
        bullets: [
          "46 notícias sobre a crise da FIFA",
          "44,2% da cobertura de agosto",
          "Infantino aparece em 39 notícias no mês",
          "74,2% das notícias sobre a crise estão em agosto",
        ],
        body: ["Em 4 de agosto, Infantino marca uma reunião para tentar conter a crise."],
      },
      {
        title: "O mercado entra em cena",
        body: [
          "Vini vive um período de incerteza sobre seu futuro no Real Madrid. Endrick passa por uma sequência de notícias envolvendo sua permanência e o interesse de Mourinho.",
        ],
      },
      {
        title: "54 notícias em sete dias",
        body: ["Entre 4 e 10 de agosto: 51,9% de todo o volume do mês."],
        note: "A Band Esportes publicou 67 notícias únicas em agosto, todas concentradas nesse mês. A concentração por fonte precisa ser considerada.",
      },
    ],
    closing:
      "A crise perdeu força. O mercado continuou. E a Seleção estava prestes a voltar ao centro da história.",
    newsIds: [4, 7, 5, 8, 6],
  },
  {
    slug: "novos-personagens",
    eyebrow: "Episódio 03",
    title: "Os Novos Personagens",
    period: "Setembro de 2026",
    theme: "A primeira convocação e o início concreto da reconstrução",
    lead: "Uma lista. Vinte e seis nomes. Um novo começo.",
    intro: [
      "Depois de semanas de expectativa, Ancelotti apresentou sua primeira convocação do novo ciclo.",
      "A lista trouxe 26 jogadores, nove remanescentes da Copa de 2026, 17 novidades e oito estreantes.",
    ],
    stat: "50,7%",
    statLabel: "da cobertura de setembro foi sobre reconstrução",
    cover: "/wrapped-2026/episode-03.webp",
    header: "/wrapped-2026/episode-03-header.webp",
    tagline: "A primeira convocação. O novo elenco ganha forma.",
    sections: [
      {
        title: "09 de setembro de 2026",
        bullets: ["26 convocados", "9 remanescentes", "17 novidades", "8 estreantes"],
        body: [
          "Uma ruptura sem revolução: mudanças importantes sem abandonar completamente a geração anterior.",
        ],
      },
      {
        title: "O treinador no centro",
        body: [
          "Ancelotti aparece em 33 notícias únicas em setembro, equivalentes a 46,5% da base daquele mês — seu maior volume mensal.",
        ],
      },
      {
        title: "A Seleção volta a campo",
        body: [
          "Setembro concentra a maior participação relativa do tema campo e resultados: 15,5% das notícias únicas do mês. A primeira vitória do ciclo veio contra a Austrália, por 4 a 2.",
        ],
      },
    ],
    closing:
      "A lista foi apresentada. Os primeiros nomes ganharam espaço. Mas convocar uma nova geração é apenas o primeiro passo.",
    newsIds: [2, 10, 16, 17],
  },
  {
    slug: "disputa-pela-estrela",
    eyebrow: "Episódio 04",
    title: "A Disputa pela Estrela",
    period: "Outubro de 2026",
    theme: "O mercado, os clubes e o protagonismo dos jogadores",
    lead: "Nem toda história acontece dentro de campo.",
    intro: [
      "Em outubro, o mercado de transferências voltou a ocupar o centro da cobertura.",
      "Endrick, Vini Jr. e outros jogadores dividiram o espaço das notícias entre suas carreiras nos clubes e suas perspectivas na Seleção.",
    ],
    stat: "35,1%",
    statLabel: "mercado e clubes — o tema mais frequente de outubro",
    cover: "/wrapped-2026/episode-04.webp",
    header: "/wrapped-2026/episode-04-header.webp",
    tagline: "Mercado, clubes e Seleção disputam o centro.",
    sections: [
      {
        title: "Vini Jr.",
        body: [
          "Sua presença cresce ao longo do ano e alcança 32,4% das notícias únicas de outubro.",
        ],
      },
      {
        title: "Endrick",
        body: [
          "Aparece em 27% das notícias do mês. A possibilidade de empréstimo ao Milan marca uma mudança importante em sua trajetória.",
        ],
      },
      {
        title: "Quem está no centro?",
        body: [
          "O treinador? Os jogadores? A nova geração? Os jogadores também protagonizam histórias que acontecem longe da Seleção.",
        ],
      },
    ],
    closing:
      "O novo ciclo ganha personagens. Ainda falta descobrir quem vai transformar esse elenco em uma equipe.",
    newsIds: [9, 15],
  },
  {
    slug: "nova-geracao",
    eyebrow: "Episódio 05",
    title: "Uma Nova Geração",
    period: "Novembro de 2026",
    theme: "Renovação do elenco, resultados e integração da base",
    lead: "O futuro começou a aparecer. Mas ainda não trouxe todas as respostas.",
    intro: [
      "Novembro terminou com uma Seleção mais jovem e com maior integração de jogadores formados nas categorias de base.",
      "A renovação deixou de ser promessa. Mas os resultados ainda não oferecem respostas definitivas.",
    ],
    stat: "20,5%",
    statLabel: "a maior participação da nova geração na cobertura",
    cover: "/wrapped-2026/episode-05.webp",
    header: "/wrapped-2026/episode-05-header.webp",
    tagline: "O futuro aparece. As respostas ainda não.",
    sections: [
      {
        title: "A renovação em números",
        bullets: [
          "Média de idade de aproximadamente 23 anos",
          "Nove atletas olímpicos ou de categorias Sub-20",
          "Quase seis anos mais jovem que a referência anterior",
        ],
      },
      {
        title: "Entre tropeços e goleadas",
        body: [
          "Depois da derrota para o Japão, a Seleção venceu Singapura por 7 a 0. O placar expressivo não encerrou as dúvidas sobre evolução tática.",
        ],
      },
      {
        title: "Nova geração e reconstrução",
        body: [
          "A investigação encontrou 17 notícias com conexão estrita entre os temas. Em 14 delas, Ancelotti também aparece.",
        ],
      },
    ],
    closing:
      "O elenco está mudando. Os personagens aparecem. Mas a identidade ainda está em construção.",
    newsIds: [11, 18, 12],
  },
  {
    slug: "final",
    eyebrow: "Final",
    title: "À Procura da Estrela",
    period: "Temporada 01",
    theme: "Uma história ainda em construção",
    lead: "A estrela ainda não apareceu.",
    intro: [
      "Foram meses de reconstrução, disputas, mudanças e novas expectativas.",
      "O Brasil começou um novo ciclo com um treinador, convocou novos jogadores, integrou jovens da base e deu os primeiros passos em direção a 2030.",
      "A estrela que buscamos pode ser um jogador, uma geração ou uma identidade coletiva. Talvez seja cedo demais para encontrá-la.",
    ],
    stat: "301",
    statLabel: "notícias únicas em 148 dias",
    cover: "/wrapped-2026/episode-final.webp",
    header: "/wrapped-2026/episode-final-header.webp",
    tagline: "Uma jornada que só termina em 2030.",
    sections: [
      {
        title: "A temporada",
        bullets: [
          "353 menções registradas",
          "100 capítulos válidos",
          "13 fontes monitoradas",
          "148 dias analisados",
        ],
      },
      {
        title: "Quem será a estrela deste novo ciclo?",
        body: ["A sexta estrela ainda está distante. Mas a busca já começou."],
      },
    ],
    closing: "Uma história em construção. Um ciclo que vai até 2030.",
    newsIds: [3],
  },
];

export function getEpisode(slug: string): Episode | undefined {
  return episodes.find((episode) => episode.slug === slug);
}

export function getEpisodeIndex(slug: string): number {
  return episodes.findIndex((episode) => episode.slug === slug);
}

export function getEpisodeNews(episode: Episode): SelectedNews[] {
  return episode.newsIds
    .map((id) => selectedNews.find((item) => item.id === id))
    .filter((item): item is SelectedNews => Boolean(item));
}

export const numbers = {
  overview: [
    { value: "148", label: "dias" },
    { value: "100", label: "capítulos válidos" },
    { value: "301", label: "notícias únicas" },
    { value: "353", label: "menções" },
    { value: "13", label: "fontes" },
  ],
  protagonists: [
    { name: "Carlo Ancelotti", news: 85, days: 43 },
    { name: "Vinícius Júnior", news: 59, days: 43 },
    { name: "Endrick", news: 47, days: 31 },
    { name: "Gianni Infantino", news: 45, days: 24 },
    { name: "José Mourinho", news: 22, days: 21 },
    { name: "Raphinha", news: 21, days: 12 },
    { name: "Estêvão", news: 20, days: 13 },
    { name: "Rayan", news: 17, days: 15 },
  ],
  trajectories: {
    labels: ["Jul", "Ago", "Set", "Out", "Nov"],
    ancelotti: [36, 6.7, 46.5, 37.8, 33.3],
    vini: [6, 16.3, 23.9, 32.4, 25.6],
    endrick: [8, 21.2, 11.3, 27, 7.7],
  },
  themes: [
    { name: "Reconstrução de Ancelotti", news: 91, share: "30,2%" },
    { name: "Crise na FIFA", news: 62, share: "20,6%" },
    { name: "Mercado e clubes", news: 55, share: "18,3%" },
    { name: "Nova geração", news: 38, share: "12,6%" },
    { name: "Fim de um ciclo", news: 28, share: "9,3%" },
    { name: "Campo e resultados", news: 25, share: "8,3%" },
    { name: "Outros", news: 2, share: "0,7%" },
  ],
  monthLeaders: [
    { month: "Jul", theme: "Reconstrução / fim", share: "42,0%" },
    { month: "Ago", theme: "Crise na FIFA", share: "44,2%" },
    { month: "Set", theme: "Reconstrução", share: "50,7%" },
    { month: "Out", theme: "Mercado e clubes", share: "35,1%" },
    { month: "Nov", theme: "Reconstrução", share: "30,8%" },
  ],
  themeSeries: [
    {
      name: "Reconstrução",
      values: [42, 9.6, 50.7, 32.4, 30.8],
      peak: "Set",
      color: "red",
    },
    {
      name: "Crise na FIFA",
      values: [6, 44.2, 8.5, 5.4, 12.8],
      peak: "Ago",
      color: "deep",
    },
    {
      name: "Mercado e clubes",
      values: [0, 28.8, 2.8, 35.1, 25.6],
      peak: "Out",
      color: "gold",
    },
    {
      name: "Nova geração",
      values: [0, 13.5, 18.3, 8.1, 20.5],
      peak: "Nov",
      color: "paper",
    },
    {
      name: "Fim de um ciclo",
      values: [42, 1.9, 4.2, 5.4, 0],
      peak: "Jul",
      color: "muted",
    },
    {
      name: "Campo e resultados",
      values: [8, 1, 15.5, 13.5, 10.3],
      peak: "Set",
      color: "line",
    },
  ],
  discoveries: [
    {
      value: "39 → 0",
      text: "Infantino: de 39 notícias em agosto a nenhuma em outubro.",
    },
    {
      value: "29.09",
      text: "A última aparição de Neymar na base monitorada.",
    },
    {
      value: "54",
      text: "notícias em sete dias — 51,9% de agosto.",
    },
    {
      value: "34 → 7",
      text: "Menções a 2030 versus conexões diretas com 2026.",
    },
    {
      value: "8,3%",
      text: "O campo ficou em segundo plano, apesar de cinco amistosos.",
    },
  ],
  sources: [
    { name: "Placar", mentions: 143 },
    { name: "ge", mentions: 86 },
    { name: "Band Esportes", mentions: 72 },
    { name: "UOL Esporte", mentions: 40 },
  ],
  sourcesByMonth: [
    {
      month: "Jul",
      total: 50,
      segments: [
        { name: "ge", share: 58 },
        { name: "UOL Esporte", share: 18 },
        { name: "UOL", share: 6 },
        { name: "Folha", share: 4 },
        { name: "Outras", share: 14 },
      ],
    },
    {
      month: "Ago",
      total: 104,
      segments: [
        { name: "Band Esportes", share: 64.4 },
        { name: "Placar", share: 18.3 },
        { name: "UOL Esporte", share: 11.5 },
        { name: "ge", share: 5.8 },
      ],
    },
    {
      month: "Set",
      total: 71,
      segments: [
        { name: "Placar", share: 63.4 },
        { name: "ge", share: 22.5 },
        { name: "UOL Esporte", share: 14.1 },
      ],
    },
    {
      month: "Out",
      total: 37,
      segments: [
        { name: "Placar", share: 45.9 },
        { name: "ge", share: 40.5 },
        { name: "UOL Esporte", share: 13.5 },
        { name: "Outras", share: 0.1 },
      ],
    },
    {
      month: "Nov",
      total: 39,
      segments: [
        { name: "Placar", share: 51.3 },
        { name: "ge", share: 38.5 },
        { name: "UOL Esporte", share: 10.3 },
      ],
    },
  ],
  overlap: {
    strict: 17,
    withAncelotti: 14,
    byMonth: [
      { month: "Jul", count: 3 },
      { month: "Ago", count: 0 },
      { month: "Set", count: 8 },
      { month: "Out", count: 3 },
      { month: "Nov", count: 3 },
    ],
  },
  bridges: {
    total2030: 34,
    links2026: 7,
    share2030: "11,3%",
  },
} as const;

export const credits = {
  ficha: [
    { label: "Título", value: "À Procura da Estrela" },
    { label: "Projeto", value: "Novo Ciclo" },
    { label: "Formato", value: "Série editorial digital" },
    { label: "Temporada", value: "01" },
    { label: "Período", value: "05/07/2026 a 29/11/2026" },
    { label: "Gênero", value: "Esporte · Documental · Dados" },
  ],
  tech: [
    { label: "Projeto digital", value: "Novo Ciclo" },
    { label: "Experiência", value: "Wrapped 2026" },
    { label: "Desenvolvimento", value: "Next.js · TypeScript · Tailwind CSS" },
    {
      label: "Dados e análise",
      value: "Scripts próprios de extração, deduplicação e investigação editorial",
    },
  ],
  sources:
    "ge · Placar · Band Esportes · UOL Esporte · Outras fontes presentes na base monitorada.",
} as const;
