# Investigação editorial e temporal — Novo Ciclo Wrapped 2026

**Recorte:** 05/07/2026 a 29/11/2026 (148 dias)
**Base:** 100 capítulos válidos, 353 menções, 301 notícias únicas, 13 fontes
**Status:** investigação concluída. Nenhuma alteração de site, `content/` ou dataset.

> Este documento responde a uma pergunta editorial: **qual história os dados contam sobre os primeiros meses do Novo Ciclo?** Ele não é um relatório estatístico neutro. Separa o que é contagem do que é interpretação e indica, em cada conclusão, os registros que a sustentam.

---

## Sumário

1. [Resumo executivo](#1-resumo-executivo)
2. [Como ler os números](#2-como-ler-os-números)
3. [Limitações, vieses e inconsistências](#3-limitações-vieses-e-inconsistências)
4. [Base e reprodutibilidade](#4-base-e-reprodutibilidade)
5. [A. Evolução dos protagonistas](#a-evolução-dos-protagonistas)
6. [B. Evolução dos temas](#b-evolução-dos-temas)
7. [C. As histórias mais importantes](#c-as-histórias-mais-importantes)
8. [D. Curiosidades e descobertas](#d-curiosidades-e-descobertas)
9. [Recomendações editoriais para o Wrapped](#recomendações-editoriais-para-o-wrapped)
10. [Apêndice: consultas e arquivos](#apêndice-consultas-e-arquivos)

---

## 1. Resumo executivo

- **O ano tem três atos, não seis temas paralelos.** Julho é o fim de um ciclo e o começo da reconstrução no mesmo dia (05/07). Agosto é sequestrado pela crise da FIFA. Setembro é a reconstrução em estado puro. Outubro é o mercado. Novembro é a nova geração dividindo espaço com o mercado.
- **A reconstrução é o tema do ano:** 91 das 301 notícias únicas (30,2%) e o tema dominante em três dos cinco meses (julho, setembro e novembro). Nenhum outro tema lidera mais de um mês.
- **Ancelotti é o protagonista do ano:** 85 notícias únicas (28,2%), presente em 43 dos 100 capítulos. Mas sua trajetória tem um buraco: cai de 36,0% do noticiário em julho para 6,7% em agosto e salta para 46,5% em setembro (+39,8 pontos percentuais, a maior alta do período).
- **A crise da FIFA é um mês, não um ano:** 46 das 62 notícias do tema (74,2%) estão em agosto. Infantino tem 39 notícias em agosto, zero em outubro e duas em novembro. É o maior ciclo de aparição e desaparecimento do ano.
- **A nova geração não é um tema separado da reconstrução — é o rosto humano dela.** São 17 notícias com sobreposição real entre os dois temas (não 81, como sugere a contagem frouxa). Em 14 dessas 17, Ancelotti aparece. A notícia de 13/11 tem pontuação 19–19 entre os dois temas.
- **O campo é o tema menos coberto:** 25 notícias únicas (8,3%), apesar de a Seleção ter feito cinco amistosos no período. O Wrapped não deve fingir que o ano foi sobre futebol jogado; foi sobre expectativa, bastidor e mercado.
- **A agenda de cada mês tem dono:** julho é 58,0% ge; agosto é 64,4% Band Esportes; setembro é 63,4% Placar. O tema dominante de cada mês acompanha a fonte que mais publicou — com uma exceção: em outubro, Placar e ge empatam no tema líder (6 a 6). Isso não invalida a leitura, mas obriga a frase “a imprensa cobriu” em vez de “o país viveu”.
- **A duplicação é alta e mensurável:** 353 menções correspondem a 301 notícias (52 repetições, 14,7%). Quem contar menções vai superestimar Ancelotti, Infantino e a crise da FIFA.
- **Neymar sai de cena sem despedida:** 11 notícias, concentradas em julho (6) e setembro (5), nenhuma em outubro ou novembro. A última menção é 29/09. O “fim de um ciclo” tinha um nome — e ele desapareceu do dataset antes do fim do ano.

---

## 2. Como ler os números

Toda estatística deste documento usa uma das três unidades abaixo. Elas não são intercambiáveis.

| Unidade | Definição | Para que serve | Cuidado |
|---|---|---|---|
| **Menção** | Cada slot de notícia em um capítulo (`noticia_destaque` ou `noticias_referencia[i]`) | Mede intensidade de publicação | Conta a mesma notícia várias vezes se ela reaparece |
| **Notícia única** | Notícia deduplicada por URL canônica (host + path, sem query string) | Mede a diversidade real de assuntos | Ainda pode ter títulos diferentes para a mesma URL |
| **Dia com presença** | Data de capítulo em que a pessoa/tema aparece | Mede constância, não volume | Um dia pode ter 1 ou 10 notícias |

- **Atribuição temporal:** a notícia única é atribuída ao **primeiro capítulo** em que aparece. Se o mesmo link reaparece em 05/08, 06/08 e 07/08, ele conta uma vez, em 05/08. Isso evita que a repetição infle o mês.
- **Normalização mensal:** como os meses têm volumes muito diferentes (50, 104, 71, 37 e 39 notícias únicas), toda comparação usa **participação percentual do mês** (`notícias da pessoa/tema no mês ÷ notícias únicas do mês`). Números absolutos aparecem sempre acompanhados do denominador.
- **Classificação temática:** cada notícia recebe **um** tema (o de maior pontuação por palavras-semente). Isso é uma simplificação: uma notícia sobre a convocação de um jovem pode ser “reconstrução” ou “nova geração” dependendo de uma palavra. Para medir sobreposição real, este documento usa uma regra estrita: os dois temas analisados precisam ser os **dois maiores** da notícia, e o menor precisa ter pontuação ≥ 50% do maior e ≥ 2 pontos. Sem essa regra, 212 notícias “tocam” mais de um tema — um número inútil.
- **Presença de pessoa:** significa que o nome (ou alias) aparece no título, subtítulo ou resumo. **Não significa protagonismo.** Uma notícia sobre Fabinho pode citar Ancelotti de passagem. Os rankings medem **presença**, não centralidade.
- **Fonte:** o campo `fonte` do dataset. “UOL” e “UOL Esporte” são fontes distintas no dado original e foram mantidas separadas.

---

## 3. Limitações, vieses e inconsistências

Esta seção vem antes das conclusões de propósito. Várias leituras fortes deste documento dependem de saber o que os dados **não** dizem.

### 3.1 Duplicação: 353 menções ≠ 353 notícias

- 353 slots → **301 notícias únicas** por URL canônica.
- 52 slots são repetição (14,7%). **43 notícias** aparecem em mais de um capítulo; uma aparece 4 vezes.
- 99 destaques no nível de slot, mas **96 notícias únicas** com papel de destaque.
- A URL `ge.globo.com/.../jogo/14-11-2026/japao-brasil.ghtml` é usada **4 vezes** com títulos diferentes: página de serviço em 06/11, página de serviço em 14/11, resultado em 15/11 e repetição do resultado em 16/11. É o caso mais grave.
- Nos 353 slots há 303 títulos únicos para 301 URLs: a URL do jogo Japão x Brasil usa **4 títulos** (página de serviço em 06/11 e 14/11, resultado em 15/11 e repetição em 16/11), e o preview de Brasil x Austrália aparece em **duas URLs diferentes** com o mesmo título (24/09 e 29/09).

**Consequência:** todos os rankings deste documento usam notícias únicas. Quem usar as 353 menções vai encontrar Ancelotti com 99, Vini Jr. com 69 e Infantino com 52; os números deduplicados são 85, 59 e 45.

### 3.2 Classificação single-label por palavras-semente

- O classificador escolhe **um** tema por notícia, com base em termos do título, subtítulo e resumo.
- Isso subestima temas que aparecem de passagem e superestima o tema com vocabulário mais óbvio. Exemplo: “Ancelotti renova Seleção e reduz média de idade” é classificado como **nova geração** (2 pontos) e não como reconstrução (1 ponto), embora seja a conclusão do arco de reconstrução.
- A seção B usa a matriz single-label para medir **agenda**, e a regra estrita de sobreposição para medir **conexão**. As duas leituras convivem, mas não devem ser somadas.

### 3.3 O viés de fonte é o maior risco deste dataset

A fonte que mais publicou muda radicalmente a cada mês. Isso confunde “o que aconteceu” com “o que foi crawleado”.

| Mês | Notícias únicas | Fonte dominante | Participação | Efeito no tema do mês |
|---|---:|---|---:|---|
| Julho | 50 | ge | 58,0% | ge concentra o pós-Copa e a reconstrução |
| Agosto | 104 | Band Esportes | 64,4% | Band publica 36 das 46 notícias de crise da FIFA |
| Setembro | 71 | Placar | 63,4% | Placar publica 27 das 36 notícias de reconstrução |
| Outubro | 37 | Placar | 45,9% | equilíbrio maior entre Placar (17) e ge (15) |
| Novembro | 39 | Placar | 51,3% | Placar (20) e ge (15) dividem a agenda |

- **Band Esportes** tem 67 notícias únicas, **todas em agosto** (primeira em 03/08). Não há uma única notícia da Band antes ou depois. A “crise da FIFA” é 58,1% Band (36 de 62).
- **ge** tem apenas **1 notícia** classificada como crise da FIFA em todo o período. Para o ge, a crise simplesmente não foi pauta.
- **Placar** responde por 41 das 91 notícias de reconstrução (45,1%) e por 45 das 71 de setembro (63,4%).

**Interpretação, não fato:** a curva temática mede a agenda da imprensa monitorada, não a agenda nacional. É legítimo dizer “a crise da FIFA dominou as manchetes esportivas em agosto”; não é legítimo dizer “a crise da FIFA dominou o país em agosto” com esta base.

### 3.4 Presença de nome ≠ protagonismo

O casamento de entidades encontra “Carlo Ancelotti” em notícias sobre Fabinho e sobre Maldini, porque o resumo cita o técnico. Isso infla levemente a presença de Ancelotti em agosto (7 notícias, incluindo duas em que ele é coadjuvante). O mesmo vale para “Real Madrid” em notícias sobre Barcelona ou Arsenal, quando o clube é apenas comparação.

**Consequência:** rankings de pessoas e clubes são **piso de presença**, não medida de centralidade. As narrativas deste documento priorizam notícias em que a pessoa é o sujeito do título.

### 3.5 Conteúdo fora do escopo e páginas de serviço

Foram identificadas **5 notícias fora do escopo** da Seleção masculina principal (1,7% das 301):

| Data | Título | Fonte |
|---|---|---|
| 07/08 | Jardine relembra final histórica entre Brasil x Espanha: “Briga de cachorro grande” | Placar |
| 01/10 | Vídeo: Arthur Elias recorda início da carreira e venda de quibe para custear time | Placar |
| 11/10 | Seleção feminina vence a Argentina em amistoso da Data Fifa em Porto Alegre | UOL Esporte |
| 17/10 | Guilherme Toldo supera número 2 do mundo e conquista o bronze na Copa do Mundo de esgrima | ge |
| 03/11 | Bastidores da Seleção sub-17 têm técnica em cima da mesa e som de Guerreiras do K-Pop | ge |

Elas **não foram removidas** do dataset. Aparecem nas contagens gerais e devem ser citadas como limitação, não silenciadas. A notícia de 03/11 é dupla: é sub-17 (dentro do universo de base) e tem conteúdo de bastidor que não é sobre a Seleção principal.

Além disso, **12 notícias (4,0%) são páginas de serviço** (“onde assistir”, “horário e escalações”, páginas de jogo). Elas são úteis para medir volume, mas não devem ser usadas como histórias no Wrapped.

### 3.6 O dataset tem 353 menções, mas só 351 classificadas

O `src/data/wrapped-2026.json` soma 351 notícias nos seis temas porque **2 notícias não têm tema**:

- 29/07 — “Alemanha quer sediar Copa do Mundo em 2038 ou 2042, diz dirigente” (UOL Esporte)
- 29/08 — “Destaque na Copa de 2022, marroquino não emplaca e vai para o 5º clube” (UOL Esporte)

Neste documento elas entram como **“outros”** (2 notícias, 0,7%). A diferença 353 − 351 = 2 é esperada, não é erro de extração.

### 3.7 Inconsistências de datas e capítulos

1. **Capítulo fantasma (22/07):** `content/2026/07/22.mdx` tem título (“FIFA Muda Regras”), subtítulo e resumo, mas **não tem corpo nem notícias**. Conta como capítulo válido, mas não gera nenhuma notícia. É por isso que há 100 capítulos e apenas 99 datas com notícias.
2. **Capítulo vazio (25/07):** `content/2026/07/25.mdx` está totalmente vazio. Foi **excluído** da análise do Wrapped, mas **não foi deletado** do site.
3. **Japão x Brasil (06/11):** o capítulo afirma que a Seleção “enfrentou o Japão em um amistoso realizado em 5 de novembro de 2026”. O jogo foi em **14/11** (o próprio capítulo de 15/11 e o de 03/10 dizem isso). O destaque de 06/11 usa a URL da página do jogo de 14/11. É um **erro de anacronismo**: uma notícia publicada antes do jogo já descreve o jogo como realizado.
4. **Singapura x Brasil:** o capítulo de 03/10 diz que o amistoso seria em **17/11**; o capítulo de 19/11 diz que foi disputado em **18/11**. A data correta não é consensual no dataset.
5. **Resultado no dia seguinte:** o capítulo de 30/09 descreve a vitória por 4 a 2 sobre a Austrália como se fosse do dia 30, mas a página do jogo é de **29/09**. O dataset publica resultados com um dia de defasagem em alguns casos.

**Consequência:** para o Wrapped, usar a data do **capítulo** como data editorial e a data do **veículo** como data do fato quando as duas divergirem. Não construir linhas do tempo com precisão de horas.

### 3.8 O que este documento não conclui

- **Não** afirma que a ausência de Ancelotti em agosto foi uma decisão estratégica. Os dados mostram queda de cobertura; a causa não está no dataset.
- **Não** afirma que a crise da FIFA foi mais importante que a Seleção. Mostra que ela foi mais **publicada** pela Band em agosto.
- **Não** afirma que Neymar se aposentou. Mostra que ele desapareceu do noticiário monitorado depois de 29/09.
- **Não** usa “fim de um ciclo” como categoria jurídica ou factual. É um enquadramento editorial recorrente nas fontes.

---

## 4. Base e reprodutibilidade

### 4.1 Arquivos de entrada

| Arquivo | Papel |
|---|---|
| `content/2026/**/*.mdx` | Fonte original dos capítulos (não alterada) |
| `data/dataset.json` | Dataset extraído: 101 posts, 353 menções |
| `src/data/wrapped-2026.json` | Análise inicial do Wrapped (referência, não editada) |
| `scripts/analyze_wrapped.py` | Classificador, entidades e análise inicial |
| `scripts/investigate_wrapped.py` | Deduplicação, evolução, sobreposições, curiosidades |

### 4.2 Como reproduzir

```bash
# a partir da raiz do projeto
TZ=UTC python3 scripts/investigate_wrapped.py
```

Saída: `data/wrapped_investigation.json` (todas as tabelas quantitativas deste documento saem dele; a seleção das 18 notícias e das 12 descobertas combina esses números com curadoria editorial, indicada caso a caso).

A sobreposição estrita reconstrução × nova geração fica em `themes.overlaps.reconstructionNewGeneration.strict` (17 notícias, com placar de cada uma).

### 4.3 Conferência rápida

```bash
python3 - <<'EOF'
import json
d = json.load(open('data/wrapped_investigation.json'))
print(d['meta'])
print(d['themes']['matrix'][0]['label'], d['themes']['matrix'][0]['dominant'])
EOF
```

### 4.4 Chaves de registro usadas nas citações

- **Capítulo:** `content/2026/MM/DD.mdx` ou `2026/MM/DD`.
- **Notícia:** URL canônica (host + path). Quando a URL original tem query string (`?source=mooh...`), ela é preservada no link, mas a deduplicação ignora a query.
- **ID de tema:** `reconstrucao`, `crise-fifa`, `mercado`, `nova-geracao`, `fim-de-ciclo`, `campo`.

---

## A. Evolução dos protagonistas

### A.1 Ranking deduplicado

Critério: notícias únicas em que a pessoa aparece; desempate por dias com presença.

| # | Protagonista | Únicas | Menções | Dias | % das 301 | Pico (mês de maior volume) | Primeira → última |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | Carlo Ancelotti | 85 | 99 | 43 | 28,2% | Setembro (33) | 05/07 → 28/11 |
| 2 | Vinícius Júnior | 59 | 69 | 43 | 19,6% | Agosto (17) | 11/07 → 29/11 |
| 3 | Endrick | 47 | 58 | 31 | 15,6% | Agosto (22) | 09/07 → 17/11 |
| 4 | Gianni Infantino | 45 | 52 | 24 | 15,0% | Agosto (39) | 03/08 → 11/11 |
| 5 | José Mourinho | 22 | 26 | 21 | 7,3% | Agosto (10) | 05/08 → 29/11 |
| 6 | Raphinha | 21 | 21 | 12 | 7,0% | Setembro (11) | 29/07 → 14/11 |
| 7 | Estêvão | 20 | 24 | 13 | 6,6% | Setembro (7) | 11/07 → 28/11 |
| 8 | Rayan | 17 | 21 | 15 | 5,6% | Setembro (6) | 29/07 → 19/11 |
| 9 | Bruno Guimarães | 17 | 17 | 12 | 5,6% | Setembro (10) | 29/07 → 14/11 |
| 10 | Bontempo | 15 | 15 | 10 | 5,0% | Setembro (9) | 09/09 → 14/11 |
| 11 | Gabriel Magalhães | 13 | 13 | 10 | 4,3% | Setembro (6) | 05/08 → 14/11 |
| 12 | Danilo | 13 | 13 | 9 | 4,3% | Setembro (11,3%) | 07/07 → 30/10 |
| 13 | Neymar | 11 | 11 | 11 | 3,7% | Julho (12,0%) | 05/07 → 29/09 |

**Clubes:** Real Madrid 60 únicas / 68 menções / 36 dias (pico agosto); Barcelona 14; Arsenal 13; Roma 12; Chelsea 10; Corinthians 9; Palmeiras 8; Cruzeiro 8.
**Competições:** Champions League 12; Copa do Mundo 2026 11; Premier League 6; Eliminatórias 5; Copa do Mundo 2030 5; Sul-Americano Sub-20 5; Copa América 4.

> **Atenção:** os números de menções são maiores que os únicos porque a mesma matéria reaparece em capítulos consecutivos. Exemplo: Infantino tem 52 menções para 45 notícias; Ancelotti tem 99 para 85.

### A.2 Evolução mensal (notícias únicas / dias com presença)

| Protagonista | Julho | Agosto | Setembro | Outubro | Novembro |
|---|---:|---:|---:|---:|---:|
| Carlo Ancelotti | 18 / 11 | 7 / 5 | 33 / 12 | 14 / 6 | 13 / 9 |
| Vinícius Júnior | 3 / 4 | 17 / 12 | 17 / 11 | 12 / 7 | 10 / 9 |
| Endrick | 4 / 4 | 22 / 15 | 8 / 5 | 10 / 5 | 3 / 2 |
| Gianni Infantino | 0 / 0 | 39 / 18 | 4 / 4 | 0 / 0 | 2 / 2 |
| José Mourinho | 0 / 0 | 10 / 10 | 3 / 3 | 5 / 4 | 4 / 4 |
| Raphinha | 1 / 1 | 0 / 0 | 11 / 6 | 7 / 4 | 2 / 1 |
| Estêvão | 2 / 2 | 0 / 0 | 7 / 4 | 6 / 3 | 5 / 4 |
| Rayan | 2 / 2 | 0 / 0 | 6 / 6 | 5 / 4 | 4 / 3 |
| Bruno Guimarães | 1 / 1 | 1 / 1 | 10 / 6 | 3 / 3 | 2 / 1 |
| Bontempo | 0 / 0 | 0 / 0 | 9 / 6 | 4 / 3 | 2 / 1 |

### A.3 Participação no mês (normalizada)

Percentual de notícias únicas do mês em que a pessoa aparece. É esta tabela que permite comparar meses de volumes diferentes.

| Protagonista | Julho (50) | Agosto (104) | Setembro (71) | Outubro (37) | Novembro (39) |
|---|---:|---:|---:|---:|---:|
| Carlo Ancelotti | 36,0% | 6,7% | 46,5% | 37,8% | 33,3% |
| Vinícius Júnior | 6,0% | 16,3% | 23,9% | 32,4% | 25,6% |
| Endrick | 8,0% | 21,2% | 11,3% | 27,0% | 7,7% |
| Gianni Infantino | 0,0% | 37,5% | 5,6% | 0,0% | 5,1% |
| José Mourinho | 0,0% | 9,6% | 4,2% | 13,5% | 10,3% |
| Raphinha | 2,0% | 0,0% | 15,5% | 18,9% | 5,1% |
| Estêvão | 4,0% | 0,0% | 9,9% | 16,2% | 12,8% |
| Bontempo | 0,0% | 0,0% | 12,7% | 10,8% | 5,1% |

### A.4 Carlo Ancelotti: o fio condutor — com um buraco em agosto

**Trajetória.** 85 notícias únicas, 99 menções, 43 dias. É o protagonista mais presente em todos os meses, exceto agosto (7 notícias, 6,7% do mês), quando é ultrapassado por Infantino (39), Endrick (22), Vini Jr. (17) e Mourinho (10).

| Mês | Únicas | Dias | % do mês | O que explica |
|---|---:|---:|---:|---|
| Julho | 18 | 11 | 36,0% | Eliminação, continuidade até 2030, calendário, retorno ao Brasil |
| Agosto | 7 | 5 | 6,7% | Planejamento e observação; a pauta é FIFA e mercado. Ao menos duas das 7 são citações de passagem |
| Setembro | 33 | 12 | 46,5% | Primeira convocação (09/09), amistosos, coletivas, debate sobre o time |
| Outubro | 14 | 6 | 37,8% | Treino aberto, lista de novembro, convocação de 30/10 |
| Novembro | 13 | 9 | 33,3% | Renovação, Sub-20, lesão de Rayan, derrota para o Japão, críticas |

**Picos e vales com notícias concretas:**

- **Pico de setembro (46,5%).** A primeira convocação pós-Copa (09/09) é o dia com **9 notícias de Ancelotti** e 11 menções no capítulo. O ge publica “Convocação de Ancelotti traz ruptura sem fazer revolução”; o Placar publica “Convocação de Ancelotti tem nove remanescentes da Copa 2026” e “Bronca de Nistelrooy e 3ª divisão de SP moldaram surpresa de Ancelotti”. O assunto se prolonga até 30/09, com a análise do meio-campo e a polêmica dos pênaltis.
- **Vale de agosto (6,7%).** Não há convocação, não há jogo e a pauta é tomada pela FIFA. As 7 notícias são, em boa parte, de contexto: saída de Fabinho, pedido de Mourinho por Endrick, viagem a Londres no fim do mês.
- **Outubro tem a maior fatia de Ancelotti dentro do tema reconstrução:** 10 das 12 notícias do mês (83,3%) citam o técnico. O tema encolhe, mas ele ocupa quase todo o espaço que sobra.
- **Novembro (33,3%)** mistura renovação e pressão: “Ancelotti renova Seleção e reduz média de idade em quase seis anos” (14/11), “Ancelotti elogia nova geração” (10/11) e “Romário volta a atacar trabalho de Ancelotti” (17/11).

**Relação com a reconstrução.** Ancelotti aparece em **53 das 91 notícias de reconstrução (58,2%)**. A presença é mais forte em julho (14/21 = 66,7%) e outubro (10/12 = 83,3%), e mais fraca em agosto (4/10 = 40,0%), justamente quando o tema é menor. Ele não é apenas o tema; é o **operador** do tema. Quando a reconstrução volta em setembro, ele volta junto.

### A.5 Vini Jr. e Endrick: mesma camisa, meses opostos

**Presença total.** Vini Jr. tem 59 notícias únicas (19,6%), 69 menções e 43 dias — empatado com Ancelotti em constância. Endrick tem 47 (15,6%), 58 menções e 31 dias.

**De que assunto eles vivem:**

| Jogador | Mercado | Nova geração | Reconstrução | Campo | Fim de ciclo |
|---|---:|---:|---:|---:|---:|
| Vini Jr. | 25 (42,4%) | 19 (32,2%) | 11 (18,6%) | 3 (5,1%) | 1 (1,7%) |
| Endrick | 23 (48,9%) | 12 (25,5%) | 7 (14,9%) | 3 (6,4%) | 2 (4,3%) |

Para os dois, o **mercado é o maior tema individual** — mas, somados, os temas de Seleção ainda são a maioria (34 de 59 para Vini; 24 de 47 para Endrick). Isso é uma descoberta editorial importante: a cobertura dos dois jovens craques é dominantemente sobre clube, contrato e empréstimo, não sobre a amarelinha.

**Trajetórias opostas:**

- **Vini Jr. sobe quase sem interrupção:** 6,0% em julho → 16,3% em agosto → 23,9% em setembro → **32,4% em outubro** (maior participação) → 25,6% em novembro. O pico de outubro coincide com a expulsão contra o Villarreal, a defesa pública de Mourinho e a 17ª posição na Bola de Ouro.
- **Endrick oscila e despenca:** 8,0% em julho → 21,2% em agosto → 11,3% em setembro → **27,0% em outubro** (pico de participação) → **7,7% em novembro**. Agosto concentra o maior volume (22 notícias), a novela da camisa 9 e do empréstimo; outubro tem a maior participação, com a virada contra a Roma e o aceite ao Milan; a queda de novembro é a ausência de notícias de campo — o que sobra é mercado (17/11).

**Coocorrência:** aparecem juntos em **12 notícias únicas** (em 8 datas), mas apenas **2 em agosto** — o mês de maior volume dos dois. Ou seja: eles disputam o mesmo espaço, não o dividem. As 12 estão em `data/wrapped_investigation.json` → `curiosities.personCooccurrence` e incluem:

- 10/08 — “A pedido de Mourinho, Real Madrid deseja manter Endrick e afasta possível transferência” (mercado)
- 12/08 — “Real Madrid vence em 1º amistoso com Vini Jr e Endrick como titulares” (nova geração)
- 24/09 — “Raphinha assume camisa 10 da Seleção e Endrick veste a 9 em amistosos” (nova geração)
- 14/10 — “Melhor em campo na virada do Real Madrid, Endrick deixa futuro em aberto” e “Vini Jr reclama de suspensão e faz autocrítica” (mercado, mesmo dia, notícias distintas)

### A.6 Outros protagonistas: quem surge, quem some, quem fica

**Gianni Infantino — o meteoro.** 45 notícias, 24 dias, 39 em agosto (86,7% do total dele e 37,5% do mês). Fica **12 dias consecutivos** no noticiário (03–14/08), a maior sequência de qualquer personagem. Depois: 4 em setembro, **zero em outubro**, 2 em novembro (candidatura de Toshima e intimação do Congresso dos EUA). É o caso mais claro de “dominou um período e praticamente desapareceu”.

**José Mourinho — o coadjuvante que virou protagonista.** 22 notícias, 21 dias, presente de 05/08 a 29/11. Não é protagonista do ano, mas é o **pivô** de duas novelas: a permanência de Endrick em agosto e a defesa de Vini Jr. em outubro/novembro. 19 das 22 notícias o associam ao Real Madrid. É o personagem de maior volume que começa em agosto e termina em novembro sem sumir; Martinelli (10), Gabriel Magalhães (13) e João Pedro (7) também mantêm presença mensal, mas com menos espaço.

**Raphinha, Estêvão, Rayan e Bruno Guimarães — a geração de setembro.** O maior volume dos quatro está em setembro (11, 7, 6 e 10 notícias), mas a maior **participação no mês** é outubro para Raphinha (18,9%), Estêvão (16,2%) e Rayan (13,5%) — num mês de apenas 37 notícias, eles pesam mais. Bruno tem pico nos dois critérios em setembro (14,1%). Todos continuam até novembro. Raphinha, Rayan e Bruno estreiam entre 29/07 e 09/09; Estêvão já aparecia desde 11/07, mas só decola em setembro. Raphinha tem 21 notícias em 12 dias (a maior densidade entre os jogadores destacados nesta seção); Estêvão tem 20 em 13; Rayan, 17 em 15; Bruno, 17 em 12.

**Bontempo — a aparição curta e intensa.** Primeira notícia em 09/09, 9 em setembro (12,7% do mês), 4 em outubro, 2 em novembro. Em 10 dias de presença, entra em 15 notícias. É o exemplo perfeito de “estreia que vira assunto” para o Wrapped.

**Neymar — a saída sem despedida.** 11 notícias, 11 dias, todas em julho (6) e setembro (5). Última menção: 29/09. Depois disso, **zero em outubro e novembro**. A notícia de 05/07 (“Neymar indica fim de ciclo: ‘Agora acabou’”) é o começo e o fim do personagem no dataset.

**Danilo — o veterano que fica pelo caminho.** 13 notícias, 9 dias, última em 30/10. Em setembro tem 8 notícias (11,3% do mês), impulsionado pela ausência de Alisson e pela disputa de posição. Em novembro, zero.

### A.7 Cinco descobertas da seção A

**A-1. O ano de Ancelotti tem um buraco em agosto — e isso é narrativo, não estatístico.**
Ele cai de 36,0% (julho) para 6,7% (agosto) — a segunda maior queda entre meses consecutivos de qualquer protagonista (−29,3 p.p., atrás apenas de Infantino, −31,9) — e volta a 46,5% em setembro (+39,8 p.p., a maior alta do ano). As notícias que sustentam: 14/07 (CBF traça objetivos), 03/08 (primeira notícia de mercado, sem Ancelotti como sujeito), 09/09 (primeira convocação), 30/09 (análise do meio-campo).
**Leitura:** a ausência não é sumiço; é o intervalo entre a eliminação e a primeira lista. O Wrapped pode transformar esse vazio em silêncio visual.

**A-2. Vini Jr. e Endrick não são uma dupla narrativa; são dois relógios diferentes.**
Vini sobe de 6,0% para 32,4% entre julho e outubro; Endrick sobe a 21,2% em agosto, cai a 11,3% em setembro, sobe a 27,0% em outubro e cai a 7,7% em novembro. Coocorrem em 12 notícias, mas só 2 em agosto.
**Leitura:** o Wrapped deve mostrá-los em dois eixos, não em uma dupla. A frase “a dupla do Real” é editorial, não estatística.

**A-3. Infantino é o desaparecimento mais abrupto do ano.**
39 notícias em agosto, 0 em outubro. Nenhum outro protagonista com mais de 30 notícias tem um mês zerado. A sequência de 12 dias (03–14/08) é a maior do dataset.
**Leitura:** é o “desaparecimento” mais forte do ano e um ótimo momento de Wrapped: “Em outubro, ele simplesmente não estava lá.” **Ressalva:** Neymar (11 notícias) também tem meses zerados — agosto, outubro e novembro —, mas em volume muito menor e sem voltar depois de setembro.

**A-4. A nova geração chega em setembro, não em julho.**
Em julho, o tema tem 0 notícias. Em agosto, 14 (13,5%), quase todas sobre jovens brasileiros no mercado europeu — cinco com o Real Madrid no centro. A primeira notícia especificamente sobre um jovem convocado para a Seleção é 09/09 (Jair Cunha). Em setembro, o tema tem 13 notícias (18,3%); em novembro, 8 (20,5%, o pico).
**Leitura:** a “nova geração” não é o começo do ciclo; é a consequência dele. O Wrapped deve apresentá-la depois da reconstrução, não antes.

**A-5. Neymar desaparece sem notícia de despedida.**
11 notícias em 11 dias, concentradas em julho (6) e setembro (5), nenhuma em outubro/novembro. A última é 29/09 (“Raphinha é favorito para herdar braçadeira de capitão”). Não há uma matéria que diga “Neymar não será mais convocado”.
**Leitura:** o fim de um ciclo não teve anúncio; teve ausência. É uma das imagens mais fortes para o Wrapped — e exige cuidado para não afirmar aposentadoria.

---

## B. Evolução dos temas

### B.1 Matriz tema × mês (notícias únicas e participação)

Cada célula: **notícias únicas (percentual do mês)**. O total por tema está na última coluna; a participação anual, na penúltima.

| Tema | Julho (50) | Agosto (104) | Setembro (71) | Outubro (37) | Novembro (39) | Total | % das 301 |
|---|---:|---:|---:|---:|---:|---:|---:|
| A reconstrução de Ancelotti | 21 (42,0%) | 10 (9,6%) | 36 (50,7%) | 12 (32,4%) | 12 (30,8%) | **91** | **30,2%** |
| A crise na FIFA | 3 (6,0%) | 46 (44,2%) | 6 (8,5%) | 2 (5,4%) | 5 (12,8%) | **62** | **20,6%** |
| O mercado e os clubes | 0 (0,0%) | 30 (28,8%) | 2 (2,8%) | 13 (35,1%) | 10 (25,6%) | **55** | **18,3%** |
| A nova geração | 0 (0,0%) | 14 (13,5%) | 13 (18,3%) | 3 (8,1%) | 8 (20,5%) | **38** | **12,6%** |
| O fim de um ciclo | 21 (42,0%) | 2 (1,9%) | 3 (4,2%) | 2 (5,4%) | 0 (0,0%) | **28** | **9,3%** |
| O campo e os resultados | 4 (8,0%) | 1 (1,0%) | 11 (15,5%) | 5 (13,5%) | 4 (10,3%) | **25** | **8,3%** |
| Outros | 1 (2,0%) | 1 (1,0%) | 0 (0,0%) | 0 (0,0%) | 0 (0,0%) | **2** | **0,7%** |

**Leitura rápida:** a soma das colunas é 100% (com arredondamento). A reconstrução é o único tema que lidera mais de um mês (julho, setembro e novembro). A crise da FIFA lidera um único mês, com 44,2% em agosto — a segunda maior participação mensal do ano, atrás apenas dos 50,7% da reconstrução em setembro. O mercado tem dois picos (agosto e outubro) e um vale profundo (setembro, 2,8%). O fim de um ciclo começa empatado em 42,0% com a reconstrução e desaparece em novembro.

### B.2 Tema dominante, segundo e terceiro por mês

| Mês | Dominante | 2º | 3º | Acontecimentos que explicam |
|---|---|---|---|---|
| Julho | Reconstrução 42,0% (21) — vence no desempate por 15 dias contra 12 | Fim de um ciclo 42,0% (21) | Campo 8,0% (4) | Eliminação (05/07), continuidade de Ancelotti, calendário, final da Copa |
| Agosto | Crise na FIFA 44,2% (46) | Mercado 28,8% (30) | Nova geração 13,5% (14) | Plano comercial da FIFA, reação da UEFA, crise de Infantino, janela de transferências |
| Setembro | Reconstrução 50,7% (36) | Nova geração 18,3% (13) | Campo 15,5% (11) | Primeira convocação (09/09), amistosos contra Austrália e Índia, estreias |
| Outubro | Mercado 35,1% (13) | Reconstrução 32,4% (12) | Campo 13,5% (5) | Empréstimo de Endrick, expulsão de Vini, lesão de Raphinha, lista de novembro |
| Novembro | Reconstrução 30,8% (12) | Mercado 25,6% (10) | Nova geração 20,5% (8) | Renovação do elenco, derrota para o Japão, goleada sobre Singapura, Sub-17 |

> **Empate de julho:** reconstrução e fim de um ciclo têm 21 notícias cada. A reconstrução vence porque aparece em 15 dias contra 12. É um empate real, não um erro: o mês conta as duas coisas ao mesmo tempo, muitas vezes nas mesmas notícias.

### B.3 Evolução percentual dos seis temas

Série mensal (percentual do mês):

```
Reconstrução   42,0 ─── 9,6 ─── 50,7 ─── 32,4 ─── 30,8
Crise FIFA      6,0 ── 44,2 ──── 8,5 ──── 5,4 ─── 12,8
Mercado          0,0 ── 28,8 ──── 2,8 ─── 35,1 ─── 25,6
Nova geração     0,0 ── 13,5 ─── 18,3 ──── 8,1 ─── 20,5
Fim de ciclo    42,0 ─── 1,9 ──── 4,2 ──── 5,4 ──── 0,0
Campo            8,0 ─── 1,0 ─── 15,5 ─── 13,5 ─── 10,3
                 Jul    Ago     Set     Out     Nov
```

**Maiores variações entre meses consecutivos:**

| Tema | Maior alta | Maior queda |
|---|---|---|
| Reconstrução | +41,1 p.p. (ago → set) | −32,4 p.p. (jul → ago) |
| Crise na FIFA | +38,2 p.p. (jul → ago) | −35,7 p.p. (ago → set) |
| Mercado | +32,3 p.p. (set → out) | −26,0 p.p. (ago → set) |
| Nova geração | +13,5 p.p. (jul → ago) | −10,2 p.p. (set → out) |
| Fim de um ciclo | +2,3 p.p. (ago → set) | −40,1 p.p. (jul → ago) |
| Campo | +14,5 p.p. (ago → set) | −7,0 p.p. (jul → ago) |

### B.4 Linha do tempo das transições

| Período | Transição | Evidência |
|---|---|---|
| **05–20/07** | Fim de ciclo e reconstrução nascem juntos | 05/07 tem 5 notícias: a eliminação, o fim de Neymar, as duas falas de Ancelotti sobre o “novo ciclo” e a garantia de continuidade até 2030. Os dois temas empatam em 42,0% no mês. |
| **28–30/07** | A reconstrução ganha forma institucional | 28/07: Ancelotti volta ao Brasil; 29/07: “Encontrar meio-campistas”; 30/07: reunião com técnicos das seleções de base. |
| **03–05/08** | A FIFA toma a pauta | 03/08: 12 menções, 9 de Infantino; 04/08: reunião de emergência; 05/08: FIFA recua e pede desculpas. |
| **10–14/08** | O mercado ocupa o vácuo da FIFA | 10/08: 13 notícias únicas, 7 de Endrick; 12/08: Vini e Endrick titulares; 14/08: Nova Zelândia retira apoio a Infantino. |
| **27–29/08** | A crise da FIFA arrefece | 27/08: UEFA desiste do boicote; 29/08: Ancelotti viaja à Europa para observar jogadores. |
| **30/08–07/09** | Nove dias sem capítulos | Maior lacuna do período. O assunto não desaparece; a publicação, sim. |
| **09/09** | A reconstrução vira ato | Primeira convocação: 26 atletas, 9 remanescentes, 17 novidades, 8 estreantes. 11 menções, 9 de Ancelotti. |
| **24–30/09** | O campo entra na conversa | 24/09: 14 menções e 20 pessoas no capítulo; 25/09: empate 1–1; 29/09: vitória 4–2; 30/09: análise do meio-campo. |
| **03–09/10** | O mercado volta | 03/10: goleada sobre a Índia; 06/10: Golden Boy; 09/10: Endrick aceita o Milan. |
| **11–17/10** | Vini Jr. vira caso | 11/10: expulsão contra o Villarreal; 14/10: autocrítica; 17/10: Mourinho defende. |
| **30/10–03/11** | A última lista do ano | 30/10: 18 pessoas e 16 clubes no capítulo; 03/11: André, Sub-17 e DAZN/Mundial de Clubes. |
| **10–19/11** | Renovação e tropeço | 13/11: integração Sub-20 (19–19); 14/11: média de idade cai quase 6 anos; 15/11: derrota para o Japão; 19/11: 7–0 sem evolução tática. |
| **25–29/11** | O ano fecha no clube | 25/11: Vini brilha pelo Real; 28/11: joias do Sub-17 para 2030; 29/11: Mourinho defende Vini após vaias. |

### B.5 Crescimento e declínio de cada tema

**A reconstrução de Ancelotti — o tema elástico.**
Começa em 42,0% (julho), desaba para 9,6% em agosto, volta a 50,7% em setembro (pico), recua para 32,4% em outubro e termina em 30,8% em novembro. É o único tema que lidera, deixa de liderar e volta a liderar. A presença em dias é ainda mais forte: 81,2% dos capítulos de setembro têm alguma notícia de reconstrução. **É o tema com maior poder de recuperação do ano.**

**A crise na FIFA — o pico único.**
Surge em julho com 6,0%, explode em agosto com 44,2%, cai para 8,5% em setembro e nunca se recupera (5,4% em outubro, 12,8% em novembro). Em dias, está em 76,0% dos capítulos de agosto. **É o tema mais concentrado: 74,2% das notícias estão em um único mês.**

**O mercado e os clubes — o tema bimodal.**
Zero em julho, 28,8% em agosto, 2,8% em setembro, 35,1% em outubro, 25,6% em novembro. Não é uma curva: são **duas janelas** (fim da janela europeia em agosto; janela de inverno e definição de empréstimos em outubro/novembro). Em setembro, praticamente desaparece.

**A nova geração — o tema que cresce no fim.**
Zero em julho, 13,5% em agosto, 18,3% em setembro, 8,1% em outubro e **20,5% em novembro** (pico). Não é um tema de início de ciclo; é um tema de **conclusão de ano**. Em dias, aparece em 68,8% dos capítulos de setembro e 30,0% dos de novembro.

**O fim de um ciclo — o tema que evapora.**
42,0% em julho, 1,9% em agosto, 4,2% em setembro, 5,4% em outubro e **0,0% em novembro**. É o único tema que termina o ano zerado. A queda de julho para agosto (−40,1 p.p.) é a maior do ano.

**O campo e os resultados — o tema invisível.**
8,0% em julho, 1,0% em agosto, 15,5% em setembro, 13,5% em outubro e 10,3% em novembro. Mesmo com cinco amistosos, é o menor tema do ano (8,3%). **A Seleção jogou, mas o jogo não foi o assunto.**

### B.6 Reconstrução × nova geração: a relação existe, mas é menor do que parece

**O número frouxo engana.** 212 notícias têm mais de um tema com pontuação > 0. Nessa contagem, reconstrução × nova geração aparecem juntas em **81 notícias** — um número que sugeriria que os temas são inseparáveis. Não são: 81 é o resultado de palavras-semente compartilhadas (“Seleção”, “Ancelotti”, “jovem”, “convocação”).

**O número estrito é o que vale.** Com a regra “os dois temas são os dois maiores da notícia; o menor precisa ter ≥ 50% do maior e ≥ 2 pontos”, a sobreposição real cai para **17 notícias** (chave `themes.overlaps.reconstructionNewGeneration.strict` em `data/wrapped_investigation.json`):

| Data | Título | Placar (maior / menor entre os dois temas) |
|---|---|---:|
| 11/07 | Os jogadores que podem liderar a Seleção na próxima Copa — e encerrar jejum desde 2002 | 3 / 3 |
| 29/07 | Ancelotti estabelece missão do próximo ciclo: “Encontrar meio-campistas” | 14 / 8 |
| 30/07 | Ancelotti se reúne com técnicos das seleções de base na Granja Comary | 17 / 16 |
| 09/09 | Zagueiro Jair Cunha celebra primeira convocação | 13 / 8 |
| 11/09 | Seleção sub-20 convoca jogadores para amistosos na Espanha | 3 / 2 |
| 21/09 | Clubes aprovam proposta da CBF para reduzir limite de estrangeiros | 6 / 5 |
| 23/09 | Raphinha é favorito para assumir pênaltis da Seleção | 14 / 8 |
| 24/09 | Fabio Sormani aponta desconfiança com a Seleção | 4 / 2 |
| 24/09 | Seleção começa a longa missão de apagar o fiasco | 15 / 12 |
| 25/09 | Seleção jogou mal tentando fazer as mesmas coisas que antes da Copa | 11 / 10 |
| 29/09 | Raphinha é favorito para herdar a braçadeira; Bruno Guimarães é opção | 16 / 13 |
| 02/10 | Brasil inicia ciclo para 2030 com mais de 90% de jogadores com histórico nas bases | 24 / 21 |
| 30/10 | Ancelotti elogia Gabigol e explica por que não o convocou | 4 / 2 |
| 31/10 | Alisson Santana faz dois golaços em vitória do Shakhtar | 11 / 7 |
| 03/11 | Bastidores da Seleção sub-17 têm técnica em cima da mesa e som de K-Pop | 7 / 6 |
| 13/11 | Integração com Seleção principal acelera impacto imediato na Sub-20 | **19 / 19** |
| 28/11 | Mundial Sub-17: quem são as joias da Seleção para Ancelotti ficar de olho para 2030 | 18 / 11 |

**O que os 17 dizem:**

- **8 estão em setembro** — a sobreposição é um fenômeno da primeira convocação e dos amistosos, não do ano inteiro.
- **14 das 17 citam Ancelotti** (82,4%). A conexão entre reconstrução e nova geração passa pelo técnico.
- **Estêvão aparece em 7**; Endrick, Raphinha e Bruno Guimarães em 6 cada; Rayan em 5; Vini, Neymar e Bontempo em 4.
- **A notícia de 13/11 é o ponto de fusão:** 19 pontos para reconstrução e 19 para nova geração. O texto fala da “convocação mais jovem dos últimos 16 anos — média de idade de 23 anos” e da integração com a Sub-20.
- **A ponte institucional de 02/10:** 24 dos 26 convocados (92,3%) têm histórico nas categorias de base. É o dado que transforma a nova geração em **método**, não em aposta.

**Resposta à pergunta da investigação:** sim, a nova geração pode ser interpretada como parte da reconstrução — mas como **consequência operacional**, não como tema paralelo. O dado que sustenta isso não é o volume de notícias (81), e sim a coincidência de elenco, comissão e discurso em 17 notícias, com destaque para 13/11 e 02/10.

### B.7 Seis descobertas da seção B

**B-1. O ano tem três atos e um epílogo, não seis capítulos paralelos.**
Julho: fim e reconstrução (42,0% cada). Agosto: FIFA (44,2%). Setembro: reconstrução (50,7%). Outubro: mercado (35,1%). Novembro: reconstrução (30,8%) + nova geração (20,5%) + mercado (25,6%). A narrativa do Wrapped ganha se seguir essa ordem, em vez de tratar os seis temas como iguais.

**B-2. Agosto é um outlier de volume e de tema.**
104 notícias únicas em 25 capítulos (34,6% de todo o ano), 4,16 notícias por capítulo, 51,9% de agosto concentrado na semana de 04–10/08. A FIFA responde por 46 das 104 (44,2%). Nenhum outro mês passa de 71 notícias (setembro chega a exatamente 71).
**Cuidado:** 36 das 46 notícias de FIFA em agosto são da Band. O pico é real na base, mas é também um pico de cobertura da Band.

**B-3. A queda da FIFA é tão abrupta quanto a subida.**
+38,2 p.p. de julho para agosto; −35,7 p.p. de agosto para setembro. Em novembro, o tema volta a 12,8% — não por causa da crise original, mas por novos fatos (Toshima, intimação do Congresso, ranking da FIFA). É um tema que **muda de natureza** para sobreviver.

**B-4. O mercado é o único tema com dois picos e um vale.**
0,0% (jul) → 28,8% (ago) → 2,8% (set) → 35,1% (out) → 25,6% (nov). A leitura “o mercado cresceu no ano” é falsa; ele **abre e fecha** com as janelas. Em setembro, a Seleção é praticamente só Seleção.

**B-5. A nova geração termina o ano como terceiro maior tema de novembro.**
20,5% em novembro, contra 8,1% em outubro. É a maior subida de um tema no último mês (+12,4 p.p.) e a prova de que o discurso de renovação não é só retórica: o elenco de novembro tem 9 atletas olímpicos/sub-20 e média de idade quase seis anos menor.

**B-6. O tema dominante de cada mês acompanha a fonte dominante — e isso precisa ser dito no Wrapped.**
Julho é 58,0% ge e o tema é reconstrução/pós-Copa; agosto é 64,4% Band e o tema é FIFA; setembro é 63,4% Placar e o tema é reconstrução. A correlação não prova causalidade, mas impede tratar a curva como retrato neutro do interesse nacional. **Sugestão:** o Wrapped pode transformar esse viés em conteúdo (“cada mês teve um dono”) em vez de escondê-lo.

---

## C. As histórias mais importantes

Critérios de seleção, nesta ordem:

1. **Papel narrativo** (origem, auge, virada/conclusão) dentro do tema.
2. **Representatividade** do tema no mês de pico.
3. **Originalidade da informação** (fato novo, não reação ou opinião).
4. **Credibilidade e diversidade de fonte** (evitar 3 notícias da mesma fonte no mesmo tema).
5. **Exclusão** de páginas de serviço, conteúdo fora do escopo e repetições.

> **Nota sobre datas:** a data usada é a do **capítulo** (primeira aparição). Quando o capítulo e a data do veículo divergem, o texto indica. A notícia de 06/11 sobre o Japão foi **descartada** desta seleção por causa do anacronismo documentado em 3.7.

### C.1 Tema 1 — A reconstrução de Ancelotti

| # | Papel | Data | Fonte | Título e URL | Thumb | Dados | Justificativa |
|---:|---|---|---|---|---|---|---|
| 1 | **Origem** | 05/07/2026 | ge | [Rodrigo Caetano garante Ancelotti como treinador da seleção brasileira até a Copa do Mundo de 2030](https://ge.globo.com/futebol/copa-do-mundo/noticia/2026/07/05/rodrigo-caetano-garante-ancelotti-como-treinador-da-selecao-brasileira-ate-a-copa-do-mundo-de-2030.ghtml) | Sim | 1 menção; tema reconstrução (5 pontos); Ancelotti em 85 notícias; 05/07 é o dia com 5 notícias | É a primeira notícia que transforma a continuidade em **compromisso institucional** (diretor de seleções garantindo o técnico até 2030). No mesmo dia, a fala de Ancelotti já fala em “novo ciclo”; sem a garantia da CBF, porém, não há “reconstrução”, apenas “reação”. |
| 2 | **Auge** | 09/09/2026 | ge | [Convocação de Ancelotti traz ruptura sem fazer revolução](https://ge.globo.com/blogs/blog-do-alliatti/post/2026/09/09/convocacao-de-ancelotti-traz-ruptura-sem-fazer-revolucao.ghtml) | Sim | Destaque; 11 menções no dia; 9 notícias de Ancelotti; 26 convocados, 9 remanescentes, 17 novidades, 8 estreantes; setembro = 50,7% do mês e Ancelotti = 46,5% | Setembro é o pico absoluto da reconstrução e a primeira lista é o ato concreto. A manchete captura a tese do ano: ruptura sem revolução. |
| 3 | **Virada/conclusão** | 14/11/2026 | Placar | [Ancelotti renova Seleção e reduz média de idade em quase seis anos](https://placar.com.br/selecao-brasileira/ancelotti-renova-selecao-e-reduz-media-de-idade-em-quase-seis-anos?source=mooh&media=tv&content=geral) | Não | 9 atletas olímpicos/sub-20; média quase 6 anos menor; 13/11 registra 23 anos de média e “mais jovem em 16 anos”; 24/26 (92,3%) com base (dado de 02/10) | Fecha o arco com um fato de elenco, não com opinião. É a prova de que a reconstrução mudou a composição do time, e não só o discurso. |

**Por que não usei 19/11 aqui:** “A goleada não mostrou evolução tática” é uma análise (legítima) sobre o *campo*, não sobre a reconstrução. Ela entra no tema 6 como virada, para não repetir a mesma notícia em dois temas.

### C.2 Tema 2 — A crise na FIFA

| # | Papel | Data | Fonte | Título e URL | Thumb | Dados | Justificativa |
|---:|---|---|---|---|---|---|---|
| 4 | **Origem** | 28/07/2026 | UOL Esporte | [Países europeus ameaçam boicotar Copa de 2030 se Fifa seguir com plano comercial](https://www.uol.com.br/esporte/ultimas-noticias/agencia/2026/07/28/paises-europeus-ameacam-boicotar-copa-de-2030-se-fifa-seguir-com-plano-comercial.htm) | Não | Primeira notícia que formula o conflito do plano comercial (o tema estreia em 20/07, com o “curtir” de CR7); 28/07 tem 2 notícias; julho = 3 notícias (6,0%) | É a notícia que instala o conflito: o plano comercial da FIFA e a ameaça de boicote. Sem ela, a crise de agosto não tem origem. |
| 5 | **Auge** | 04/08/2026 | Placar | [Infantino marca reunião para tentar conter crise na presidência da Fifa](https://placar.com.br/copa-do-mundo/infantino-marca-reuniao-para-tentar-conter-crise-na-presidencia-da-fifa?source=mooh&media=tv&content=geral) | Não | Destaque; 2 menções; 03/08 tem 12 menções e 9 de Infantino; agosto = 46 notícias de FIFA (44,2%) e 39 de Infantino (37,5%) | É o clímax institucional: a reunião de emergência. Representa o momento em que a crise deixa de ser pauta e vira risco de governo. |
| 6 | **Virada** | 27/08/2026 | Band Esportes | [Uefa desiste de boicote à Fifa após garantia da entidade máxima do futebol](https://www.band.com.br/esportes/uefa-desiste-de-boicote-apos-receber-garantia-de-que-fifa-nao-vendera-acoes-da-copa-202608261100) | Sim | Destaque; setembro cai para 8,5%; 10/09: Infantino já tem votos para reeleição; 11/11: nova frente no Congresso dos EUA | Marca o fim da fase aguda. A crise não termina; muda de fase. É a “virada” certa para uma narrativa que não tem conclusão limpa. |

**O que ficou de fora:** “Uefa estuda processar criminalmente Infantino” (28/08) é mais dramática, mas é ameaça, não desfecho. “Infantino pode ser intimado pelo Congresso dos EUA” (11/11) é o epílogo, não a virada. Ambas são citadas como evidência.

### C.3 Tema 3 — O mercado e os clubes

| # | Papel | Data | Fonte | Título e URL | Thumb | Dados | Justificativa |
|---:|---|---|---|---|---|---|---|
| 7 | **Origem** | 03/08/2026 | Band Esportes | [Com futuro indefinido, Vini Jr. se reapresenta ao Real Madrid; veja fotos](https://www.band.com.br/esportes/com-futuro-indefinido-vini-jr-se-reapresenta-ao-real-madrid-veja-fotos-202608031021) | Sim | Primeira notícia de mercado do dataset; julho = 0; agosto = 30 (28,8%); Vini = 25 notícias de mercado (42,4% dele) | Abre a novela mais longa do tema: a renovação de Vini Jr. É o gatilho do mercado de agosto, e a foto da reapresentação é uma imagem de “futuro indefinido” que envelhece bem. |
| 8 | **Auge** | 10/08/2026 | ge | [A pedido de Mourinho, Real Madrid deseja manter Endrick e afasta possível transferência](https://ge.globo.com/futebol/futebol-internacional/noticia/2026/08/10/a-pedido-de-mourinho-real-madrid-deseja-manter-endrick-e-afasta-possivel-transferencia.ghtml) | Sim | Destaque; 10/08 tem 13 notícias únicas e 13 menções; 7 notícias de Endrick no dia; Endrick = 22 em agosto (21,2%) e 30 menções | É o pico da novela Endrick: o clube decide ficar, a pedido de Mourinho. Tem tudo o que o Wrapped gosta: jovem, clube gigante, treinador decisivo e reviravolta. |
| 9 | **Virada** | 09/10/2026 | Placar | [Endrick aceita empréstimo ao Milan em janeiro, diz jornal](https://placar.com.br/futebol-europeu/endrick-aceita-emprestimo-ao-milan-em-janeiro-diz-jornal?source=mooh&media=tv&content=geral) | Não | Destaque; outubro = 35,1% de mercado; Endrick = 10 em outubro (27,0%); 17/11: Milan prepara oferta de até R$ 445 milhões | É a virada de direção: de “fica” para “sai”. Prepara o leilão de novembro e fecha o arco de agosto com uma decisão do jogador, não do clube. |

**O que ficou de fora:** “Endrick muda o jogo e comanda virada histórica contra a Roma” (14/10) é o melhor momento *esportivo* dele, mas pertence ao campo, não ao mercado. “Milan prepara oferta de R$ 445 milhões” (17/11) é o desfecho financeiro, mas é repetição da mesma novela; entra como dado.

### C.4 Tema 4 — A nova geração

| # | Papel | Data | Fonte | Título e URL | Thumb | Dados | Justificativa |
|---:|---|---|---|---|---|---|---|
| 10 | **Origem** | 09/09/2026 | ge | [Zagueiro Jair Cunha celebra primeira convocação para a Seleção: “Sonho de uma vida”](https://ge.globo.com/futebol/selecao-brasileira/noticia/2026/09/09/zagueiro-jair-cunha-celebra-primeira-convocacao-para-a-selecao-sonho-de-uma-vida.ghtml) | Sim | 21 anos; primeira convocação; 8 estreantes na lista; nova geração = 13,5% em agosto e 18,3% em setembro | É o primeiro rosto da nova geração na Seleção. O classificador vê o tema desde agosto (jovens do Real), mas a narrativa da Seleção começa aqui. A escolha é editorial e está declarada. |
| 11 | **Auge** | 13/11/2026 | ge | [Integração com Seleção principal acelera impacto imediato em renovação e resultados na Sub-20](https://ge.globo.com/futebol/selecao-brasileira/noticia/2026/11/12/integracao-com-selecao-principal-acelera-impacto-imediato-em-renovacao-e-resultados-na-sub-20.ghtml) | Sim | Destaque; pontuação 19–19 entre reconstrução e nova geração; “convocação mais jovem dos últimos 16 anos”, média de 23 anos; novembro = 20,5% (pico) | É a notícia que funde os dois temas com o melhor placar do dataset. Não é só “jovem convocado”: é método de integração entre base e principal. |
| 12 | **Conclusão** | 28/11/2026 | ge | [Mundial Sub-17: quem são as joias da Seleção para Ancelotti ficar de olho para 2030](https://ge.globo.com/futebol/selecao-brasileira/noticia/2026/11/27/mundial-sub-17-quem-sao-as-joias-da-selecao-para-ancelotti-ficar-de-olho-para-2030.ghtml) | Sim | Destaque; novembro = 8 notícias de nova geração (20,5%); 34 notícias mencionam 2030, 3 em novembro | Encerra o ano com a projeção para 2030. Não é uma “virada” clássica; é uma **conclusão por continuidade**: a nova geração deixa de ser promessa e vira pipeline. |

> **Transparência:** o auge da nova geração por volume é novembro (20,5%), não outubro. Por isso o “auge” escolhido é 13/11, e não a Golden Boy (06/10). A Golden Boy entra como evidência de reconhecimento internacional, mas não como pico do tema.

### C.5 Tema 5 — O fim de um ciclo

| # | Papel | Data | Fonte | Título e URL | Thumb | Dados | Justificativa |
|---:|---|---|---|---|---|---|---|
| 13 | **Origem** | 05/07/2026 | ge | [Brasil eliminado da Copa 2026: pior campanha desde 1990](https://ge.globo.com/futebol/copa-do-mundo/noticia/2026/07/05/brasil-e-eliminado-com-sua-pior-campanha-em-copas-do-mundo-desde-1990.ghtml) | Sim | 5 notícias no capítulo; tema fim de ciclo = 21 em julho (42,0%); pior campanha desde 1990 | É o fato gerador. Sem a eliminação, não há fim de ciclo nem reconstrução. A notícia é seca, factual e verificável — o oposto de “análise”. |
| 14 | **Auge** | 06/07/2026 | ge | [Análise: plano de Ancelotti falha, e mudanças pioram Seleção em eliminação da Copa](https://ge.globo.com/futebol/copa-do-mundo/noticia/2026/07/06/analise-plano-de-ancelotti-falha-e-mudancas-pioram-selecao-em-eliminacao-da-copa.ghtml) | Sim | Destaque; 06/07 tem 3 notícias; o tema atinge 42,0% em julho e cai a 1,9% em agosto | É o auge da autópsia: a imprensa deixa de narrar o jogo e passa a julgar o projeto. Representa o momento em que o “fim de ciclo” vira debate público. |
| 15 | **Virada/conclusão** | 27/10/2026 | UOL Esporte | [Mbappé em 2º, Messi no top 5 e mais: veja ranking completo da Bola de Ouro](https://www.uol.com.br/esporte/futebol/ultimas-noticias/2026/10/26/bola-de-ouro-top-10.ghtm) | Sim | Destaque; Vini Jr. em 17º, melhor brasileiro; nenhum brasileiro no top 10; fim de ciclo = 2 notícias em outubro (5,4%) e 0 em novembro | É uma conclusão por **dissolução**: o ciclo de 2026 termina não com um jogo, mas com a premiação que consagra outros. Nenhum brasileiro está no top 10; Vini é 17º. Funciona como epílogo melancólico. |

> **Aviso:** o “fim de um ciclo” não tem uma virada esportiva clara depois de julho. A escolha de 27/10 é uma conclusão editorial (a premiação fecha o ciclo), não um fato que “encerra” o tema. Se o Wrapped precisar de uma conclusão mais dura, use 05/07 (“É o princípio de um novo ciclo”) e assuma que o fim e o começo são o mesmo dia.

### C.6 Tema 6 — O campo e os resultados

| # | Papel | Data | Fonte | Título e URL | Thumb | Dados | Justificativa |
|---:|---|---|---|---|---|---|---|
| 16 | **Origem** | 13/07/2026 | Folha | [Brasil volta a campo em setembro contra a Austrália; veja calendário após a Copa](https://www1.folha.uol.com.br/esporte/2026/07/brasil-volta-a-campo-em-setembro-contra-a-australia-veja-calendario-apos-a-copa.shtml) | Sim | Destaque; anuncia 25 e 29/09; campo = 4 notícias em julho (8,0%) e 1 em agosto (1,0%) | É o primeiro anúncio do retorno. Define o calendário que estrutura todo o segundo semestre e dá ao leitor a expectativa que o Wrapped vai cobrar depois. |
| 17 | **Auge** | 30/09/2026 | Placar | [Brasil vence Austrália em amistoso de muitos gols](https://placar.com.br/placar/brasil-vence-australia-em-amistoso-de-muitos-gols?source=mooh&media=tv&content=geral) | Não | 4 a 2; dois pênaltis de Vini Jr.; setembro = 11 notícias de campo (15,5%, pico); 29/09 tem 9 notícias únicas; 30/09 tem 10 (11 menções) | É o pico esportivo do tema: a primeira vitória do ciclo, com reviravolta e dois pênaltis. Representa o “campo” no melhor momento, antes das dúvidas de novembro. |
| 18 | **Virada** | 19/11/2026 | ge | [A goleada da Seleção Brasileira não mostrou evolução tática significativa](https://ge.globo.com/blogs/completando-a-jogada/post/2026/11/18/a-goleada-da-selecao-brasileira-nao-mostrou-evolucao-tatica-significativa.ghtml) | Sim | Destaque; 7 a 0 sobre Singapura; campo = 4 notícias em novembro (10,3%); 15/11: derrota 3–2 para o Japão | É a virada de expectativa: o placar é ótimo, a leitura é péssima. Fecha o ano com a pergunta que o Wrapped deve deixar no ar: 7 a 0 contra Singapura prova alguma coisa? |

### C.7 Thumbnails disponíveis

13 das 18 notícias têm thumbnail no dataset (as outras 5 não têm imagem):

| # | Thumbnail |
|---:|---|
| 1 | https://s2-ge.glbimg.com/Fc41MuZXSWZSVO-DUfOObQcHzwc=/8256x0/filters:format(jpeg)/https://i.s3.glbimg.com/v1/AUTH_bc8228b6673f488aa253bbcb03c80ec5/internal_photos/bs/2026/Y/m/EZqpARSWSATsRcdttAbg/afp-20260705-b9bw9ym-v1-highres-fblwc2026match91branor.jpg |
| 2 | https://s2-ge.glbimg.com/DCmA-p7lgGnIe_HlR7aKmQyqmSQ=/i.s3.glbimg.com/v1/AUTH_bc8228b6673f488aa253bbcb03c80ec5/internal_photos/bs/2026/Z/S/dR0KwoSW20AkIUFz0pbg/ancelotti-durao222.jpg |
| 6 | https://img.band.com.br/image/2026/08/26/gianni-infantino-e-aleksander-ceferin-presidente-da-uefa-114458.jpg |
| 7 | https://img.band.com.br/image/2026/08/03/vini-jr-se-reapresenta-ao-real-madrid-101125.png |
| 8 | https://s2-ge.glbimg.com/H1qgv0lvRoraQJl7hSkLwqifAyE=/i.s3.glbimg.com/v1/AUTH_bc8228b6673f488aa253bbcb03c80ec5/internal_photos/bs/2026/V/Q/EF7B0rQ9uaYRzDkRWwvQ/gettyimages-2289452615.jpg |
| 10 | https://s2-ge.glbimg.com/cHHnCJcSMhn13JXImRubZXDqQcs=/i.s3.glbimg.com/v1/AUTH_bc8228b6673f488aa253bbcb03c80ec5/internal_photos/bs/2026/5/6/dJlkJuSP6Xgu0PvLzBhQ/2026-09-05t134439z-844801536-up1em95126ea9-rtrmadp-3-soccer-england-nfo-tot.jpg |
| 11 | https://s2-ge.glbimg.com/dfCyFZnOgCT6NtC7NZDIoabksqY=/i.s3.glbimg.com/v1/AUTH_bc8228b6673f488aa253bbcb03c80ec5/internal_photos/bs/2026/t/2/Bhdh8gSxOYDDyRTwAATg/cbf-048-9e5ebff75d.jpg |
| 12 | https://s2-ge.glbimg.com/dfCyFZnOgCT6NtC7NZDIoabksqY=/i.s3.glbimg.com/v1/AUTH_bc8228b6673f488aa253bbcb03c80ec5/internal_photos/bs/2026/t/2/Bhdh8gSxOYDDyRTwAATg/cbf-048-9e5ebff75d.jpg |
| 13 | https://s2-ge.glbimg.com/MHIX0PFO9PeKIs7sWZ_ONmeN30Y=/4213x0/filters:format(jpeg)/https://i.s3.glbimg.com/v1/AUTH_bc8228b6673f488aa253bbcb03c80ec5/internal_photos/bs/2026/M/2/jSkBMzSP6MrmXghRCWBA/2026-07-05t215359z-1457564705-up1em751otyo7-rtrmadp-3-soccer-worldcup-bra-nor.jpg |
| 14 | https://s2-ge.glbimg.com/9rS_0GmT_ZwpjcTR0A9thFZpePI=/3333x0/filters:format(jpeg)/https://i.s3.glbimg.com/v1/AUTH_bc8228b6673f488aa253bbcb03c80ec5/internal_photos/bs/2026/B/M/D1vyUsQzu7JbD0swqgrw/2026-07-05t221723z-244418080-up1em751pwxut-rtrmadp-3-soccer-worldcup-bra-nor.jpg |
| 15 | https://conteudo.imguol.com.br/c/esporte/12/2026/07/18/messi-em-acao-durante-jogo-da-argentina-na-copa-do-mundo-1784406170405_v2_142x100.png |
| 16 | https://f.i.uol.com.br/fotografia/2026/07/06/17833491506a4bbf9e082ac_1783349150_3x2_rt.jpg |
| 18 | https://s2-ge.glbimg.com/q6rvOlUdAeJbAtxqicxaGtiHvck=/i.s3.glbimg.com/v1/AUTH_bc8228b6673f488aa253bbcb03c80ec5/internal_photos/bs/2026/0/f/IizJ3EQ4e7M0svAW0uMQ/2026-11-17t100954z-1691400676-up1embh0s8hgo-rtrmadp-3-soccer-mizuhocup-sgp-bra.jpg |

> **Atenção à resolução:** a imagem de #15 tem apenas 142×100 px (thumbnail do UOL) e não serve para uso em destaque; as demais URLs são de tamanho maior, mas devem ser validadas no navegador antes do uso.

> **Verificação:** #11 e #12 usam a mesma imagem no dataset (CBF-048). Não é erro de extração; é a mesma foto de arquivo usada em duas matérias. O Wrapped deve escolher uma delas ou buscar imagem alternativa.

### C.8 O que ficou fora da seleção (e por quê)

| Notícia | Data | Motivo |
|---|---|---|
| “Japão x Brasil — Amistosos da Seleção” (URL do jogo) | 06/11, 14/11, 15/11, 16/11 | Página de serviço repetida 4×, com anacronismo na primeira aparição: o capítulo de 06/11 descreve o jogo de 14/11 como já realizado. O mesmo link recebe o título de resultado (“Vini Jr. marca duas vezes...”) em 15/11 e 16/11. Usar a versão de 15/11 se necessário. |
| “Brasil x Austrália: onde assistir ao vivo...” | 24/09 e 29/09 | Página de serviço. |
| “Seleção feminina vence a Argentina...” | 11/10 | Fora do escopo. |
| “Guilherme Toldo... esgrima” | 17/10 | Fora do escopo. |
| “Jardine relembra final Brasil x Espanha” | 07/08 | Fora do escopo (futebol feminino). |
| “Arthur Elias recorda início da carreira...” | 01/10 | Fora do escopo (futebol feminino). |
| “Bastidores da Seleção sub-17... Guerreiras do K-Pop” | 03/11 | Sub-17 + conteúdo de bastidor; entrou como evidência de sobreposição, não como história principal. |

---

## D. Curiosidades e descobertas

As 12 descobertas abaixo foram escolhidas por **potencial narrativo**, não por raridade estatística. Cada uma traz a estatística, o contexto, por que importa, como poderia aparecer e os registros que a comprovam.

### D.1 A FIFA engoliu agosto — Alto

**Estatística.** 46 das 62 notícias de crise da FIFA (74,2%) estão em agosto; o tema ocupa 44,2% do mês. No mesmo mês, a reconstrução cai a 9,6% e o campo a 1,0%.

**Contexto.** Agosto tem 104 notícias únicas (34,6% do ano) em 25 capítulos — a maior densidade absoluta. A crise entra no radar em 20/07, ganha forma com o plano comercial da FIFA (28/07) e a ameaça de boicote, explode em 03–04/08 e só arrefece em 27/08, com a desistência do boicote da UEFA.

**Por que importa.** É o único mês em que a Seleção não é o assunto principal do noticiário sobre a Seleção. O Wrapped pode usar agosto como “o mês em que o futebol brasileiro foi pauta de outro assunto”.

**No Wrapped.** Um capítulo inteiro em que o fundo é a sede da FIFA, e a Seleção aparece pequena no canto. Um gráfico de área mostra a FIFA subindo de 6,0% para 44,2% e a reconstrução caindo de 42,0% para 9,6%.

**Evidências.** `2026/08/03` (12 menções, 9 de Infantino), `2026/08/04` (reunião de emergência), `2026/08/27` (UEFA desiste). Notícias: “Oposição a Infantino planeja tornar Fifa ingovernável até renúncia” (03/08, UOL), “Infantino marca reunião para tentar conter crise” (04/08, Placar), “Uefa desiste de boicote” (27/08, Band).

**Ressalva.** 36 das 46 notícias são da Band; o ge tem apenas 1 notícia de FIFA no ano. O pico é real na base, mas é também um pico de uma fonte.

---

### D.2 Infantino: 39 em agosto, zero em outubro — Alto

**Estatística.** 45 notícias únicas, 39 em agosto (86,7% do total e 37,5% do mês), 4 em setembro, **0 em outubro**, 2 em novembro. 12 dias consecutivos de presença (03–14/08), a maior sequência do dataset.

**Contexto.** A crise começa com o plano de vender ações da Copa, passa por pedido de desculpas, impeachment, apoio de federações árabes e ameaça de processo criminal. Em setembro, ele já tem votos para se reeleger. Em outubro, desaparece. Em novembro, volta como alvo do Congresso dos EUA e de um rival japonês.

**Por que importa.** É o arquétipo do “personagem que dominou um período e depois sumiu”. O contraste 39 → 0 é o maior do ano e não precisa de adjetivo.

**No Wrapped.** Um contador que sobe a 39 e cai a 0; uma linha do tempo de 12 dias com 12 carimbos; no fim, um espaço vazio com a frase “em outubro, nenhuma notícia”.

**Evidências.** `2026/08/03` a `2026/08/14` (sequência), `2026/08/20` (impeachment), `2026/08/27` (UEFA desiste), `2026/09/10` (votos para reeleição), `2026/10` (zero), `2026/11/11` (Congresso dos EUA).

**Cuidado.** Não dizer que ele “caiu” ou “renunciou”. Ele não renunciou no dataset; apenas saiu da pauta.

---

### D.3 O apagão de Ancelotti em agosto — Alto

**Estatística.** 36,0% em julho → 6,7% em agosto (−29,3 p.p.) → 46,5% em setembro (+39,8 p.p.). É a segunda maior queda entre meses consecutivos de qualquer protagonista (atrás de Infantino, −31,9) e a maior alta.

**Contexto.** Não há convocação nem jogo da Seleção em agosto. A Seleção só volta a campo em 25/09. A pauta é FIFA e mercado. Ancelotti reaparece em 29/08, viajando à Europa — a Londres — para ver brasileiros na Premier League.

**Por que importa.** O técnico mais presente do ano tem um mês quase vazio. Isso humaniza a narrativa: o reconstruidor também espera. E explica por que setembro parece uma explosão.

**No Wrapped.** Uma linha de presença com um buraco visível em agosto; um “modo silêncio” com a frase “o técnico não sumiu: não havia jogo”. Ao voltar, a linha de setembro sobe quase vertical.

**Evidências.** `2026/07/14` (CBF traça objetivos), `2026/08/06` (Fabinho, citação), `2026/08/10` (Endrick, citação), `2026/08/29` (viagem a Londres), `2026/09/09` (primeira convocação).

**Cuidado.** Ao menos duas das 7 notícias de agosto são citações de passagem; o “6,7%” é um piso, não uma medida exata de protagonismo.

---

### D.4 Vini Jr. e Endrick: mesma camisa, meses opostos — Alto

**Estatística.** Vini: 6,0% → 16,3% → 23,9% → 32,4% → 25,6%. Endrick: 8,0% → 21,2% → 11,3% → 27,0% → 7,7%. Coocorrência em 12 notícias, apenas 2 em agosto.

**Contexto.** Os dois são do Real Madrid e foram titulares juntos em 12/08. Mas a cobertura de Vini é sobre renovação, expulsão e vaias; a de Endrick é sobre empréstimo, camisa 9 e lesão. Em outubro, os dois têm o maior peso do ano: Vini pela expulsão, Endrick pela virada contra a Roma.

**Por que importa.** A dupla mais óbvia do ano não é uma dupla narrativa. O Wrapped pode subverter a expectativa: “eles jogam juntos, mas o ano deles foi em direções opostas”.

**No Wrapped.** Dois gráficos de linha sobrepostos, com um eixo só; entre agosto e setembro, as linhas se cruzam; em novembro, uma está em 25,6% e a outra em 7,7%. Um “espelho” visual com duas fotos e a frase “mesma camisa, meses opostos”.

**Evidências.** `2026/08/10` (Endrick fica), `2026/08/12` (titulares juntos), `2026/09/24` (camisa 10 e 9), `2026/10/09` (Endrick aceita Milan), `2026/10/11` (expulsão de Vini), `2026/11/17` (Milan por Endrick), `2026/11/22` (Vini destaque), `2026/11/29` (Mourinho defende Vini).

---

### D.5 A nova geração é a reconstrução — Alto

**Estatística.** 17 notícias com sobreposição estrita entre reconstrução e nova geração (não 81). 14 das 17 citam Ancelotti (82,4%). 8 estão em setembro. A notícia de 13/11 tem pontuação 19–19. 24 dos 26 convocados (92,3%) têm histórico nas categorias de base (02/10). A convocação de novembro tem média de 23 anos e é a mais jovem em 16 anos.

**Contexto.** A nova geração não aparece em julho (0 notícias). Em agosto, são jovens do Real Madrid (13,5%). Em setembro, a primeira lista (18,3%). Em novembro, o pico (20,5%), com a integração Sub-20 e a queda de quase seis anos na média de idade.

**Por que importa.** Responde à pergunta central da investigação sem forçar a relação: os temas se conectam, mas por **método** (base → principal), não por coincidência de palavras. É a tese editorial mais forte do ano.

**No Wrapped.** Um diagrama de Venn com 17 nomes no centro; os 14 com Ancelotti em destaque; uma linha do tempo 09/09 → 02/10 → 13/11 → 14/11 mostrando a passagem de “estreia” a “método”.

**Evidências.** `2026/09/09` (Jair), `2026/10/02` (24/26 com base), `2026/11/13` (19–19, 23 anos), `2026/11/14` (média −6 anos), `2026/11/28` (joias do Sub-17).

**Cuidado.** Não usar as 81 notícias da contagem frouxa. O número 81 é um artefato de palavras-semente compartilhadas.

---

### D.6 Neymar desaparece sem despedida — Alto

**Estatística.** 11 notícias, 11 dias, 6 em julho e 5 em setembro, **0 em outubro e novembro**. Última menção: 29/09. Maior intervalo: 54 dias (30/07 → 22/09).

**Contexto.** A primeira notícia é 05/07: “Neymar indica fim de ciclo na Seleção: ‘Agora acabou’”. A última é 29/09, sobre Raphinha herdando a braçadeira. Não há anúncio de aposentadoria nem de corte.

**Por que importa.** O fim de um ciclo não teve despedida; teve ausência. É uma história mais forte do que qualquer matéria de despedida — e mais honesta com os dados.

**No Wrapped.** Um capítulo de 10 segundos: o nome de Neymar aparece 6 vezes em julho, 5 em setembro, e então a tela fica vazia. A frase “ninguém anunciou o fim” no centro.

**Evidências.** `2026/07/05` (“Agora acabou”), `2026/07/14`, `2026/07/30`, `2026/09/22`, `2026/09/29` (última). Nenhuma notícia em `2026/10` ou `2026/11`.

**Cuidado.** Não afirmar aposentadoria. Dizer “saiu do noticiário monitorado”, não “saiu da Seleção”.

---

### D.7 Cada mês teve um dono — Alto

**Estatística.** Julho: ge 29/50 (58,0%). Agosto: Band 67/104 (64,4%). Setembro: Placar 45/71 (63,4%). Outubro: Placar 17/37 (45,9%) e ge 15/37 (40,5%). Novembro: Placar 20/39 (51,3%) e ge 15/39 (38,5%).

**Contexto.** A Band só tem notícias em agosto (67, todas no mês). O ge tem 1 notícia de crise da FIFA no ano. O Placar responde por 27 das 36 notícias de reconstrução de setembro (75,0%).

**Por que importa.** É a descoberta mais desconfortável e mais útil: a curva de temas é também uma curva de fontes. O Wrapped pode escolher entre esconder o viés (e perder credibilidade) ou transformá-lo em conteúdo (e ganhar originalidade).

**No Wrapped.** Um “placar de fontes” por mês, com o nome do veículo que dominou; ou uma tela “quem escreveu o seu ano”. Um gráfico de barras 100% empilhadas por mês mostra a rotação.

**Evidências.** `data/wrapped_investigation.json` → `sources.byMonth`; `sources.byTheme`; notícias de 03/08 (Band), 09/09 (Placar), 14/07 (ge).

**Cuidado.** Não sugerir que a fonte “inventou” o tema. A leitura correta é: a agenda monitorada foi puxada por quem publicou mais.

---

### D.8 05/07: o fim e o começo no mesmo dia — Alto

**Estatística.** O capítulo de 05/07 tem 5 notícias. Duas são o fim (“Brasil eliminado”, “Neymar indica fim de ciclo”) e três são começo/repercussão (“Ancelotti: ‘É o princípio de um novo ciclo’” no UOL, “Ancelotti diz que o Brasil merecia vencer e mira o novo ciclo” no ge, “Rodrigo Caetano garante Ancelotti até 2030”). A autópsia (“Análise: plano falha”) é de 06/07, não de 05/07. Julho tem reconstrução e fim de ciclo empatados em 42,0%.

**Contexto.** A eliminação para a Noruega (2–1) acontece em 05/07. No mesmo dia, Ancelotti fala em “princípio de um novo ciclo” e a CBF garante sua permanência até 2030. Não há intervalo entre o luto e o projeto.

**Por que importa.** É a tese do Wrapped em uma data: o ciclo não terminou e recomeçou em sequência; as duas coisas são o mesmo dia. É também a explicação para o empate de 42,0% em julho.

**No Wrapped.** Uma tela dividida ao meio: à esquerda, “fim”; à direita, “começo”; no centro, a data 05/07. Um único dia com duas setas opostas.

**Evidências.** `2026/07/05`: “Brasil eliminado da Copa 2026” (ge), “Neymar indica fim de ciclo” (ge), “Ancelotti após eliminação: ‘É o princípio de um novo ciclo’” (UOL), “Ancelotti diz que Brasil merecia vencer a Noruega e mira: ‘Início de um novo ciclo’” (ge), “Rodrigo Caetano garante Ancelotti até 2030” (ge). Autópsia: `2026/07/06`.

**Cuidado.** Não dizer que a eliminação “causou” a reconstrução. Dizer que as duas narrativas começaram no mesmo dia.

---

### D.9 A semana de 54 notícias — Médio

**Estatística.** 04–10/08: 54 notícias únicas e 72 menções em 7 capítulos. É 51,9% de todas as notícias de agosto e 17,9% do ano. 10/08 tem 13 notícias únicas (empatado com 24/09).

**Contexto.** É a semana da crise máxima da FIFA (03–05/08), do auge do mercado de Endrick (10/08) e da reapresentação de Vini. Tudo ao mesmo tempo.

**Por que importa.** É o recorde de volume e a prova de que agosto não foi um mês; foi uma semana. O Wrapped pode condensar agosto em sete dias.

**No Wrapped.** Um calendário de sete dias com 54 pontos; cada dia acende com uma cor de tema. Um “heatmap” semanal.

**Evidências.** `data/wrapped_investigation.json` → `curiosities.busiestWeek`; capítulos `2026/08/04` a `2026/08/10`.

**Cuidado.** O número 54 é de notícias únicas; as menções são 72. Não usar os dois como se fossem a mesma coisa.

---

### D.10 24/09: 20 pessoas em um capítulo — Médio

**Estatística.** 14 menções, 13 notícias únicas, **20 pessoas** e 3 temas no capítulo de 24/09. É o maior número de pessoas em um único capítulo. No mesmo dia, 8 das 13 notícias únicas são do Placar (61,5%).

**Contexto.** É o dia da numeração da Seleção para os amistosos: Raphinha herda a 10, Endrick a 9, Danilo a camisa de Casemiro. A lista de convocados, as entrevistas e as análises saem juntas.

**Por que importa.** É o retrato de um dia em que a Seleção inteira cabe em uma página. Funciona como “escalação do ano” visual: 20 nomes, um capítulo.

**No Wrapped.** Uma constelação de 20 nomes ao redor da camisa 10; ou uma “escalação” em que cada posição é um jogador que apareceu naquele dia.

**Evidências.** `2026/09/24`: “Raphinha assume camisa 10 e Endrick veste a 9”, “Seleção começa a longa missão de apagar o fiasco”, “Numeração da seleção...”. `curiosities.chaptersWithMostPeople`.

---

### D.11 2030 aparece 34 vezes, mas só 7 conversam com 2026 — Médio

**Estatística.** 34 notícias (11,3%) mencionam 2030. Apenas **7** (2,3%) mencionam 2030 e também 2026/pós-Copa. Por mês: 14 em julho, 3 em agosto, 13 em setembro, 1 em outubro, 3 em novembro.

**Contexto.** O ano é o primeiro do ciclo para 2030, mas a maioria das menções é projetiva (“quem pode estar em 2030”), não conectiva (“o que 2026 deixou para 2030”). As 7 pontes são: 14/07 (CBF), 28/07 (retorno), 29/07 (amistosos), 07/08 (novos técnicos), 22/09 (Vini), 25/09 (datas FIFA), 14/11 (Japão).

**Por que importa.** Mostra que o discurso de 2030 é mais futurista do que histórico. O Wrapped pode usar isso como pergunta: “o que de 2026 realmente chegou a 2030?”

**No Wrapped.** Duas colunas: “2030 falado” (34) e “2030 conectado” (7). Um funil que encolhe.

**Evidências.** `data/wrapped_investigation.json` → `bridges`.

**Cuidado.** “Mencionar 2030” não é “planejar 2030”. A contagem é textual, não semântica.

---

### D.12 Cinco temas em um único dia — Baixo

**Estatística.** 30/09 e 17/11 têm 5 temas cada (de 6). Em 30/09: reconstrução 5, nova geração 2, campo 1, crise FIFA 1, fim de ciclo 1. Em 17/11: um de cada (nova geração, mercado, crise FIFA, reconstrução, campo).

**Contexto.** 30/09 é o dia da vitória sobre a Austrália e da análise do meio-campo. 17/11 é o dia da preparação para Singapura, com notícias de clube, FIFA e base.

**Por que importa.** É uma curiosidade de diversidade, não uma história. Serve como “dia em que tudo aconteceu” em um gráfico de teia, mas não sustenta um capítulo.

**No Wrapped.** Um pequeno “radar” de 5 eixos no canto de um capítulo, sem destaque principal.

**Evidências.** `curiosities.themeDiversity`; capítulos `2026/09/30` e `2026/11/17`.

---

## Recomendações editoriais para o Wrapped

### 1. Os cinco insights mais fortes

1. **O ciclo começou no mesmo dia em que terminou.** 05/07 é o dia zero: eliminação, “princípio de um novo ciclo” e garantia de Ancelotti até 2030. É a maior compressão narrativa do ano e resolve o problema de abertura do Wrapped.
2. **A reconstrução é o tema do ano, mas tem um buraco em agosto.** 91 notícias (30,2%), dominante em 3 meses, com queda a 9,6% em agosto e retorno a 50,7% em setembro. O buraco é tão importante quanto o pico.
3. **A nova geração é a face humana da reconstrução.** 17 notícias de sobreposição estrita, 14 com Ancelotti, 24/26 convocados com base, 23 anos de média em novembro. É a tese que une os dois temas sem forçar.
4. **A FIFA é um mês, não um ano.** 74,2% das notícias do tema em agosto; Infantino 39 → 0. Serve como “intruso” que sequestra o meio da narrativa e devolve o ano à Seleção.
5. **O campo é o tema menos coberto.** 8,3% das notícias, apesar de cinco amistosos. O Wrapped deve assumir que o ano foi mais sobre expectativa e bastidor do que sobre futebol jogado — e usar isso como ironia editorial.

### 2. As três histórias mais importantes

1. **05/07 — O dia em que o ciclo terminou e outro começou.** Eliminação + “princípio de um novo ciclo” + Ancelotti até 2030. É a origem de tudo.
2. **09/09 — A primeira lista.** 26 convocados, 9 remanescentes, 17 novidades, 8 estreantes. É o ato concreto da reconstrução e o dia mais denso de Ancelotti.
3. **13/11 — A integração Sub-20.** 19–19 entre reconstrução e nova geração, 23 anos de média, “mais jovem em 16 anos”. É a prova de que a renovação virou método.

**Menção honrosa:** 27/08 (UEFA desiste do boicote) e 19/11 (7–0 sem evolução tática) são as duas melhores “viradas” de tom: uma alivia a crise, a outra complica a esperança.

### 3. As descobertas mais surpreendentes

1. **Infantino 39 → 0.** Nenhum outro protagonista com mais de 30 notícias tem um mês zerado.
2. **Neymar desaparece sem despedida.** 11 notícias, nenhuma em outubro/novembro, última em 29/09.
3. **Cada mês teve um dono.** Band em agosto, Placar em setembro, ge em julho. A curva de temas é também uma curva de fontes.
4. **Vini e Endrick quase não aparecem juntos em agosto.** 12 coocorrências no ano, apenas 2 no mês de maior volume dos dois.
5. **05/07 tem fim e começo no mesmo capítulo.** Dois temas empatados em 42,0% em julho, muitos deles nas mesmas notícias.

### 4. O que merece virar destaque visual

| Informação | Tratamento | Por que |
|---|---|---|
| Trajetória mensal de Ancelotti | Linha com buraco em agosto e salto em setembro | O buraco é a história |
| Infantino 39 → 0 | Contador + sequência de 12 dias + vazio em outubro | O desaparecimento é o efeito Wrapped |
| Vini × Endrick | Duas linhas no mesmo eixo, cruzando em agosto e divergindo em novembro | Subverte a dupla óbvia |
| Matriz tema × mês | Área empilhada 100% com 6 cores | Mostra as três fases do ano |
| 17 sobreposições rec × gen | Venn ou rede com 17 nós, Ancelotti no centro | Prova a tese sem inflar |
| 24/09 | Constelação de 20 nomes | “A Seleção inteira em um dia” |
| Fontes por mês | Barras 100% empilhadas | Transforma o viés em conteúdo |
| 05/07 | Tela dividida fim/começo | Abertura do Wrapped |

### 5. Gráficos e visualizações recomendados

- **Linha temporal de protagonistas** (Ancelotti, Vini, Endrick, Infantino) com eixo Y em % do mês, não em número absoluto. Destacar agosto como faixa.
- **Área empilhada de temas** por mês (6 séries). Usar a matriz da seção B.1; anotar os picos com os fatos de B.2.
- **Heatmap de densidade diária** (100 capítulos × notícias únicas) para mostrar a semana de 04–10/08 e o vazio de 30/08–07/09.
- **Small multiples de fontes** (5 mini-gráficos, um por mês) para a descoberta D.7.
- **Venn ou grafo de sobreposição** com os 17 casos estritos; arestas para Ancelotti.
- **Funil 2030** (34 notícias → 7 pontes).
- **Calendário de streaks** para Infantino (12 dias) e Ancelotti (6 dias em setembro).
- **Barra de “dias com presença”** por protagonista, separada do volume de notícias, para honrar a diferença entre quantidade e constância.

### 6. O que NÃO usar (evidência insuficiente ou enganosa)

| Não usar | Motivo |
|---|---|
| “A crise da FIFA dominou o país em agosto” | 58,1% das notícias do tema são da Band (36 de 62) e o ge tem 1 notícia do tema. Dizer “dominou a cobertura monitorada”. |
| “Ancelotti sumiu de propósito em agosto” | Os dados mostram queda de cobertura, não intenção. |
| “Neymar se aposentou” | Não há notícia de aposentadoria; há ausência. |
| “A nova geração e a reconstrução estão em 81 notícias” | Número frouxo por palavras-semente. Usar 17. |
| “O Brasil jogou bem em 2026” | O campo é 8,3% e a análise de 19/11 é negativa. |
| “Rayan salvou o Brasil” como fato | É opinião de debate (“Vídeo: Debate PLACAR: Rayan salva Brasil de vexame”), não estatística. |
| Contagem de menções como “importância” | 353 menções ≠ 353 notícias; 99 destaques ≠ 96 únicos. |
| Notícias de 06/11 sobre Japão | Anacronismo; usar 15/11. |
| As 5 notícias fora do escopo | Podem aparecer como nota de rodapé, nunca como história. |
| Páginas de serviço (“onde assistir”) | 12 notícias (4,0%) sem valor narrativo. |

### 7. Estrutura narrativa sugerida (7 atos)

1. **O dia zero (05/07).** Fim e começo; eliminação, “novo ciclo”, Ancelotti até 2030.
2. **O intervalo (julho).** A reconstrução institucional: calendário, base, “encontrar meio-campistas”.
3. **O sequestro (agosto).** A FIFA engole o mês; Infantino 39; o mercado ocupa o resto.
4. **O retorno (setembro).** A primeira lista, os amistosos, a reconstrução em 50,7%.
5. **O mercado (outubro).** Endrick e Vini; a Seleção em segundo plano.
6. **A renovação (novembro).** Sub-20, 23 anos, média −6; o Japão e o 7–0.
7. **O que fica (epílogo).** Neymar ausente, 2030 falado mas pouco conectado, o campo como promessa.

### 8. Perguntas que os dados não respondem (e que o Wrapped não deve fingir responder)

- Por que a Band só publicou em agosto? (questão de crawl, não de pauta nacional)
- Ancelotti estava de férias em agosto? (não há evidência)
- Neymar foi desconvocado ou se afastou? (não há notícia)
- A crise da FIFA afetou a preparação da Seleção? (não há relação causal nos dados)
- O 7–0 sobre Singapura foi um bom resultado? (o dado diz 7–0; a análise de 19/11 diz que não provou nada)

---

## Apêndice: consultas e arquivos

### AP.1 O que cada número significa

| Campo em `data/wrapped_investigation.json` | Conteúdo |
|---|---|
| `meta` | Período, capítulos, slots, únicos, duplicatas, capítulos vazios, URLs repetidas |
| `people.groups.people` | Ranking, evolução mensal, temas, top stories por pessoa |
| `people.groups.clubs` | Ranking de clubes |
| `people.groups.competitions` | Ranking de competições |
| `people.trajectories` | Maiores altas e quedas entre meses |
| `themes.matrix` | Matriz tema × mês (únicos, menções, dias, shares) |
| `themes.monthlyChanges` | Variações mês a mês por tema |
| `themes.overlaps` | Sobreposição frouxa e estrita |
| `themes.weekly` | Temas por semana |
| `curiosities` | Semana mais cheia, densidade, diversidade, concentração de fontes, pessoas por capítulo, streaks, coocorrência, pontes 2026→2030, dias de jogo, ruído e páginas de serviço |
| `candidates` | Candidatos por tema e papel (origem/auge/virada) |
| `sources` | Distribuição por fonte, mês e tema |
| `bridges` | Menções a 2030 e pontes com 2026 |
| `presence` | Meses com presença e maior lacuna por pessoa |

### AP.2 Comandos úteis

```bash
# regenerar a investigação
TZ=UTC python3 scripts/investigate_wrapped.py

# conferir totais
python3 -c "import json;d=json.load(open('data/wrapped_investigation.json'));print(d['meta'])"

# listar notícias de um tema
python3 - <<'EOF'
import json
d=json.load(open('data/wrapped_investigation.json'))
for s in d['themes']['matrix']:
    print(s['label'], s['dominant'], s['topThree'][0]['shareUnique'])
EOF

# conferir uma notícia específica
python3 - <<'EOF'
import json
d=json.load(open('data/wrapped_investigation.json'))
for g in d['people']['groups']['people']:
    if g['name']=='Carlo Ancelotti':
        for s in g['topStories']: print(s['date'], s['title'], s['url'])
EOF
```

### AP.3 Arquivos que não foram alterados

- `content/2026/**` — nenhum capítulo foi editado nesta etapa.
- `src/data/wrapped-2026.json` — a análise inicial permanece como está; as divergências estão documentadas na seção 3.
- `src/components/wrapped/WrappedPage.tsx` e `src/app/wrapped/page.tsx` — edição 1 intocada.

### AP.4 Arquivos criados/atualizados nesta etapa

| Arquivo | Status |
|---|---|
| `scripts/investigate_wrapped.py` | Criado/atualizado (dedup, evolução, sobreposição, fontes, pontes, presença) |
| `data/wrapped_investigation.json` | Gerado |
| `docs/wrapped-2026-investigacao-editorial.md` | Este documento |

---

**Fim da investigação.** A próxima etapa (layout, componentes, edição 2 em `/wrapped`) só deve começar depois da definição do Figma e da curadoria final das 18 notícias e das 12 descobertas.
