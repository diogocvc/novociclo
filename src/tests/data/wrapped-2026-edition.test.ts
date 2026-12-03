import { describe, it, expect } from "vitest";
import fs from "node:fs";
import path from "node:path";
import {
  credits,
  edition,
  episodes,
  getEpisode,
  getEpisodeIndex,
  getEpisodeNews,
  numbers,
  selectedNews,
} from "@/data/wrapped-2026-edition";

const PUBLIC_DIR = path.resolve(process.cwd(), "public");

function publicFile(publicPath: string) {
  return path.join(PUBLIC_DIR, publicPath.replace(/^\//, ""));
}

describe("Wrapped 2026 edition", () => {
  it("has six episodes with unique, URL-safe slugs", () => {
    expect(episodes).toHaveLength(6);
    const slugs = episodes.map((episode) => episode.slug);
    expect(new Set(slugs).size).toBe(6);
    for (const slug of slugs) {
      expect(slug).toMatch(/^[a-z0-9]+(?:-[a-z0-9]+)*$/);
    }
  });

  it("builds the episode index used by the navigation", () => {
    episodes.forEach((episode, index) => {
      expect(getEpisodeIndex(episode.slug)).toBe(index);
    });
    expect(getEpisode("nao-existe")).toBeUndefined();
    expect(getEpisodeIndex("nao-existe")).toBe(-1);
  });

  it("numbers episodes from 01 to 06", () => {
    const eyebrows = episodes.map((episode) => episode.eyebrow);
    expect(eyebrows).toEqual([
      "Episódio 01",
      "Episódio 02",
      "Episódio 03",
      "Episódio 04",
      "Episódio 05",
      "Final",
    ]);
  });

  it("keeps exactly 18 selected news items with unique ids", () => {
    expect(selectedNews).toHaveLength(18);
    const ids = selectedNews.map((item) => item.id);
    expect(new Set(ids).size).toBe(18);
  });

  it("uses https URLs from known sources", () => {
    for (const item of selectedNews) {
      expect(item.url.startsWith("https://")).toBe(true);
      expect(item.title.trim().length).toBeGreaterThan(0);
      expect(item.source.trim().length).toBeGreaterThan(0);
      expect(item.date).toMatch(/^\d{2}\/\d{2}\/2026$/);
    }
  });

  it("distributes each selected news item to exactly one episode", () => {
    const assigned = episodes.flatMap((episode) => episode.newsIds);
    expect(assigned).toHaveLength(18);
    expect(new Set(assigned).size).toBe(18);
    expect([...assigned].sort((a, b) => a - b)).toEqual(
      selectedNews.map((item) => item.id).sort((a, b) => a - b)
    );
  });

  it("links every news id to a real item per episode", () => {
    for (const episode of episodes) {
      const news = getEpisodeNews(episode);
      expect(news).toHaveLength(episode.newsIds.length);
      expect(news.length).toBeGreaterThan(0);
      for (const item of news) {
        expect(item.url.startsWith("https://")).toBe(true);
      }
    }
  });

  it("ships every referenced cover, header and OG image", () => {
    const files = [
      ...episodes.map((episode) => episode.cover),
      ...episodes.map((episode) => episode.header),
      "/wrapped-2026/34060.webp",
      "/wrapped-2026/mobile-hero.webp",
      "/wrapped-2026/og.jpg",
    ];

    for (const file of files) {
      expect(fs.existsSync(publicFile(file)), `${file} ausente`).toBe(true);
    }
  });

  it("keeps the overview totals consistent with the investigation", () => {
    expect(edition.period).toBe("05 de julho — 29 de novembro de 2026");
    expect(numbers.overview.map((item) => item.value)).toEqual([
      "148",
      "100",
      "301",
      "353",
      "13",
    ]);
  });

  it("keeps theme counts summing to 299 + 2 outros = 301", () => {
    const others = numbers.themes.find((theme) => theme.name === "Outros");
    expect(others?.news).toBe(2);

    const themes = numbers.themes.filter((theme) => theme.name !== "Outros");
    const total = themes.reduce((sum, theme) => sum + theme.news, 0);
    expect(total).toBe(299);
    expect(total + (others?.news ?? 0)).toBe(301);
  });

  it("keeps monthly theme shares aligned with the five tracked months", () => {
    expect(numbers.trajectories.labels).toHaveLength(5);
    for (const series of numbers.themeSeries) {
      expect(series.values).toHaveLength(5);
      expect(series.values.some((value) => value > 0)).toBe(true);
    }
    for (const month of numbers.sourcesByMonth) {
      const total = month.segments.reduce((sum, segment) => sum + segment.share, 0);
      expect(total).toBeGreaterThan(99);
      expect(total).toBeLessThan(101);
    }
  });

  it("documents the strict overlap instead of the loose count", () => {
    expect(numbers.overlap.strict).toBe(17);
    expect(numbers.overlap.withAncelotti).toBe(14);
    expect(
      numbers.overlap.byMonth.reduce((sum, month) => sum + month.count, 0)
    ).toBe(17);
    expect(numbers.bridges.total2030).toBe(34);
    expect(numbers.bridges.links2026).toBe(7);
  });

  it("lists credits rows without empty values", () => {
    for (const row of [...credits.ficha, ...credits.tech]) {
      expect(row.label.trim().length).toBeGreaterThan(0);
      expect(row.value.trim().length).toBeGreaterThan(0);
    }
    expect(credits.sources).toContain("Placar");
  });
});
