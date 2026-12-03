#!/usr/bin/env python3
"""
Novo Ciclo — Investigação editorial do Wrapped 2026.

Lê data/dataset.json e produz data/wrapped_investigation.json com métricas
deduplicadas (por URL canônica), evolução mensal de protagonistas e temas,
sobreposições, candidatos a momentos narrativos e curiosidades.

Não altera content/, src/data/wrapped-2026.json nem o site.

Uso:
    TZ=UTC python3 scripts/investigate_wrapped.py
"""

from __future__ import annotations

import datetime as dt
import json
import math
import re
import sys
import urllib.parse
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
sys.path.insert(0, str(SCRIPT_DIR))

from analyze_wrapped import (  # noqa: E402
    CLUBS,
    COMPETITIONS,
    MONTH_LABELS,
    PEOPLE,
    THEMES,
    classify,
    fold,
    is_service_title,
    match_entity,
    news_text,
    strip_html,
)

DATASET_PATH = PROJECT_ROOT / "data" / "dataset.json"
OUTPUT_PATH = PROJECT_ROOT / "data" / "wrapped_investigation.json"

MONTHS = ["2026-07", "2026-08", "2026-09", "2026-10", "2026-11"]
MATCH_DAYS = ["2026-09-25", "2026-09-30", "2026-10-03", "2026-11-15", "2026-11-19"]
THEME_IDS = [t["id"] for t in THEMES]
THEME_NAMES = {t["id"]: t["name"] for t in THEMES}


# ---------------------------------------------------------------------------
# Utilidades
# ---------------------------------------------------------------------------


def canonical_url(url: str) -> str:
    raw = (url or "").strip()
    if not raw:
        return ""
    parsed = urllib.parse.urlsplit(raw)
    host = parsed.netloc.replace("www.", "").lower()
    path = parsed.path.rstrip("/").lower()
    return f"{host}{path}"


def month_of(date: str) -> str:
    return date[:7]


def pct(part: float, total: float) -> float:
    return round(part / total * 100, 1) if total else 0.0


def delta_pp(current: float, previous: float) -> float:
    return round(current - previous, 1)


def top_counter(counter: Counter[str], limit: int = 5) -> list[dict[str, Any]]:
    return [{"name": k, "count": v} for k, v in counter.most_common(limit)]


def story_theme_scores(text: str) -> dict[str, int]:
    _, scores = classify(text)
    return scores


def best_theme(scores: dict[str, int]) -> str:
    if not scores or max(scores.values()) == 0:
        return "outros"
    return max(scores, key=scores.get)


def is_noise(story: dict[str, Any]) -> bool:
    """Conteúdo fora do escopo da Seleção masculina principal."""
    text = fold(story["title"]).lower()
    url = story.get("url", "").lower()
    patterns = [
        "selecao feminina",
        "seleção feminina",
        "selecao brasileira feminina",
        "arthur elias",
        "guerreiras do k-pop",
        "jardine relembra",
        "esgrima",
        "guilherme toldo",
    ]
    return any(p in text or p in url for p in patterns)


# ---------------------------------------------------------------------------
# Carga e deduplicação
# ---------------------------------------------------------------------------


def load_data() -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    posts = json.loads(DATASET_PATH.read_text(encoding="utf-8"))
    posts.sort(key=lambda p: p["date"])

    empty_posts = [
        p["date"]
        for p in posts
        if not strip_html(p["frontmatter"].get("titulo"))
        and not (p["frontmatter"].get("noticias_referencia") or [])
        and not p["frontmatter"].get("noticia_destaque")
        and not strip_html(p["body"])
    ]
    posts = [p for p in posts if p["date"] not in set(empty_posts)]

    slots: list[dict[str, Any]] = []
    stories: dict[str, dict[str, Any]] = {}

    for post in posts:
        fm = post["frontmatter"]
        news_items: list[tuple[str, dict[str, Any]]] = []
        if isinstance(fm.get("noticia_destaque"), dict):
            news_items.append(("destaque", fm["noticia_destaque"]))
        for index, ref in enumerate(fm.get("noticias_referencia") or [], start=1):
            if isinstance(ref, dict):
                news_items.append((f"referencia[{index}]", ref))

        for role, news in news_items:
            url = news.get("url") or ""
            key = canonical_url(url) or f"title:{fold(news.get('titulo') or '').lower().strip()}"
            text = news_text(news)
            scores = story_theme_scores(text)
            theme = best_theme(scores)
            entities = {
                "people": [
                    name for name, aliases in PEOPLE.items() if match_entity(text, aliases)
                ],
                "clubs": [
                    name for name, aliases in CLUBS.items() if match_entity(text, aliases)
                ],
                "competitions": [
                    name
                    for name, aliases in COMPETITIONS.items()
                    if match_entity(text, aliases)
                ],
            }

            slot = {
                "date": post["date"],
                "chapter": fm.get("slug") or post["date"].replace("-", "/"),
                "role": role,
                "key": key,
                "title": strip_html(news.get("titulo")),
                "source": (news.get("fonte") or "Sem fonte").strip(),
                "url": url,
                "thumbnail": news.get("thumbnail") or "",
                "theme": theme,
                "themeScores": scores,
                "entities": entities,
            }
            slots.append(slot)

            if key not in stories:
                stories[key] = {
                    "key": key,
                    "title": slot["title"],
                    "summary": strip_html(news.get("resumo_original")),
                    "source": slot["source"],
                    "url": url,
                    "thumbnail": slot["thumbnail"],
                    "firstDate": post["date"],
                    "lastDate": post["date"],
                    "dates": [post["date"]],
                    "chapters": [slot["chapter"]],
                    "roles": [role],
                    "slots": 1,
                    "theme": theme,
                    "themeScores": scores,
                    "entities": entities,
                }
            else:
                story = stories[key]
                story["lastDate"] = post["date"]
                story["dates"].append(post["date"])
                story["chapters"].append(slot["chapter"])
                story["roles"].append(role)
                story["slots"] += 1
                if not story["thumbnail"] and slot["thumbnail"]:
                    story["thumbnail"] = slot["thumbnail"]
                # Mantém o título mais informativo (não a página de serviço).
                if is_service_title(story["title"]) and not is_service_title(slot["title"]):
                    story["title"] = slot["title"]
                    story["url"] = slot["url"]
                elif len(slot["title"]) > len(story["title"]) and not is_service_title(slot["title"]):
                    story["title"] = slot["title"]
                    story["url"] = slot["url"]

    story_list = sorted(stories.values(), key=lambda s: (s["firstDate"], s["title"]))
    for story in story_list:
        story["dates"] = sorted(set(story["dates"]))
        story["chapters"] = sorted(set(story["chapters"]))
        story["roles"] = sorted(set(story["roles"]))
        story["isDestaque"] = "destaque" in story["roles"]
        story["isNoise"] = is_noise(story)
        story["month"] = month_of(story["firstDate"])
    return posts, slots, story_list


# ---------------------------------------------------------------------------
# Protagonistas
# ---------------------------------------------------------------------------


def analyze_people(
    posts: list[dict[str, Any]], slots: list[dict[str, Any]], stories: list[dict[str, Any]]
) -> dict[str, Any]:
    posts_by_month = Counter(month_of(p["date"]) for p in posts)
    result: dict[str, Any] = {"groups": {}}

    for group, mapping in (("people", PEOPLE), ("clubs", CLUBS), ("competitions", COMPETITIONS)):
        entries: list[dict[str, Any]] = []
        names = list(mapping.keys())
        for name in names:
            group_stories = [s for s in stories if name in s["entities"][group]]
            group_slots = [s for s in slots if name in s["entities"][group]]
            if not group_stories and not group_slots:
                continue

            monthly_unique = Counter(month_of(s["firstDate"]) for s in group_stories)
            monthly_days = defaultdict(set)
            monthly_slots = Counter()
            for slot in group_slots:
                monthly_days[month_of(slot["date"])].add(slot["date"])
                monthly_slots[month_of(slot["date"])] += 1

            theme_counter = Counter(s["theme"] for s in group_stories)
            month_rows = []
            for month in MONTHS:
                month_rows.append(
                    {
                        "month": month,
                        "label": MONTH_LABELS[month],
                        "uniqueNews": monthly_unique[month],
                        "shareOfMonth": pct(monthly_unique[month], sum(1 for s in stories if s["month"] == month)),
                        "days": len(monthly_days[month]),
                        "shareOfDays": pct(len(monthly_days[month]), posts_by_month[month]),
                        "mentions": monthly_slots[month],
                    }
                )

            peak = max(month_rows, key=lambda r: (r["uniqueNews"], r["days"], r["mentions"]))
            entries.append(
                {
                    "name": name,
                    "uniqueNews": len(group_stories),
                    "slots": len(group_slots),
                    "days": len({s["date"] for s in group_slots}),
                    "firstSeen": min((s["firstDate"] for s in group_stories), default=""),
                    "lastSeen": max((s["lastDate"] for s in group_stories), default=""),
                    "peakMonth": peak["month"],
                    "peakLabel": peak["label"],
                    "byMonth": month_rows,
                    "themes": top_counter(theme_counter, limit=6),
                    "topStories": [
                        {
                            "date": s["firstDate"],
                            "title": s["title"],
                            "source": s["source"],
                            "url": s["url"],
                            "theme": s["theme"],
                            "isDestaque": s["isDestaque"],
                            "isNoise": s["isNoise"],
                        }
                        for s in sorted(
                            group_stories,
                            key=lambda s: (s["isDestaque"], s["slots"], s["firstDate"]),
                            reverse=True,
                        )[:8]
                    ],
                }
            )

        entries.sort(key=lambda e: (e["uniqueNews"], e["days"]), reverse=True)
        result["groups"][group] = entries

    # Trajetórias: maior alta e maior queda entre meses consecutivos (pessoas)
    trajectories = []
    for entry in result["groups"]["people"]:
        shares = {row["month"]: row["shareOfMonth"] for row in entry["byMonth"]}
        changes = []
        for previous, current in zip(MONTHS, MONTHS[1:]):
            changes.append(
                {
                    "from": previous,
                    "to": current,
                    "delta": delta_pp(shares[current], shares[previous]),
                }
            )
        best_rise = max(changes, key=lambda c: c["delta"])
        best_fall = min(changes, key=lambda c: c["delta"])
        trajectories.append(
            {
                "name": entry["name"],
                "rise": best_rise,
                "fall": best_fall,
                "shares": shares,
                "firstSeen": entry["firstSeen"],
                "lastSeen": entry["lastSeen"],
            }
        )
    result["trajectories"] = sorted(trajectories, key=lambda t: t["rise"]["delta"], reverse=True)
    return result


# ---------------------------------------------------------------------------
# Temas
# ---------------------------------------------------------------------------


def analyze_themes(
    posts: list[dict[str, Any]], slots: list[dict[str, Any]], stories: list[dict[str, Any]]
) -> dict[str, Any]:
    posts_by_month = Counter(month_of(p["date"]) for p in posts)
    monthly_unique_total = Counter(s["month"] for s in stories)
    monthly_slot_total = Counter(month_of(s["date"]) for s in slots)

    matrix = []
    for month in MONTHS:
        month_stories = [s for s in stories if s["month"] == month]
        month_slots = [s for s in slots if month_of(s["date"]) == month]
        row: dict[str, Any] = {
            "month": month,
            "label": MONTH_LABELS[month],
            "posts": posts_by_month[month],
            "uniqueNews": len(month_stories),
            "mentions": len(month_slots),
            "themes": {},
        }
        for theme in THEMES:
            tid = theme["id"]
            unique = sum(1 for s in month_stories if s["theme"] == tid)
            mentions = sum(1 for s in month_slots if s["theme"] == tid)
            days = len({s["date"] for s in month_slots if s["theme"] == tid})
            row["themes"][tid] = {
                "name": theme["name"],
                "uniqueNews": unique,
                "shareUnique": pct(unique, len(month_stories)),
                "mentions": mentions,
                "shareMentions": pct(mentions, len(month_slots)),
                "days": days,
                "shareDays": pct(days, posts_by_month[month]),
            }
        ranking = sorted(
            row["themes"].items(), key=lambda kv: (kv[1]["uniqueNews"], kv[1]["days"]), reverse=True
        )
        row["ranking"] = [
            {
                "theme": tid,
                "name": data["name"],
                "uniqueNews": data["uniqueNews"],
                "shareUnique": data["shareUnique"],
                "days": data["days"],
                "shareDays": data["shareDays"],
            }
            for tid, data in ranking
        ]
        row["dominant"] = row["ranking"][0]["theme"] if row["ranking"] else ""
        row["topThree"] = row["ranking"][:3]
        matrix.append(row)

    # Variação mês a mês por tema (shareUnique em p.p.)
    monthly_changes = []
    for theme in THEMES:
        tid = theme["id"]
        shares = {row["month"]: row["themes"][tid]["shareUnique"] for row in matrix}
        changes = []
        for previous, current in zip(MONTHS, MONTHS[1:]):
            changes.append(
                {
                    "from": previous,
                    "to": current,
                    "delta": delta_pp(shares[current], shares[previous]),
                }
            )
        monthly_changes.append(
            {
                "theme": tid,
                "name": theme["name"],
                "shares": shares,
                "changes": changes,
                "biggestRise": max(changes, key=lambda c: c["delta"]),
                "biggestFall": min(changes, key=lambda c: c["delta"]),
            }
        )

    # Sobreposição: notícias com score > 0 em mais de um tema
    overlaps = []
    for story in stories:
        active = [tid for tid, score in story["themeScores"].items() if score > 0]
        if len(active) > 1:
            overlaps.append({"story": story, "active": active})
    pair_counts = Counter()
    for item in overlaps:
        active = sorted(item["active"])
        for i, a in enumerate(active):
            for b in active[i + 1:]:
                pair_counts[(a, b)] += 1

    overlap_matrix = []
    for a in THEME_IDS:
        for b in THEME_IDS:
            if a < b:
                overlap_matrix.append(
                    {
                        "a": a,
                        "b": b,
                        "aName": THEME_NAMES[a],
                        "bName": THEME_NAMES[b],
                        "count": pair_counts[(a, b)],
                    }
                )
    overlap_matrix.sort(key=lambda r: r["count"], reverse=True)

    # Sobreposição explícita reconstrução × nova geração
    rec_gen = [item for item in overlaps if {"reconstrucao", "nova-geracao"}.issubset(item["active"])]

    # Jogadores presentes nos dois temas
    rec_gen_people = Counter()
    for item in rec_gen:
        for person in item["story"]["entities"]["people"]:
            rec_gen_people[person] += 1

    # Sobreposição estrita reconstrução × nova geração:
    # os dois temas precisam ser os dois maiores da notícia, e o menor
    # precisa ter pontuação >= 2 e >= 50% do maior.
    def rec_gen_strict(story: dict[str, Any]) -> tuple[int, int] | None:
        scores = story["themeScores"]
        rec = scores.get("reconstrucao", 0)
        gen = scores.get("nova-geracao", 0)
        top, second = max(rec, gen), min(rec, gen)
        if top == 0 or second < 2 or second < 0.5 * top:
            return None
        others = [
            score
            for tid, score in scores.items()
            if tid not in ("reconstrucao", "nova-geracao")
        ]
        if others and max(others) >= top:
            return None
        return top, second

    rec_gen_strict_stories = []
    for story in stories:
        pair = rec_gen_strict(story)
        if pair is None:
            continue
        rec_gen_strict_stories.append(
            {
                "story": story,
                "top": pair[0],
                "second": pair[1],
            }
        )

    rec_gen_strict_people = Counter()
    for item in rec_gen_strict_stories:
        for person in item["story"]["entities"]["people"]:
            rec_gen_strict_people[person] += 1

    # Semana a semana: temas por semana (primeira data)
    weekly: dict[str, dict[str, int]] = {}
    for story in stories:
        d = dt.date.fromisoformat(story["firstDate"])
        week_start = d - dt.timedelta(days=d.weekday())
        key = week_start.isoformat()
        weekly.setdefault(key, {tid: 0 for tid in THEME_IDS + ["outros"]})
        weekly[key][story["theme"]] += 1
    weekly_rows = []
    for key in sorted(weekly):
        row = weekly[key]
        total = sum(row.values())
        dominant = max(row, key=row.get) if total else ""
        weekly_rows.append(
            {
                "weekStart": key,
                "total": total,
                "dominant": dominant,
                "dominantName": THEME_NAMES.get(dominant, dominant),
                **{tid: row[tid] for tid in THEME_IDS},
            }
        )

    result = {
        "matrix": matrix,
        "monthlyChanges": monthly_changes,
        "overlaps": {
            "storiesWithMoreThanOneTheme": len(overlaps),
            "matrix": overlap_matrix,
            "reconstructionNewGeneration": {
                "count": len(rec_gen),
                "people": top_counter(rec_gen_people, limit=12),
                "examples": [
                    {
                        "date": item["story"]["firstDate"],
                        "title": item["story"]["title"],
                        "source": item["story"]["source"],
                        "url": item["story"]["url"],
                        "active": item["active"],
                    }
                    for item in rec_gen[:8]
                ],
                "strict": {
                    "count": len(rec_gen_strict_stories),
                    "withAncelotti": sum(
                        1
                        for item in rec_gen_strict_stories
                        if "Carlo Ancelotti" in item["story"]["entities"]["people"]
                    ),
                    "byMonth": dict(
                        Counter(item["story"]["month"] for item in rec_gen_strict_stories)
                    ),
                    "people": top_counter(rec_gen_strict_people, limit=15),
                    "stories": [
                        {
                            "date": item["story"]["firstDate"],
                            "title": item["story"]["title"],
                            "source": item["story"]["source"],
                            "url": item["story"]["url"],
                            "theme": item["story"]["theme"],
                            "top": item["top"],
                            "second": item["second"],
                        }
                        for item in rec_gen_strict_stories
                    ],
                },
            },
        },
        "weekly": weekly_rows,
    }
    return result


# ---------------------------------------------------------------------------
# Curiosidades
# ---------------------------------------------------------------------------


def analyze_curiosities(
    posts: list[dict[str, Any]], slots: list[dict[str, Any]], stories: list[dict[str, Any]]
) -> dict[str, Any]:
    posts_by_date = {p["date"]: p for p in posts}
    dates = sorted(posts_by_date)
    unique_by_date = Counter(s["firstDate"] for s in stories)
    slots_by_date = Counter(s["date"] for s in slots)

    # Semana (janela móvel de 7 dias) com mais notícias únicas
    best_week = None
    for i, start in enumerate(dates):
        end = (dt.date.fromisoformat(start) + dt.timedelta(days=6)).isoformat()
        window = [d for d in dates if start <= d <= end]
        if not window:
            continue
        unique = sum(unique_by_date[d] for d in window)
        mentions = sum(slots_by_date[d] for d in window)
        if best_week is None or (unique, mentions) > (best_week["uniqueNews"], best_week["mentions"]):
            best_week = {
                "start": start,
                "end": end,
                "days": len(window),
                "uniqueNews": unique,
                "mentions": mentions,
                "chapters": window,
            }

    # Mês com maior concentração (notícias únicas por capítulo)
    month_rows = []
    for month in MONTHS:
        count_posts = sum(1 for p in posts if month_of(p["date"]) == month)
        count_unique = sum(1 for s in stories if s["month"] == month)
        count_mentions = sum(1 for s in slots if month_of(s["date"]) == month)
        month_rows.append(
            {
                "month": month,
                "label": MONTH_LABELS[month],
                "posts": count_posts,
                "uniqueNews": count_unique,
                "mentions": count_mentions,
                "uniquePerPost": round(count_unique / count_posts, 2) if count_posts else 0,
                "mentionsPerPost": round(count_mentions / count_posts, 2) if count_posts else 0,
            }
        )

    # Diversidade de temas por dia
    theme_by_date: dict[str, Counter[str]] = defaultdict(Counter)
    for story in stories:
        theme_by_date[story["firstDate"]][story["theme"]] += 1
    theme_diversity = []
    for date, counter in theme_by_date.items():
        theme_diversity.append(
            {
                "date": date,
                "themes": len(counter),
                "dominant": counter.most_common(1)[0][0],
                "counts": dict(counter),
            }
        )
    theme_diversity.sort(key=lambda r: (r["themes"], sum(r["counts"].values())), reverse=True)

    # Concentração de fonte por dia (slots)
    source_day = []
    for date in dates:
        counter = Counter(s["source"] for s in slots if s["date"] == date)
        if not counter:
            continue
        source, count = counter.most_common(1)[0]
        source_day.append(
            {
                "date": date,
                "source": source,
                "count": count,
                "total": sum(counter.values()),
                "share": pct(count, sum(counter.values())),
            }
        )
    source_day.sort(key=lambda r: (r["share"], r["count"]), reverse=True)

    # Protagonistas por capítulo
    chapter_people = []
    for p in posts:
        chapter_slots = [s for s in slots if s["date"] == p["date"]]
        people = sorted({person for s in chapter_slots for person in s["entities"]["people"]})
        clubs = sorted({club for s in chapter_slots for club in s["entities"]["clubs"]})
        chapter_people.append(
            {
                "date": p["date"],
                "people": people,
                "peopleCount": len(people),
                "clubs": clubs,
                "clubsCount": len(clubs),
                "themes": sorted({s["theme"] for s in chapter_slots}),
                "themeCount": len({s["theme"] for s in chapter_slots}),
            }
        )
    chapter_people.sort(key=lambda r: (r["peopleCount"], r["clubsCount"]), reverse=True)

    # Pessoa com mais notícias em um único dia
    person_day = Counter()
    for slot in slots:
        for person in slot["entities"]["people"]:
            person_day[(slot["date"], person)] += 1
    person_day_rows = [
        {"date": d, "person": person, "count": count}
        for (d, person), count in person_day.most_common(15)
    ]

    # Maior sequência de dias com presença por pessoa
    streaks = []
    for person in PEOPLE:
        present = sorted({s["date"] for s in slots if person in s["entities"]["people"]})
        best = (None, None, 0)
        current_start = None
        previous = None
        length = 0
        for date in present:
            current = dt.date.fromisoformat(date)
            if previous and (current - previous).days == 1:
                length += 1
            else:
                current_start = date
                length = 1
            if length > best[2]:
                best = (current_start, date, length)
            previous = current
        if best[2] >= 2:
            streaks.append({"person": person, "start": best[0], "end": best[1], "days": best[2]})
    streaks.sort(key=lambda r: r["days"], reverse=True)

    # Co-ocorrência pessoa × clube
    person_club = Counter()
    for story in stories:
        for person in story["entities"]["people"]:
            for club in story["entities"]["clubs"]:
                person_club[(person, club)] += 1
    person_club_rows = [
        {"person": p, "club": c, "count": n}
        for (p, c), n in person_club.most_common(20)
    ]

    # Co-ocorrência pessoa × pessoa (pares com pelo menos 5 notícias)
    person_pair = Counter()
    pair_dates: dict[tuple[str, str], set[str]] = defaultdict(set)
    for story in stories:
        people = sorted(story["entities"]["people"])
        for index, first in enumerate(people):
            for second in people[index + 1:]:
                person_pair[(first, second)] += 1
                pair_dates[(first, second)].add(story["firstDate"])
    person_pair_rows = [
        {
            "a": a,
            "b": b,
            "count": n,
            "dates": sorted(pair_dates[(a, b)]),
        }
        for (a, b), n in person_pair.most_common(20)
        if n >= 5
    ]


    # Notícias que conectam 2026 e 2030
    bridge = []
    for story in stories:
        text = fold(story["title"] + " " + story["summary"]).lower()
        has_2026 = "copa do mundo 2026" in text or "copa 2026" in text or "mundial 2026" in text
        has_2030 = "copa do mundo 2030" in text or "copa 2030" in text or "mundial 2030" in text
        if has_2026 and has_2030:
            bridge.append(story)
    bridge_rows = [
        {
            "date": s["firstDate"],
            "title": s["title"],
            "source": s["source"],
            "url": s["url"],
            "theme": s["theme"],
        }
        for s in bridge
    ]

    # O que dominou nos dias de jogo
    match_days = []
    for date in MATCH_DAYS:
        if date not in posts_by_date:
            continue
        day_stories = [s for s in stories if s["firstDate"] == date]
        day_slots = [s for s in slots if s["date"] == date]
        theme_counter = Counter(s["theme"] for s in day_slots)
        match_days.append(
            {
                "date": date,
                "chapter": posts_by_date[date]["frontmatter"].get("slug"),
                "title": strip_html(posts_by_date[date]["frontmatter"].get("titulo")),
                "uniqueNews": len(day_stories),
                "mentions": len(day_slots),
                "themes": top_counter(theme_counter, limit=6),
                "people": top_counter(
                    Counter(p for s in day_slots for p in s["entities"]["people"]), limit=8
                ),
            }
        )

    # Notícias de serviço e conteúdo fora do escopo
    noise = [s for s in stories if s["isNoise"]]
    service = [s for s in stories if is_service_title(s["title"])]

    return {
        "busiestWeek": best_week,
        "monthlyDensity": month_rows,
        "themeDiversity": theme_diversity[:10],
        "sourceConcentration": source_day[:10],
        "chaptersWithMostPeople": chapter_people[:10],
        "personDay": person_day_rows,
        "streaks": streaks[:12],
        "personClubCooccurrence": person_club_rows,
        "personCooccurrence": person_pair_rows,
        "bridge2026to2030": bridge_rows,
        "matchDays": match_days,
        "noise": {
            "count": len(noise),
            "stories": [
                {
                    "date": s["firstDate"],
                    "title": s["title"],
                    "source": s["source"],
                    "url": s["url"],
                }
                for s in noise
            ],
        },
        "servicePages": {
            "count": len(service),
            "stories": [
                {
                    "date": s["firstDate"],
                    "title": s["title"],
                    "source": s["source"],
                    "url": s["url"],
                }
                for s in service
            ],
        },
    }


# ---------------------------------------------------------------------------
# Candidatos para a seção C
# ---------------------------------------------------------------------------


def analyze_candidates(stories: list[dict[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for theme in THEMES:
        tid = theme["id"]
        rows = [s for s in stories if s["theme"] == tid and not s["isNoise"]]
        rows.sort(key=lambda s: (s["firstDate"], s["isDestaque"], s["slots"]))
        # Candidatos por terço temporal, priorizando destaques e não-serviço.
        if not rows:
            result[tid] = []
            continue
        first_date = rows[0]["firstDate"]
        last_date = rows[-1]["firstDate"]
        start = dt.date.fromisoformat(first_date)
        end = dt.date.fromisoformat(last_date)
        span = max((end - start).days, 1)
        buckets: dict[str, list[dict[str, Any]]] = {"origem": [], "auge": [], "virada": []}
        for story in rows:
            position = (dt.date.fromisoformat(story["firstDate"]) - start).days / span
            if position <= 0.33:
                buckets["origem"].append(story)
            elif position <= 0.66:
                buckets["auge"].append(story)
            else:
                buckets["virada"].append(story)

        def rank(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
            return sorted(
                items,
                key=lambda s: (
                    s["isDestaque"],
                    not is_service_title(s["title"]),
                    s["slots"],
                    len(s["title"]),
                ),
                reverse=True,
            )[:8]

        result[tid] = {
            "name": theme["name"],
            "origin": [
                {
                    "date": s["firstDate"],
                    "title": s["title"],
                    "source": s["source"],
                    "url": s["url"],
                    "thumbnail": s["thumbnail"],
                    "isDestaque": s["isDestaque"],
                    "theme": s["theme"],
                }
                for s in rank(buckets["origem"])
            ],
            "peak": [
                {
                    "date": s["firstDate"],
                    "title": s["title"],
                    "source": s["source"],
                    "url": s["url"],
                    "thumbnail": s["thumbnail"],
                    "isDestaque": s["isDestaque"],
                    "theme": s["theme"],
                }
                for s in rank(buckets["auge"])
            ],
            "turn": [
                {
                    "date": s["firstDate"],
                    "title": s["title"],
                    "source": s["source"],
                    "url": s["url"],
                    "thumbnail": s["thumbnail"],
                    "isDestaque": s["isDestaque"],
                    "theme": s["theme"],
                }
                for s in rank(buckets["virada"])
            ],
            "allTop": [
                {
                    "date": s["firstDate"],
                    "title": s["title"],
                    "source": s["source"],
                    "url": s["url"],
                    "thumbnail": s["thumbnail"],
                    "isDestaque": s["isDestaque"],
                }
                for s in rank(rows)[:12]
            ],
        }
    return result


# ---------------------------------------------------------------------------
# Fontes, pontes 2026→2030 e lacunas de presença
# ---------------------------------------------------------------------------


def analyze_sources(stories: list[dict[str, Any]], slots: list[dict[str, Any]]) -> dict[str, Any]:
    """Distribuição das notícias por fonte — revela viés de cobertura por mês."""
    unique_total = len(stories)
    slot_total = len(slots)
    unique_counter = Counter(s["source"] for s in stories)
    slot_counter = Counter(s["source"] for s in slots)

    by_month = {}
    for month in MONTHS:
        month_stories = [s for s in stories if s["month"] == month]
        counter = Counter(s["source"] for s in month_stories)
        total = len(month_stories)
        by_month[month] = {
            "label": MONTH_LABELS[month],
            "total": total,
            "sources": [
                {"name": name, "count": count, "share": pct(count, total)}
                for name, count in counter.most_common()
            ],
            "dominant": counter.most_common(1)[0][0] if counter else "",
            "dominantShare": pct(counter.most_common(1)[0][1], total) if counter else 0.0,
        }

    by_theme = {}
    for theme in THEMES:
        tid = theme["id"]
        theme_stories = [s for s in stories if s["theme"] == tid]
        counter = Counter(s["source"] for s in theme_stories)
        total = len(theme_stories)
        by_theme[tid] = {
            "name": theme["name"],
            "total": total,
            "sources": [
                {"name": name, "count": count, "share": pct(count, total)}
                for name, count in counter.most_common()
            ],
        }

    return {
        "uniqueBySource": [
            {"name": name, "count": count, "share": pct(count, unique_total)}
            for name, count in unique_counter.most_common()
        ],
        "slotsBySource": [
            {"name": name, "count": count, "share": pct(count, slot_total)}
            for name, count in slot_counter.most_common()
        ],
        "byMonth": by_month,
        "byTheme": by_theme,
        "totalUnique": unique_total,
        "totalSlots": slot_total,
    }


def analyze_bridges(stories: list[dict[str, Any]]) -> dict[str, Any]:
    """Notícias que mencionam 2030 e, entre elas, as que também citam 2026/pós-Copa."""
    mentions_2030 = []
    for story in stories:
        text = fold(story["title"] + " " + story["summary"])
        if "2030" not in text:
            continue
        links_2026 = any(
            token in text
            for token in ("2026", "pos-copa", "apos a copa", "fim da copa", "copa do mundo")
        )
        mentions_2030.append(
            {
                "date": story["firstDate"],
                "month": story["month"],
                "title": story["title"],
                "source": story["source"],
                "url": story["url"],
                "theme": story["theme"],
                "links2026": links_2026,
            }
        )

    by_month = Counter(item["month"] for item in mentions_2030)
    return {
        "total2030": len(mentions_2030),
        "share2030": pct(len(mentions_2030), len(stories)),
        "links2026": sum(1 for item in mentions_2030 if item["links2026"]),
        "byMonth": {month: by_month[month] for month in MONTHS},
        "stories": mentions_2030,
    }


def analyze_presence_gaps(slots: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Meses com presença e maior intervalo entre aparições de cada pessoa."""
    rows = []
    for person in PEOPLE:
        dates = sorted({slot["date"] for slot in slots if person in slot["entities"]["people"]})
        if not dates:
            continue
        gaps = []
        for previous, current in zip(dates, dates[1:]):
            delta = (dt.date.fromisoformat(current) - dt.date.fromisoformat(previous)).days
            gaps.append({"after": previous, "before": current, "days": delta})
        biggest = max(gaps, key=lambda g: g["days"]) if gaps else None
        months = sorted({date[:7] for date in dates})
        rows.append(
            {
                "person": person,
                "days": len(dates),
                "firstSeen": dates[0],
                "lastSeen": dates[-1],
                "months": months,
                "monthCount": len(months),
                "biggestGap": biggest,
            }
        )
    rows.sort(key=lambda row: (row["monthCount"], -row["days"]))
    return rows


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> int:
    posts, slots, stories = load_data()
    people = analyze_people(posts, slots, stories)
    themes = analyze_themes(posts, slots, stories)
    curiosities = analyze_curiosities(posts, slots, stories)
    candidates = analyze_candidates(stories)
    sources = analyze_sources(stories, slots)
    bridges = analyze_bridges(stories)
    presence = analyze_presence_gaps(slots)

    raw_posts = json.loads(DATASET_PATH.read_text(encoding="utf-8"))
    empty_posts = [
        p["date"]
        for p in raw_posts
        if not strip_html(p["frontmatter"].get("titulo"))
        and not (p["frontmatter"].get("noticias_referencia") or [])
        and not p["frontmatter"].get("noticia_destaque")
        and not strip_html(p["body"])
    ]

    repeated_urls = Counter(s["key"] for s in slots)
    payload = {
        "meta": {
            "start": posts[0]["date"],
            "end": posts[-1]["date"],
            "posts": len(posts),
            "slots": len(slots),
            "uniqueStories": len(stories),
            "duplicateSlots": len(slots) - len(stories),
            "duplicateRate": pct(len(slots) - len(stories), len(slots)),
            "rawPosts": len(raw_posts),
            "emptyPosts": empty_posts,
            "repeatedUrls": [
                {"key": key, "slots": count}
                for key, count in repeated_urls.most_common(10)
                if count > 1
            ],
        },
        "people": people,
        "themes": themes,
        "curiosities": curiosities,
        "candidates": candidates,
        "sources": sources,
        "bridges": bridges,
        "presence": presence,
    }

    OUTPUT_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    print(f"Investigação gerada: {OUTPUT_PATH}")
    print(f"  {len(posts)} capítulos, {len(slots)} menções, {len(stories)} notícias únicas")
    print(f"  duplicatas: {len(slots) - len(stories)} ({pct(len(slots) - len(stories), len(slots))}%)")
    print("\nPessoas:")
    for entry in people["groups"]["people"][:10]:
        print(
            f"  {entry['name']:<20} únicas={entry['uniqueNews']:>2} dias={entry['days']:>2} pico={entry['peakLabel']}"
        )
    print("\nTemas dominantes por mês:")
    for row in themes["matrix"]:
        print(f"  {row['label']:<10} {row['dominant']:<15} {row['topThree'][0]['shareUnique']:>5}%")
    print("\nCuriosidades:")
    print(f"  semana mais cheia: {curiosities['busiestWeek']}")
    print(f"  noites fora do escopo: {curiosities['noise']['count']}")
    print(f"  páginas de serviço: {curiosities['servicePages']['count']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
