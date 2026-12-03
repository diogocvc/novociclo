#!/usr/bin/env python3
"""
Novo Ciclo — Análise do período completo para o Wrapped 2026.

Lê data/dataset.json (05/07/2026 → 29/11/2026) e produz
src/data/wrapped-2026.json, com todos os números e recortes usados pela
interface do Wrapped. O script é determinístico e não altera content/.

Uso:
    TZ=UTC python3 scripts/analyze_wrapped.py
"""

from __future__ import annotations

import datetime as dt
import json
import math
import re
import statistics
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = PROJECT_ROOT / "data" / "dataset.json"
OUTPUT_PATH = PROJECT_ROOT / "src" / "data" / "wrapped-2026.json"

READ_WORDS_PER_MINUTE = 200

# ---------------------------------------------------------------------------
# Temas editoriais do período completo
# ---------------------------------------------------------------------------

THEMES: list[dict[str, Any]] = [
    {
        "id": "fim-de-ciclo",
        "name": "O fim de um ciclo",
        "short": "Fim de ciclo",
        "description": (
            "A eliminação para a Noruega nas oitavas, a pior campanha desde 1990, "
            "o adeus de Neymar e a final entre Espanha e Argentina. O ponto de "
            "partida de tudo o que veio depois."
        ),
        "seeds": [
            "noruega", "eliminacao", "oitavas", "copa do mundo 2026",
            "copa 2026", "hexa", "neymar", "pele", "camisa de pele",
            "final da copa", "final da copa do mundo", "prorrogacao",
            "rodri", "haaland", "cabo verde", "metlife", "nova jersey",
            "pior campanha", "semifinal", "messi", "scaloni", "afa", "mls",
        ],
    },
    {
        "id": "crise-fifa",
        "name": "A crise na FIFA",
        "short": "Crise FIFA",
        "description": (
            "O caso Infantino: a tentativa de vender ações da Copa, os pedidos de "
            "desculpa, a pressão de UEFA, Concacaf e AFC, o boicote europeu e o "
            "risco de intimação pelo Congresso dos EUA."
        ),
        "seeds": [
            "infantino", "fifa", "uefa", "concacaf", "afc", "conmebol",
            "confederacoes", "boicote", "boicotar", "renuncia", "impeachment",
            "reeleicao", "venda de acoes", "vender acoes", "congresso dos eua",
            "fifpro", "sindicato", "governanca", "escandalo", "pede desculpas",
            "pedido de desculpas", "venda de cotas", "tashima", "candidatura",
        ],
    },
    {
        "id": "reconstrucao",
        "name": "A reconstrução de Ancelotti",
        "short": "Reconstrução",
        "description": (
            "Carlo Ancelotti segue no comando até 2030. A CBF define metas, a "
            "comissão técnica se reconecta com a base e cada convocação vira "
            "uma peça do novo quebra-cabeça."
        ),
        "seeds": [
            "ancelotti", "cbf", "convocacao", "convocado", "convocados",
            "convocada", "novo ciclo", "reconstrucao",
            "selecao brasileira", "granja comary", "comissao tecnica",
            "categorias de base", "eliminatorias", "copa do mundo 2030",
            "copa 2030", "ciclo", "lista de convocados", "primeira convocacao",
            "estreia", "estreante", "estreantes",
        ],
    },
    {
        "id": "nova-geracao",
        "name": "A nova geração",
        "short": "Nova geração",
        "description": (
            "Endrick, Vini Jr., Estêvão, Rayan, Bontempo, Jair, Alisson Santana, "
            "Jonathan Jesus. A lista de quem pode carregar a Seleção até 2030 — e "
            "as dúvidas sobre quem realmente vai."
        ),
        "seeds": [
            "endrick", "vini", "vinicius", "estevao", "rayan", "bontempo",
            "jair", "alisson santana", "jonathan jesus", "william gomes",
            "rodrygo", "raphinha", "bruno guimaraes", "joao pedro",
            "mauro junior", "vanderson", "martinelli", "gabigol",
            "jovem", "jovens", "promessa", "promessas", "geracao",
            "golden boy", "sub-20", "sub 20", "sub-17", "sub 17",
        ],
    },
    {
        "id": "mercado",
        "name": "O mercado e os clubes",
        "short": "Mercado",
        "description": (
            "Onde os convocáveis jogam e o que se passa fora da Seleção: Real "
            "Madrid, Chelsea, Arsenal, Liverpool, PSG, Juventus, Palmeiras. "
            "Transferências, lesões, suspensões e a temporada dos clubes."
        ),
        "seeds": [
            "real madrid", "barcelona", "chelsea", "arsenal", "liverpool",
            "manchester city", "manchester united", "psg", "bayern",
            "juventus", "milan", "flamengo", "palmeiras", "corinthians",
            "cruzeiro", "fluminense", "shakhtar", "porto", "nottingham forest",
            "trabzonspor", "aston villa", "roma", "villarreal", "alaves",
            "celta", "zenit", "monaco", "lille", "transferencia", "emprestimo",
            "contrato", "renovacao", "proposta", "mourinho", "guardiola",
            "mbappe", "xabi alonso", "lesao", "suspensao", "expulsao",
        ],
    },
    {
        "id": "campo",
        "name": "O campo e os resultados",
        "short": "Campo",
        "description": (
            "Austrália, Índia, Japão, Singapura. Os amistosos do novo ciclo, os "
            "placares, as escalações e o efeito de cada resultado no ranking da FIFA."
        ),
        "seeds": [
            "australia", "india", "japao", "singapura", "argentina",
            "amistoso", "amistosos", "ranking fifa", "brasil x",
            "x brasil", "selecao x", "goleada", "vitoria por", "derrota por",
        ],
    },
]

# ---------------------------------------------------------------------------
# Entidades acompanhadas
# ---------------------------------------------------------------------------

PEOPLE: dict[str, list[str]] = {
    "Carlo Ancelotti": ["ancelotti"],
    "Vinícius Júnior": ["vinicius junior", "vinicius jr", "vini jr", "vini"],
    "Endrick": ["endrick"],
    "Raphinha": ["raphinha"],
    "Bruno Guimarães": ["bruno guimaraes"],
    "Estêvão": ["estevao", "estevao willian"],
    "Rayan": ["rayan"],
    "Bontempo": ["bontempo"],
    "Jair": ["jair"],
    "Alisson Santana": ["alisson santana"],
    "Jonathan Jesus": ["jonathan jesus"],
    "William Gomes": ["william gomes"],
    "Rodrygo": ["rodrygo"],
    "Neymar": ["neymar"],
    "Pelé": ["pele"],
    "Gianni Infantino": ["infantino"],
    "José Mourinho": ["mourinho"],
    "Pep Guardiola": ["guardiola"],
    "Kylian Mbappé": ["mbappe"],
    "Erling Haaland": ["haaland"],
    "Lionel Messi": ["messi"],
    "Rodri": ["rodri"],
    "Fabinho": ["fabinho"],
    "João Pedro": ["joao pedro"],
    "Wesley": ["wesley"],
    "Vanderson": ["vanderson"],
    "Martinelli": ["martinelli"],
    "Danilo": ["danilo"],
    "Douglas Luiz": ["douglas luiz"],
    "Ederson": ["ederson"],
    "Alisson": ["alisson beck", "alisson"],
    "Marquinhos": ["marquinhos"],
    "Gabriel Magalhães": ["gabriel magalhaes"],
    "Gabigol": ["gabigol"],
    "Mauro Júnior": ["mauro junior"],
}

CLUBS: dict[str, list[str]] = {
    "Real Madrid": ["real madrid"],
    "Barcelona": ["barcelona"],
    "Chelsea": ["chelsea"],
    "Arsenal": ["arsenal"],
    "Liverpool": ["liverpool"],
    "Manchester City": ["manchester city"],
    "Manchester United": ["manchester united"],
    "PSG": ["psg", "paris saint-germain"],
    "Bayern de Munique": ["bayern"],
    "Juventus": ["juventus"],
    "Milan": ["milan"],
    "Flamengo": ["flamengo"],
    "Palmeiras": ["palmeiras"],
    "Corinthians": ["corinthians"],
    "Cruzeiro": ["cruzeiro"],
    "Fluminense": ["fluminense"],
    "Shakhtar Donetsk": ["shakhtar"],
    "Porto": ["porto"],
    "Nottingham Forest": ["nottingham forest"],
    "Trabzonspor": ["trabzonspor"],
    "Aston Villa": ["aston villa"],
    "Roma": ["roma"],
    "Villarreal": ["villarreal"],
    "Monaco": ["monaco"],
    "Lille": ["lille"],
    "Zenit": ["zenit"],
}

COMPETITIONS: dict[str, list[str]] = {
    "Copa do Mundo 2026": ["copa do mundo 2026", "copa 2026", "mundial 2026"],
    "Copa do Mundo 2030": ["copa do mundo 2030", "copa 2030", "mundial 2030"],
    "Eliminatórias": ["eliminatorias"],
    "Copa América": ["copa america"],
    "Champions League": ["champions league", "champions"],
    "Premier League": ["premier league"],
    "La Liga": ["la liga"],
    "Brasileirão": ["brasileirao"],
    "Mundial Sub-17": ["mundial sub-17", "copa do mundo sub-17"],
    "Sul-Americano Sub-20": ["sul-americano", "sul americano"],
    "Golden Boy": ["golden boy"],
    "Bola de Ouro": ["bola de ouro"],
}

# ---------------------------------------------------------------------------
# Destaques editoriais (validados contra o dataset)
# ---------------------------------------------------------------------------

HIGHLIGHTS: list[dict[str, str]] = [
    {
        "date": "2026-07-05",
        "kicker": "O dia zero",
        "reason": "Brasil é eliminado pela Noruega nas oitavas e encerra a pior campanha desde 1990.",
    },
    {
        "date": "2026-07-19",
        "kicker": "A final sem o Brasil",
        "reason": "Espanha e Argentina decidem a Copa do Mundo 2026 na prorrogação.",
    },
    {
        "date": "2026-08-05",
        "kicker": "FIFA recua",
        "reason": "Entidade desiste de criar empresa para vender ações da Copa e pede desculpas.",
    },
    {
        "date": "2026-08-11",
        "kicker": "Pressão máxima",
        "reason": "UEFA, Concacaf e AFC pressionam pela renúncia de Gianni Infantino.",
    },
    {
        "date": "2026-09-09",
        "kicker": "Primeira lista",
        "reason": "Ancelotti convoca 26 jogadores: nove veteranos da Copa e 17 novidades.",
    },
    {
        "date": "2026-09-25",
        "kicker": "Estreia do novo ciclo",
        "reason": "Brasil empata em 1 a 1 com a Austrália no primeiro jogo de Ancelotti.",
    },
    {
        "date": "2026-09-30",
        "kicker": "Primeira vitória",
        "reason": "Brasil vence a Austrália por 4 a 2, com dois pênaltis de Vini Jr.",
    },
    {
        "date": "2026-10-30",
        "kicker": "Última lista do ano",
        "reason": "Ancelotti convoca 26 atletas para os amistosos contra Japão e Singapura.",
    },
    {
        "date": "2026-11-15",
        "kicker": "O tropeço",
        "reason": "Brasil perde para o Japão por 3 a 2 em Singapura e cai no ranking da FIFA.",
    },
    {
        "date": "2026-11-19",
        "kicker": "A goleada",
        "reason": "Brasil vence Singapura por 7 a 0, mas o adversário fraco deixa dúvidas.",
    },
    {
        "date": "2026-11-28",
        "kicker": "Olhos na base",
        "reason": "CBF intensifica o monitoramento de Sub-15, Sub-17 e Sub-20 rumo a 2030.",
    },
]

# ---------------------------------------------------------------------------
# Manchetes editoriais por tema (data + trecho do título)
# ---------------------------------------------------------------------------

FEATURED: dict[str, list[tuple[str, str]]] = {
    "fim-de-ciclo": [
        ("2026-07-05", "Neymar indica fim de ciclo"),
        ("2026-07-06", "plano de Ancelotti falha"),
        ("2026-07-17", "Camisa usada por Pelé"),
        ("2026-07-27", "Gol de Cabo Verde"),
    ],
    "crise-fifa": [
        ("2026-08-03", "Oposição a Infantino planeja"),
        ("2026-08-05", "Fifa pede desculpas a confederações"),
        ("2026-08-06", "Uefa rejeita desculpas"),
        ("2026-08-20", "Confederações estudam impeachment"),
        ("2026-11-11", "Infantino pode ser intimado"),
    ],
    "reconstrucao": [
        ("2026-07-28", "Carlo Ancelotti retorna ao Brasil"),
        ("2026-07-30", "Ancelotti se reúne com técnicos"),
        ("2026-09-09", "Convocação de Ancelotti traz ruptura"),
        ("2026-10-02", "mais de 90% de jogadores"),
        ("2026-11-13", "Integração com Seleção principal"),
    ],
    "nova-geracao": [
        ("2026-09-22", "Jair exalta aprendizado"),
        ("2026-09-23", "Bontempo revela expectativas"),
        ("2026-09-24", "Raphinha assume camisa 10"),
        ("2026-10-06", "Golden Boy 2026"),
        ("2026-10-31", "Alisson Santana faz dois golaços"),
        ("2026-11-28", "Mundial Sub-17: quem são as joias"),
    ],
    "mercado": [
        ("2026-08-05", "Real Madrid muda postura"),
        ("2026-08-06", "Vinicius Junior renova com o Real Madrid"),
        ("2026-08-10", "A pedido de Mourinho"),
        ("2026-10-09", "Endrick aceita empréstimo ao Milan"),
        ("2026-11-25", "Mbappé dá troféu de melhor do jogo"),
    ],
    "campo": [
        ("2026-09-25", "Ancelotti pede calma aos brasileiros"),
        ("2026-09-30", "Brasil vence Austrália"),
        ("2026-10-03", "Brasil domina a Índia"),
        ("2026-11-15", "não evita derrota do Brasil para o Japão"),
        ("2026-11-19", "A goleada da Seleção Brasileira"),
    ],
}

# ---------------------------------------------------------------------------
# Utilidades
# ---------------------------------------------------------------------------

WORD_RE = re.compile(r"[a-z0-9]+")


def strip_html(value: str | None) -> str:
    if not value:
        return ""
    text = re.sub(r"<[^>]+>", " ", value)
    text = text.replace("initialPluginText", " ")
    text = re.sub(r"\binitial\b|\bplugin\b|\btext\b", " ", text, flags=re.IGNORECASE)
    return " ".join(text.split())


def fold(value: str) -> str:
    decomposed = unicodedata.normalize("NFD", value)
    return "".join(c for c in decomposed if unicodedata.category(c) != "Mn")


def normalize_text(value: str | None) -> str:
    return " " + re.sub(r"[^a-z0-9]+", " ", fold(strip_html(value)).lower()) + " "


def news_text(news: dict[str, Any]) -> str:
    return normalize_text(
        " ".join(
            [
                news.get("titulo") or "",
                news.get("subtitulo") or "",
                news.get("resumo_original") or "",
            ]
        )
    )


def count_seed(text: str, seed: str) -> int:
    return text.count(" " + seed + " ")


def match_entity(text: str, aliases: list[str]) -> int:
    return sum(text.count(" " + alias + " ") for alias in aliases)


def iter_news(posts: list[dict[str, Any]]):
    for post in posts:
        fm = post["frontmatter"]
        destaque = fm.get("noticia_destaque")
        if isinstance(destaque, dict):
            yield post, "destaque", destaque
        for index, ref in enumerate(fm.get("noticias_referencia") or [], start=1):
            if isinstance(ref, dict):
                yield post, "referencia", ref


def classify(text: str) -> tuple[str, dict[str, int]]:
    scores = {
        theme["id"]: sum(count_seed(text, seed) for seed in theme["seeds"])
        for theme in THEMES
    }
    best = max(scores, key=scores.get)
    if scores[best] == 0:
        return "outros", scores
    return best, scores


def month_key(date: str) -> str:
    return date[:7]


def is_service_title(title: str) -> bool:
    """Filtra páginas de serviço/ao vivo que não servem como manchete do Wrapped."""
    lowered = fold(title).lower()
    patterns = [
        "ao vivo",
        "onde assistir",
        "onde vai passar",
        "horario e escalacoes",
        "veja horario",
        "minuto a minuto",
        "tempo real",
        "globoesporte.com",
        "amistosos da selecao brasileira 2026",
    ]
    return any(pattern in lowered for pattern in patterns)


MONTH_LABELS = {
    "2026-07": "Julho",
    "2026-08": "Agosto",
    "2026-09": "Setembro",
    "2026-10": "Outubro",
    "2026-11": "Novembro",
}


def top_entity(
    counter: Counter[str],
    first_seen: dict[str, str],
    limit: int = 10,
) -> list[dict[str, Any]]:
    return [
        {"name": name, "count": count, "firstSeen": first_seen.get(name, "")}
        for name, count in counter.most_common(limit)
    ]


def main() -> int:
    if not DATASET_PATH.exists():
        print(f"dataset não encontrado: {DATASET_PATH}", file=sys.stderr)
        return 1

    posts = json.loads(DATASET_PATH.read_text(encoding="utf-8"))
    posts.sort(key=lambda p: p["date"])

    # Capítulos vazios (sem título, notícias ou corpo) não entram no Wrapped.
    empty_posts = [
        p["date"]
        for p in posts
        if not strip_html(p["frontmatter"].get("titulo"))
        and not (p["frontmatter"].get("noticias_referencia") or [])
        and not p["frontmatter"].get("noticia_destaque")
        and not strip_html(p["body"])
    ]
    posts = [p for p in posts if p["date"] not in set(empty_posts)]

    dates = [dt.date.fromisoformat(p["date"]) for p in posts]
    start, end = dates[0], dates[-1]

    # ---------------------------------------------------------------- totals
    news_rows: list[dict[str, Any]] = []
    theme_counts: Counter[str] = Counter()
    theme_dates: dict[str, set[str]] = defaultdict(set)
    theme_posts: dict[str, set[str]] = defaultdict(set)

    source_counter: Counter[str] = Counter()
    source_first: dict[str, str] = {}

    entity_counters = {
        "people": Counter(),
        "clubs": Counter(),
        "competitions": Counter(),
    }
    entity_first: dict[str, dict[str, str]] = {
        "people": {},
        "clubs": {},
        "competitions": {},
    }
    entity_days: dict[str, dict[str, set[str]]] = {
        "people": defaultdict(set),
        "clubs": defaultdict(set),
        "competitions": defaultdict(set),
    }

    for post, role, news in iter_news(posts):
        text = news_text(news)
        theme, scores = classify(text)
        total_score = sum(scores.values())
        theme_counts[theme] += 1
        theme_dates[theme].add(post["date"])
        theme_posts[theme].add(post["file"])

        source = (news.get("fonte") or "Sem fonte").strip()
        source_counter[source] += 1
        source_first.setdefault(source, post["date"])

        for group, mapping in (
            ("people", PEOPLE),
            ("clubs", CLUBS),
            ("competitions", COMPETITIONS),
        ):
            for name, aliases in mapping.items():
                if match_entity(text, aliases):
                    entity_counters[group][name] += 1
                    entity_first[group].setdefault(name, post["date"])
                    entity_days[group][name].add(post["date"])

        news_rows.append(
            {
                "date": post["date"],
                "role": role,
                "title": strip_html(news.get("titulo")),
                "source": source,
                "url": news.get("url") or "",
                "chapter": post["frontmatter"].get("slug") or post["date"].replace("-", "/"),
                "theme": theme,
                "score": total_score,
            }
        )

    total_news = len(news_rows)
    total_words = sum(len(strip_html(p["body"]).split()) for p in posts)
    reading_minutes = math.ceil(total_words / READ_WORDS_PER_MINUTE)

    # -------------------------------------------------------------- periods
    def period_stats(period: str) -> dict[str, Any]:
        subset = [p for p in posts if p["period"] == period]
        subset_news = [n for n in news_rows if n["date"] in {p["date"] for p in subset}]
        words = sum(len(strip_html(p["body"]).split()) for p in subset)
        return {
            "label": "Antes do Novo Ciclo" if period == "ANC" else "Novo Ciclo",
            "start": subset[0]["date"] if subset else "",
            "end": subset[-1]["date"] if subset else "",
            "posts": len(subset),
            "news": len(subset_news),
            "words": words,
            "readingMinutes": math.ceil(words / READ_WORDS_PER_MINUTE),
            "share": round(len(subset_news) / total_news * 100, 1) if total_news else 0,
        }

    periods = {
        "anc": period_stats("ANC"),
        "dnc": period_stats("DNC"),
    }

    # -------------------------------------------------------------- monthly
    monthly: list[dict[str, Any]] = []
    for key in sorted({month_key(p["date"]) for p in posts}):
        month_posts = [p for p in posts if month_key(p["date"]) == key]
        month_news = [n for n in news_rows if month_key(n["date"]) == key]
        words = sum(len(strip_html(p["body"]).split()) for p in month_posts)
        theme_counter: Counter[str] = Counter(n["theme"] for n in month_news)
        top_theme = theme_counter.most_common(1)[0][0] if theme_counter else "outros"
        sources = Counter(n["source"] for n in month_news)
        monthly.append(
            {
                "key": key,
                "label": MONTH_LABELS.get(key, key),
                "posts": len(month_posts),
                "news": len(month_news),
                "words": words,
                "readingMinutes": math.ceil(words / READ_WORDS_PER_MINUTE),
                "topTheme": top_theme,
                "topSource": sources.most_common(1)[0][0] if sources else "",
                "start": month_posts[0]["date"],
                "end": month_posts[-1]["date"],
            }
        )

    # --------------------------------------------------------------- gaps
    gaps: list[dict[str, Any]] = []
    longest_streak = 1
    streak = 1
    streak_start = dates[0]
    best_streak = (dates[0], dates[0], 1)
    for previous, current in zip(dates, dates[1:]):
        delta = (current - previous).days
        if delta > 1:
            gaps.append(
                {
                    "after": previous.isoformat(),
                    "before": current.isoformat(),
                    "days": delta - 1,
                }
            )
            streak = 1
            streak_start = current
        else:
            streak += 1
            if streak > longest_streak:
                longest_streak = streak
                best_streak = (streak_start, current, streak)
    gaps.sort(key=lambda g: g["days"], reverse=True)

    # ------------------------------------------------------------- records
    news_per_day = Counter(n["date"] for n in news_rows)
    words_per_day = {
        p["date"]: len(strip_html(p["body"]).split()) for p in posts
    }
    busiest_date, busiest_news = news_per_day.most_common(1)[0]
    longest_date = max(words_per_day, key=words_per_day.get)
    busiest_post = next(p for p in posts if p["date"] == busiest_date)
    longest_post = next(p for p in posts if p["date"] == longest_date)

    # -------------------------------------------------------------- themes
    themes: list[dict[str, Any]] = []
    for theme in THEMES:
        rows = [n for n in news_rows if n["theme"] == theme["id"]]
        featured: list[dict[str, Any]] = []
        for date, fragment in FEATURED.get(theme["id"], []):
            match = next(
                (
                    n
                    for n in news_rows
                    if n["date"] == date
                    and fold(fragment).lower() in fold(n["title"]).lower()
                ),
                None,
            )
            if match is None:
                print(
                    f"aviso: manchete não encontrada em {theme['id']}: {date} — {fragment}",
                    file=sys.stderr,
                )
                continue
            featured.append(match)

        rows_sorted = sorted(
            (n for n in rows if not is_service_title(n["title"])),
            key=lambda n: (n["role"] == "destaque", n["score"]),
            reverse=True,
        )
        seen_titles: set[str] = set()
        top_news: list[dict[str, Any]] = []
        for candidate in featured + rows_sorted:
            key = fold(candidate["title"]).lower().strip()
            if key in seen_titles:
                continue
            seen_titles.add(key)
            top_news.append(candidate)
            if len(top_news) == 5:
                break
        month_counter = Counter(month_key(n["date"]) for n in rows)
        themes.append(
            {
                "id": theme["id"],
                "name": theme["name"],
                "short": theme["short"],
                "description": theme["description"],
                "news": len(rows),
                "posts": len(theme_posts[theme["id"]]),
                "share": round(len(rows) / total_news * 100, 1) if total_news else 0,
                "start": min((n["date"] for n in rows), default=""),
                "end": max((n["date"] for n in rows), default=""),
                "byMonth": [
                    {"key": key, "label": MONTH_LABELS.get(key, key), "news": month_counter[key]}
                    for key in sorted(month_counter)
                ],
                "topNews": [
                    {
                        "date": n["date"],
                        "title": n["title"],
                        "source": n["source"],
                        "url": n["url"],
                        "chapter": n["chapter"],
                        "role": n["role"],
                    }
                    for n in top_news
                ],
            }
        )
    themes.sort(key=lambda t: t["news"], reverse=True)

    others = [n for n in news_rows if n["theme"] == "outros"]

    # ------------------------------------------------------------ entities
    rankings = {
        group: top_entity(
            entity_counters[group],
            entity_first[group],
            limit=12 if group == "people" else 8,
        )
        for group in ("people", "clubs", "competitions")
    }
    for group in rankings:
        for entry in rankings[group]:
            entry["days"] = len(entity_days[group][entry["name"]])

    # ----------------------------------------------------------- highlights
    highlight_rows: list[dict[str, Any]] = []
    for item in HIGHLIGHTS:
        post = next((p for p in posts if p["date"] == item["date"]), None)
        if post is None:
            print(f"aviso: destaque sem capítulo: {item['date']}", file=sys.stderr)
            continue
        fm = post["frontmatter"]
        highlight_rows.append(
            {
                "date": item["date"],
                "kicker": item["kicker"],
                "reason": item["reason"],
                "title": strip_html(fm.get("titulo")),
                "subtitle": strip_html(fm.get("subtitulo")),
                "chapter": fm.get("slug") or item["date"].replace("-", "/"),
                "news": news_per_day.get(item["date"], 0),
            }
        )

    # ------------------------------------------------------------- calendar
    calendar = [
        {
            "date": p["date"],
            "news": news_per_day.get(p["date"], 0),
            "words": words_per_day.get(p["date"], 0),
            "title": strip_html(p["frontmatter"].get("titulo")),
            "chapter": p["frontmatter"].get("slug") or p["date"].replace("-", "/"),
        }
        for p in posts
    ]

    # ------------------------------------------------------------- timeline
    timeline = [
        {
            "date": p["date"],
            "title": strip_html(p["frontmatter"].get("titulo")),
            "subtitle": strip_html(p["frontmatter"].get("subtitulo")),
            "chapter": p["frontmatter"].get("slug") or p["date"].replace("-", "/"),
            "news": news_per_day.get(p["date"], 0),
            "theme": (
                Counter(n["theme"] for n in news_rows if n["date"] == p["date"]).most_common(1)[0][0]
                if news_per_day.get(p["date"], 0)
                else "outros"
            ),
        }
        for p in posts
    ]

    # ------------------------------------------------------------- outliers
    unmapped = [
        {
            "date": n["date"],
            "title": n["title"],
            "source": n["source"],
            "url": n["url"],
        }
        for n in others
    ]

    payload = {
        "meta": {
            "title": "Novo Ciclo Wrapped 2026",
            "subtitle": f"{(end - start).days + 1} dias rumo a 2030",
            "start": start.isoformat(),
            "end": end.isoformat(),
            "days": (end - start).days + 1,
            "weeks": round(((end - start).days + 1) / 7),
            "emptyPosts": empty_posts,
            "generatedFrom": "data/dataset.json",
            "wordsPerMinute": READ_WORDS_PER_MINUTE,
        },
        "totals": {
            "posts": len(posts),
            "news": total_news,
            "destaques": sum(1 for p in posts if isinstance(p["frontmatter"].get("noticia_destaque"), dict)),
            "references": sum(len(p["frontmatter"].get("noticias_referencia") or []) for p in posts),
            "words": total_words,
            "readingMinutes": reading_minutes,
            "sources": len(source_counter),
            "avgNewsPerPost": round(total_news / len(posts), 2),
            "avgWordsPerPost": round(total_words / len(posts), 1),
            "avgReadingMinutes": round(reading_minutes / len(posts), 1),
        },
        "periods": periods,
        "monthly": monthly,
        "sources": [
            {"name": name, "count": count, "firstSeen": source_first.get(name, "")}
            for name, count in source_counter.most_common()
        ],
        "themes": themes,
        "rankings": rankings,
        "records": {
            "busiest": {
                "date": busiest_date,
                "news": busiest_news,
                "title": strip_html(busiest_post["frontmatter"].get("titulo")),
                "chapter": busiest_post["frontmatter"].get("slug") or busiest_date.replace("-", "/"),
            },
            "longest": {
                "date": longest_date,
                "words": words_per_day[longest_date],
                "title": strip_html(longest_post["frontmatter"].get("titulo")),
                "chapter": longest_post["frontmatter"].get("slug") or longest_date.replace("-", "/"),
            },
            "longestStreak": {
                "start": best_streak[0].isoformat(),
                "end": best_streak[1].isoformat(),
                "days": best_streak[2],
            },
            "longestGap": gaps[0] if gaps else None,
            "gaps": gaps,
        },
        "highlights": highlight_rows,
        "calendar": calendar,
        "timeline": timeline,
        "methodology": {
            "classification": (
                "Cada notícia foi classificada no tema com mais termos-semente "
                "presentes no título, subtítulo e resumo original."
            ),
            "entities": (
                "Contagem de notícias em que cada pessoa, clube ou competição "
                "aparece, com lista curada de nomes e aliases."
            ),
            "unmapped": len(unmapped),
            "unmappedExamples": unmapped[:5],
        },
    }

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"Wrapped gerado: {OUTPUT_PATH}")
    print(f"  {payload['totals']['posts']} capítulos, {total_news} notícias")
    print(f"  {len(THEMES)} temas, {len(source_counter)} fontes")
    print(f"  {len(unmapped)} notícias sem tema")
    for theme in themes:
        print(f"  [{theme['news']:>3}] {theme['name']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
