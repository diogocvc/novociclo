#!/usr/bin/env python3
"""
Novo Ciclo — Refinamento dos grandes temas do período DNC.

Lê data/dataset.json e classifica cada notícia do DNC nos clusters candidatos
usando TF-IDF + termos-semente validados. Gera data/themes_dnc.json com:
  - tema atribuído por notícia (com score e grau de exclusividade)
  - estatísticas por tema (posts, notícias, datas de intensidade)
  - matriz de sobreposição entre temas
  - top notícias representativas por tema

Não altera content/. As decisões editoriais finais (escolher 3-5 temas do
Wrapped) continuam na etapa seguinte.
"""

from __future__ import annotations

import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = PROJECT_ROOT / "data" / "dataset.json"
OUTPUT_PATH = PROJECT_ROOT / "data" / "themes_dnc.json"

STOPWORDS = set(
    """
a o e de da do das dos em na no nas nos um uma para por com sem sobre aos as
ao que é sao foi como mais os se ja ate tambem suas seu sua isso este esta
esses essas entre apos fazer faz nova novo grupo entidades entidade clube
clubes selecao seleção jogador jogadores técnico federações federacao deve
pode estao esta pelo pela ser ter tem vem foram depois ainda assim muito
todos todas outro outra outros outras cada nenhum nenhuma seja fosse mesmo
melhores . , ! ? : ; 1 2 3 4 5 6 7 8 9 0 ' " ( ) [ ] { }
""".split()
)

# Termos-semente por cluster — derivados empiricamente da 1a passada.
SEEDS: dict[str, list[str]] = {
    "F": [
        "infantino", "ffe", "fifpro", "renúncia", "renuncia", "reeleição",
        "boicote", "boicotar", "sindicato", "confederações", "uefa", "concacaf",
        "afc", "desculpas", "escândalo da fifa", "carta conjunta", "liderança",
        "venda de ações", "fifa forward", "presidente da fifa", "fifa empresa",
    ],
    "M": [
        "endrick", "vini", "vinicius", "renovação", "renovacao", "empréstimo",
        "emprestimo", "transferência", "transferencia", "real madrid", "arsenal",
        "roma", "proposta", "contrato", "camisa 9", "fabinho", "bruno guimarães",
        "livre no mercado", "janela de transferências", "galatasaray", "al-ittihad",
        "aston villa", "monitorado", "libere",
    ],
    "S": [
        "ancelotti", "cbf", "seleção brasileira", "selecao brasileira", "amistoso",
        "convocação", "convocacao", "novo ciclo", "comissão técnica", "seleções de base",
        "granja comary", "planejamento", "promessas", "meio-campistas",
        "recomeço", "olimpíada", "eliminatórias", "volta ao brasil", "novo time",
        "missão do próximo ciclo",
    ],
    "C": [
        "argentina", "espanha", "inglaterra", "prorrogação", "prolongamento",
        "messi", "kane", "rodri", "mais bonito", "pelé", "camisa de pelé",
        "supercopa", "haaland", "mbappé", "enzo fernandez", "cabo verde",
        "mls", "bola de ouro", "frança x", "final da copa",
    ],
}
CLUSTER_NAMES = {
    "F": "Crise FIFA / caso Infantino",
    "M": "Mercado da bola / janela de transferências",
    "S": "Reconstrução da Seleção / era Ancelotti-CBF",
    "C": "Pós-Copa imediato / final e legado do Mundial",
}

WORD_RE = re.compile(r"[a-zà-ú0-9]+")


def normalize(text: str) -> str:
    return " ".join(text.split()).lower()


def tokenize(text: str) -> list[str]:
    text = re.sub(r"<[^>]+>", " ", text)
    tokens = WORD_RE.findall(normalize(text))
    return [
        t
        for t in tokens
        if len(t) > 2 and t not in STOPWORDS and "initialplugin" not in t
    ]


def load_items() -> list[dict[str, Any]]:
    posts = json.loads(DATASET_PATH.read_text(encoding="utf-8"))
    items: list[dict[str, Any]] = []
    for post in posts:
        if post["period"] != "DNC":
            continue
        fm = post["frontmatter"]
        destaque = fm.get("noticia_destaque")
        refs = fm.get("noticias_referencia") or []
        all_news: list[tuple[str, int, dict[str, Any]]] = []
        if isinstance(destaque, dict):
            all_news.append(("destaque", 0, destaque))
        for i, r in enumerate(refs, start=1):
            if isinstance(r, dict):
                all_news.append(("referencia", i, r))
        for role, index, news in all_news:
            text = " ".join(
                [
                    news.get("titulo") or "",
                    news.get("subtitulo") or "",
                    news.get("resumo_original") or "",
                ]
            )
            items.append(
                {
                    "file": post["file"],
                    "date": post["date"],
                    "role": role,
                    "reference_index": index,
                    "id": news.get("id") or "",
                    "titulo": news.get("titulo") or "",
                    "fonte": news.get("fonte") or "",
                    "tokens": tokenize(text),
                }
            )
    return items


def compute_tfidf(items: list[dict[str, Any]]) -> tuple[dict[str, float], list[dict[str, float]]]:
    n = len(items)
    doc_freq: Counter[str] = Counter()
    term_counts: list[Counter[str]] = []
    for item in items:
        tc = Counter(item["tokens"])
        term_counts.append(tc)
        for t in tc:
            doc_freq[t] += 1

    idf: dict[str, float] = {}
    for t, df in doc_freq.items():
        idf[t] = math.log(1.0 + n / (1.0 + df))

    tfidf_docs: list[dict[str, float]] = []
    for tc in term_counts:
        total = sum(tc.values()) or 1
        doc_tfidf = {t: (c / total) * idf[t] for t, c in tc.items()}
        tfidf_docs.append(doc_tfidf)
    return idf, tfidf_docs


def match_seed(item_text: str, seed: list[str]) -> float:
    """Pesquisa os termos-semente no texto (com variantes sem acento)."""
    text = " " + normalize(item_text) + " "
    score = 0.0
    for s in seed:
        variants = {s, s.replace("é", "e").replace("ã", "a").replace("ç", "c").replace("í", "i").replace("ê", "e").replace("ó", "o")}
        for v in variants:
            if " " in v:
                if v in text:
                    score += 1.0
                else:
                    score += 0.0
            else:
                if re.search(r"(?<![a-zà-ú])" + re.escape(v), text):
                    score += 1.0
                # sem tolerancia fonicica nesta etapa
    return score


def main() -> int:
    if not DATASET_PATH.exists():
        print(f"dataset não encontrado: {DATASET_PATH}", file=sys.stderr)
        return 1

    items = load_items()
    print(f"Notícias DNC analisadas: {len(items)}")

    base_text = {
        i: " ".join(item["tokens"])
        for i, item in enumerate(items)
    }

    assignments: list[dict[str, Any]] = []
    cluster_item_idx: dict[str, list[int]] = defaultdict(list)
    for i, item in enumerate(items):
        text = base_text[i]
        scores = {c: match_seed(text, seeds) for c, seeds in SEEDS.items()}
        total = sum(scores.values())
        scores_norm = {c: round(v / total, 4) if total else 0.0 for c, v in scores.items()}
        if total == 0:
            assignments.append({**item, "cluster": "O", "score": 0.0, "confidence": 0.0, "overlap": [], "scores": scores_norm})
            continue
        best = max(scores, key=scores.get)
        top = sorted(scores.items(), key=lambda kv: -kv[1])
        confidence = top[0][1] / total
        overlap = [c for c, v in top if c != best and (v / total) >= 0.2]
        assignments.append(
            {
                **item,
                "cluster": best,
                "score": round(top[0][1], 2),
                "confidence": round(confidence, 3),
                "overlap": overlap,
                "scores": scores_norm,
            }
        )
        if best != "O":
            cluster_item_idx[best].append(i)

    def has_seed(field: str, seed_variants: list[str]) -> bool:
        return any(
            re.search(r"(?<![a-zà-ú])" + re.escape(v), normalize(field).lower())
            for v in seed_variants
        )

    # Top representativas por cluster usando o campo titulo
    results: dict[str, Any] = {}
    for c in ["F", "M", "S", "C"]:
        ids = cluster_item_idx[c]
        group = [assignments[i] for i in ids]
        dates = sorted({a["date"] for a in group})
        posts = sorted({a["file"] for a in group})
        by_date: dict[str, int] = Counter(a["date"] for a in group)
        top_news = sorted(
            group, key=lambda a: (a["score"], a["confidence"]), reverse=True
        )[:5]
        results[c] = {
            "name": CLUSTER_NAMES[c],
            "news_count": len(group),
            "post_count": len(posts),
            "posts": posts,
            "dates": dates,
            "intensity_by_date": dict(sorted(by_date.items())),
            "peak_dates": sorted(
                (d for d in by_date if by_date[d] == max(by_date.values(), default=0))
            ),
            "top_news": [
                {
                    "file": a["file"],
                    "date": a["date"],
                    "role": a["role"],
                    "fonte": a["fonte"],
                    "titulo": a["titulo"],
                    "score": a["score"],
                    "confidence": a["confidence"],
                }
                for a in top_news
            ],
        }
        print(f"\n[{c}] {CLUSTER_NAMES[c]}: {len(group)} notícias, {len(posts)} posts")
        print(f"    datas: {dates}")

    # matriz de sobreposição — conta notícias onde ambos os temas estão ativos
    overlap = {c1: {c2: 0 for c2 in ["F", "M", "S", "C"]} for c1 in ["F", "M", "S", "C"]}
    for a in assignments:
        if a["cluster"] == "O":
            continue
        cs = [a["cluster"]] + a["overlap"]
        for x in cs:
            for y in cs:
                if x != y:
                    overlap[x][y] += 1
    results["_overlap"] = {c: overlap[c] for c in ["F", "M", "S", "C"]}
    results["_all_assignments"] = assignments

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(
        json.dumps(
            {
                "source": "data/dataset.json",
                "scope": "DNC",
                "clusters": results,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"\nwrite: {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())