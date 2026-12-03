---
title: 12-Dataset-Historico-e-Refinamento-de-Temas

---

# 12 — Dataset Histórico e Refinamento de Temas

## Objetivo

Este documento consolida o trabalho de construção do **dataset histórico** do Novo Ciclo e da **análise exploratória de temas** realizada sobre o período DNC.

O objetivo da etapa é produzir a base de dados para a geração do **"Novo Ciclo Wrapped"** — inspirado conceitualmente no Spotify Wrapped — e, nesta primeira fase, **extrair e organizar todos os dados disponíveis** sem fazer classificação semântica, análise de sentimento, ranking de pessoas ou geração do Wrapped.

Este documento é a versão persistida (e legível) dos dados gerados por:

* `scripts/extract_dataset.py` → `data/dataset.json`, `data/daily_posts.csv`, `data/reference_news.csv`
* `scripts/refine_themes.py` → `data/themes_dnc.json`

Nenhum conteúdo de `content/` é alterado por estes scripts.

---

# Dataset Histórico

## Escopo e Classificação de Período

* **Janela histórica:** 05/07/2026 → 11/08/2026 (período DNC completo disponível).
* **Início do ciclo:** 05/07/2026 — data da eliminação da Seleção Brasileira na Copa do Mundo de 2026.
* **Classificação de período** (apenas adiciona o campo `period`; não altera dados originais):
  * **ANC** = 05/07/2026 até 10/07/2026.
  * **DNC** = 11/07/2026 em diante.

## Arquivos gerados

| Arquivo | Conteúdo |
| --- | --- |
| `data/dataset.json` | Lista completa de posts, preservando frontmatter integral + `body` + campos derivados (`file`, `date`, `period`). Não descarta nenhum campo. |
| `data/daily_posts.csv` | Uma linha por post, com todos os campos do frontmatter, campos derivados e `body`. Listas (`categorias`, `tags`) e objetos (`noticia_destaque`, `noticias_referencia`) serializados em JSON. |
| `data/reference_news.csv` | Uma linha por notícia (destaque e referências), com todos os campos existentes e campos derivados (`post_date`, `period`, `role`, `reference_index`). |
| `data/themes_dnc.json` | Resultado do refinamento temático (ver seção seguinte). |

## Repro­du­ti­bilidade

* `python3 scripts/extract_dataset.py` — **idempotente**: re-executar apenas sobrescreve os arquivos de dados (verificado por hash idêntico em re-execução).
* `python3 scripts/refine_themes.py` — gera `data/themes_dnc.json` a partir de `data/dataset.json`.
* O parsing YAML usa `node + js-yaml` (dependência já presente em `node_modules`), garantindo fidelidade nos scalars complexos (`>-`, `|-`, `|2-`, aspas).

---

# Auditoria dos Dados

## Visão geral

| Item | Valor |
| --- | --- |
| Dias no histórico | **33** |
| Primeira data | **2026-07-05** (`content/2026/07/05.mdx`) |
| Última data | **2026-08-11** (`content/2026/08/11.mdx`) |
| Posts ANC | **6** |
| Posts DNC | **27** |
| Datas sem arquivo | **5**: `2026-07-21`, `2026-07-26`, `2026-07-31`, `2026-08-01`, `2026-08-02` |
| Total de notícias | **148** (31 destaques + 117 referências) |
| Média de referências/dia | **3,55** (geral) / **3,85** (apenas DNC); mediana 2; min 0; máx 12 |

> **Observação sobre datas ausentes:** 07/21 e 07/26 nunca foram publicados. 07/31, 08/01 e 08/02 foram criados e posteriormente **removidos** do repositório como off-topic (não existem nem no remote, nem localmente).

## Fontes (13 distintas)

| Fonte | Notícias |
| --- | --- |
| Band Esportes | 53 |
| ge | 35 |
| Placar | 32 |
| UOL Esporte | 16 |
| UOL | 3 |
| Folha | 2 |
| O Globo | 1 |
| Estadão | 1 |
| Portal Manaós | 1 |
| Brasil 247 | 1 |
| O Tempo | 1 |
| BBC | 1 |
| Exame | 1 |

## Campos do frontmatter (presença nos 33 posts)

| Campo | Presença |
| --- | --- |
| `id`, `data`, `slug`, `titulo`, `resumo`, `tempo_de_leitura` | 33/33 (obrigatórios) |
| `subtitulo` | 32/33 → **opcional** (ausente em `07/25`) |
| `noticia_destaque` | 31/33 → **opcional** (ausente em `07/22`, `07/25`) |
| `noticias_referencia` | 30/33 → **opcional** (ausente em `07/24`, `07/25`, `07/30`) |
| `categorias` / `tags` | 28/33 → **opcionais** (ausentes em `07/07`, `07/08`, `07/09`, `07/10`, `07/13`) |

## Campos das notícias (presença nas 148 notícias)

| Campo | Presença |
| --- | --- |
| `id`, `titulo`, `resumo_original`, `url`, `fonte`, `data_publicacao`, `idioma`, `data_coleta` | 148/148 (obrigatórios) |
| `thumbnail` | 102/148 → **opcional** (ausente em Placar e em vários UOL da fase RSS) |
| `subtitulo` | 17/148 → **opcional** (só a partir de 07/18) |
| `autor`, `data` | não presentes |

## Inconsistências estruturais identificadas

1. **Esquema duplo de `categorias`/`tags`:** presentes e vazias em 28 posts, ausentes em 5; nunca preenchidas em nenhum arquivo.
2. **Posts sem nenhuma notícia:** `07/22.mdx` (body vazio) e `07/25.mdx` (titulo/resumo vazios, body vazio).
3. **Posts com destaque mas sem referências:** `07/14`, `07/15`, `07/17`, `07/23`, `07/24`, `07/27`, `07/30`.
4. **`noticias_referencia` ausente vs. vazia:** ausente em 07/24, 07/25, 07/30; presente porém `[]` em 07/14, 07/15, 07/17, 07/22, 07/23, 07/27.
5. **`data_publicacao` com formatos mistos:** 89 variações — RFC2822 em inglês e português, sufixos `-0000`/`-0300`/`GMT`, com/sem aspas. Preservado como texto original no CSV.
6. **HTML cru (do RSS) em `resumo_original`:** 24 notícias em 15 arquivos (07/14→07/20, 07/28→07/30, 08/03→08/06, 08/10→08/11) contêm `<img src=…>`.
7. **`thumbnail` por fonte:** presente em ge/Band, ausente em vários Placar/UOL da fase RSS.

## Consistências verificadas (positivas)

* `id` = `data` em 33/33 posts.
* `slug` = `data` formatado em 33/33 posts.
* Nenhum id de notícia duplicado; nenhuma notícia sem `id`.
* 0 arquivos não processados; 0 erros no script.

---

# Análise Exploratória — Hipóteses Iniciais

Foi analisado o corpus do DNC: títulos, subtítulos, resumos, notícias de referência, nomes de pessoas, organizações, competições, clubes e assuntos recorrentes.

Veredito das hipóteses iniciais:

| Hipótese | Veredito |
| --- | --- |
| Carlo Ancelotti | **Confirmada** — tema-âncora do começo do DNC. |
| FIFA | **Confirmada e ampliada** — não é "FIFA" genérico, é a crise Infantino-FFE de agosto. |
| Jogadores da Seleção | **Reformulada** → "Mercado de transferências": o motor é a janela, não o jogador em si. |
| CBF | **Absorvida** pelo cluster Seleção/Ancelotti — não é um tema autônomo. |
| Reconstrução / nova geração | **Confirmada** como sub-identidade do cluster Seleção. |
| *(novo)* Pós-Copa imediato | **Descoberto** — final Argentina x Espanha e legado do Mundial; ausente das hipóteses. |

---

# Refinamento dos Grandes Temas (DNC)

## Método

* Fonte: `data/dataset.json` (129 notícias do DNC).
* Cada notícia é classificada com **TF-IDF + termos-semente validados na primeira passada**.
* Correções metodológicas aplicadas:
  1. Remoção do termo genérico `fifa` do cluster FIFA (superestimava falsos positivos na Copa).
  2. Classificação baseada apenas no texto da própria notícia (o texto do post contaminava notícias individuais em dias mistos de agosto).
* Saída: `data/themes_dnc.json` — tema atribuído por notícia (com score, confiança, overlap), estatísticas, matriz de sobreposição e notícias representativas.

## Clusters encontrados (4 grandes temas)

### F — Crise FIFA / caso Infantino

| Item | Valor |
| --- | --- |
| Posts relacionados | 10/27 |
| Notícias relacionadas | **42** (32,6% das 129) |
| Principais pessoas | Infantino (62 ocorrências), Blatter |
| Principais organizações | FIFA, FFE, FIFA Forward, UEFA, CONCACAF, AFC, CAF, FIFPro |
| Principais palavras/conceitos | crise, renúncia, reeleição, boicote, desculpas, carta conjunta, sindicato, ingovernável, venda de ações |
| Maior intensidade | **08/03** (9 notícias/dia); arco 28/07 → 11/08 |
| Notícias representativas | "Uefa, Concacaf e AFC divulgam carta conjunta contra Infantino" (08/10); "Sindicato dos jogadores pede mudanças na Fifa" (08/06); "Fifa pede desculpas após escândalo FFE" (08/05) |
| Por que é um grande tema | Monopolizou os 9 posts de agosto; crise de governança multilateral com forte densidade noticiosa. **Mais isolado dos demais clusters.** |

### M — Mercado da bola / janela de transferências

| Item | Valor |
| --- | --- |
| Posts relacionados | 12/27 |
| Notícias relacionadas | **45** (34,9% das 129) |
| Principais pessoas | Endrick (68), Vini Jr. (49+11), Fabinho, Bruno Guimarães, Mourinho |
| Principais organizações | Real Madrid, Roma, Arsenal, Aston Villa, Liverpool, Al-Ittihad, Galatasaray, Lyon |
| Principais palavras/conceitos | renovação, empréstimo, contrato, proposta, camisa 9, livre no mercado, janela |
| Maior intensidade | **08/10** (8 notícias/dia); arco 03/08 → 11/08 |
| Notícias representativas | "Real Madrid muda postura e clareia cenário por renovação com Vini Jr" (08/05); "Endrick é monitorado pela Roma" (08/03); "'Se queda': Vinicius Junior renova com o Real Madrid" (08/06) |
| Por que é um grande tema | Maior volume noticioso do DNC; gira em torno de brasileiros da Copa 2026, conectando o legado do Mundial ao novo ciclo. |

### S — Reconstrução da Seleção / era Ancelotti-CBF

| Item | Valor |
| --- | --- |
| Posts relacionados | 12/27 |
| Notícias relacionadas | **16** (12,4% das 129) |
| Principais pessoas | Carlo Ancelotti (60), Rodrigo Caetano, Neymar, Estêvão |
| Principais organizações | CBF, Seleção Brasileira, Granja Comary, seleções de base |
| Principais palavras/conceitos | novo ciclo, amistosos, convocação, comissão técnica, planejamento, promessas, meio-campistas, Copa América, Eliminatórias, Olimpíada 2028 |
| Maior intensidade | 12/07 e 28/07 (começo e fim de julho) |
| Notícias representativas | "Ancelotti retorna ao Brasil e inicia planejamento para amistosos" (07/28); "Seleção fará amistosos em Austrália, Índia e Singapura" (07/29); "CBF traça objetivos da Seleção até 2030" (07/14) |
| Por que é um grande tema | Tema-âncora do Novo Ciclo; narrativa editorial dominante no início do DNC (11–15/07). |

### C — Pós-Copa imediato / final e legado do Mundial

| Item | Valor |
| --- | --- |
| Posts relacionados | 11/27 |
| Notícias relacionadas | **21** (16,3% das 129) |
| Principais pessoas | Messi, Kane, Rodri, Enzo Fernández, Bellingham, Pickford, Pelé, Scaloni |
| Principais organizações | Argentina, Espanha, Inglaterra, França (seleções); MLS, Zenit |
| Principais palavras/conceitos | final, prorrogação, gol mais bonito, camisa de Pelé, Supercopa da Europa, Copa América |
| Maior intensidade | **07/19** (final, 4 notícias/dia); janela 16/07 → 27/07 |
| Notícias representativas | "Final da Copa vai para prorrogação pela quinta vez" (07/19); "Copa 2026 foi a Copa dos protagonistas? Checamos" (07/20); "Camisa de Pelé vendida por R$ 26,7 milhões" (07/17) |
| Por que é um grande tema | Ocupa a janela 16–27/07, fechando o arco competitivo do Mundial e seu legado simbólico. |

## Sobreposições entre temas

17 de 129 notícias têm 2+ clusters ativos (≥20% de peso):

| Par | Notícias | Exemplo |
| --- | --- | --- |
| M ↔ S | 8 | Jogadores da Seleção no mercado; Ancelotti pedindo meio-campistas |
| M ↔ C | 7 | "Endrick vira alvo de clubes da Espanha" depois da Copa |
| F ↔ S | 1 | Presidente da CBF contra projeto de Infantino (08/05) |
| F ↔ M | 1 | Concorrentes de Infantino + Vini (08/10) |
| S ↔ C | 1 | — |
| F ↔ C | 1 | Inglaterra retira apoio a Infantino (08/03) |

**F é o cluster mais isolado**, e os arcos de agosto (F e M) coexistem nos posts e competem pela atenção diária.

## Linha do tempo do tema dominante

* Julho: **S** (11–15) → **C** (16–20, final) → **S** (24, 28–30)
* Agosto: **F** domina 03–06; **M** cresce a partir de 07; **F+M** disputam 10–11/08.

---

# Próximas Etapas

1. **Definir os 3–5 temas finais do Wrapped** a partir dos 4 clusters identificados (decisão editorial).
2. **Classificação temática por post** — atribuir tema a cada um dos 33 dias (orçamento para posts mistos).
3. **Classificação semântica / análise de sentimento** — ainda não realizada.
4. **Ranking de pessoas** (Ex.: nomes mais citados por tema).
5. **Seleção das melhores notícias** por tema.
6. **Geração do Wrapped** (novo recurso/rota).

Etapas fora do escopo até nova decisão:

* Alteração do conteúdo existente do site (`content/`).
* Classificação de conteúdos por sentimento.
* Geração do Wrapped em produção.