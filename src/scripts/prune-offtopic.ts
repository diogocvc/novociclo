import fs from "fs";
import path from "path";
import { collectMdxFiles } from "@/lib/content";

const CONTENT_DIR = path.join(process.cwd(), "content");
const DEFAULT_LIST = path.join(process.cwd(), "scripts", "offtopic-2026.json");

interface OfftopicList {
  urls: string[];
}

interface Item {
  start: number;
  end: number;
  url: string;
}

interface Range {
  keyLine: number;
  end: number;
}

function normalizeUrl(value: string): string {
  const raw = value.trim().replace(/^['"]|['"]$/g, "");
  try {
    const parsed = new URL(raw);
    const host = parsed.host.replace(/^www\./, "");
    const pathname = parsed.pathname.replace(/\/+$/, "");
    return `${host}${pathname}`;
  } catch {
    return raw
      .replace(/[?#].*$/, "")
      .replace(/^https?:\/\//, "")
      .replace(/^www\./, "")
      .replace(/\/+$/, "");
  }
}

function readUrl(lines: string[], start: number, end: number): string {
  for (let i = start; i < end; i++) {
    const inline = lines[i].match(/^\s+url:\s*(\S+)\s*$/);
    if (inline && !/^[>|][-+]?$/.test(inline[1])) return inline[1];
    const block = lines[i].match(/^\s+url:\s*[>|][-+]?\s*$/);
    if (block) {
      for (let j = i + 1; j < end; j++) {
        const value = lines[j].trim();
        if (value) return value;
      }
    }
  }
  return "";
}

function isTopLevelKey(line: string): boolean {
  return /^[A-Za-z_][A-Za-z0-9_]*:/.test(line);
}

function findRange(lines: string[], key: string, fmEnd: number): Range | null {
  const keyLine = lines.findIndex(
    (line, index) => index < fmEnd && line.startsWith(`${key}:`),
  );
  if (keyLine === -1) return null;

  let end = fmEnd;
  for (let i = keyLine + 1; i < fmEnd; i++) {
    if (isTopLevelKey(lines[i])) {
      end = i;
      break;
    }
  }
  return { keyLine, end };
}

function listItems(lines: string[], range: Range): Item[] {
  const items: Item[] = [];
  let currentStart = -1;

  for (let i = range.keyLine + 1; i <= range.end; i++) {
    const isItem = i < range.end && /^ {2}- /.test(lines[i]);
    if (isItem || i === range.end) {
      if (currentStart !== -1) {
        items.push({
          start: currentStart,
          end: i,
          url: readUrl(lines, currentStart, i),
        });
      }
      currentStart = isItem ? i : -1;
    }
  }

  return items;
}

const listPath = process.argv.find((arg) => arg.endsWith(".json")) ?? DEFAULT_LIST;
const deleteEmpty = process.argv.includes("--delete-empty");
const blocklist = JSON.parse(
  fs.readFileSync(listPath, "utf-8"),
) as OfftopicList;
const blocked = new Set(blocklist.urls.map(normalizeUrl));

let removedTotal = 0;
let changedFiles = 0;
let deletedFiles = 0;
const report: string[] = [];

for (const filePath of collectMdxFiles(CONTENT_DIR)) {
  const raw = fs.readFileSync(filePath, "utf-8");
  const lines = raw.split("\n");
  if (lines[0] !== "---") continue;

  const fmEnd = lines.findIndex((line, index) => index > 0 && line === "---");
  if (fmEnd === -1) continue;

  const destaqueRange = findRange(lines, "noticia_destaque", fmEnd);
  const refsRange = findRange(lines, "noticias_referencia", fmEnd);

  const destaqueUrl = destaqueRange
    ? normalizeUrl(readUrl(lines, destaqueRange.keyLine + 1, destaqueRange.end))
    : "";
  const destaqueRemoved = Boolean(destaqueUrl && blocked.has(destaqueUrl));

  const items = refsRange ? listItems(lines, refsRange) : [];
  const removedItems = items.filter((item) => blocked.has(normalizeUrl(item.url)));
  const remainingItems = items.filter((item) => !blocked.has(normalizeUrl(item.url)));

  if (!destaqueRemoved && removedItems.length === 0) continue;

  if (destaqueRemoved && remainingItems.length > 0) {
    throw new Error(
      `${path.relative(CONTENT_DIR, filePath)}: destaque removido exigiria promoção manual de referência.`,
    );
  }

  const changed = destaqueRemoved || removedItems.length > 0;

  const output: string[] = [];
  for (let i = 0; i < lines.length; i++) {
    if (destaqueRange && i === destaqueRange.keyLine) {
      if (!destaqueRemoved) output.push(...lines.slice(i, destaqueRange.end));
      i = destaqueRange.end - 1;
      continue;
    }

    if (refsRange && i === refsRange.keyLine) {
      output.push(lines[i]);
      if (remainingItems.length === 0) {
        output[output.length - 1] = "noticias_referencia: []";
      } else {
        for (const item of remainingItems) {
          output.push(...lines.slice(item.start, item.end));
        }
      }
      i = refsRange.end - 1;
      continue;
    }

    output.push(lines[i]);
  }

  if (!changed) continue;

  const remainingNews = (destaqueRemoved ? 0 : 1) + remainingItems.length;
  const relative = path.relative(CONTENT_DIR, filePath);

  if (remainingNews === 0) {
    report.push(`- ${relative}: ficou sem notícias${deleteEmpty ? " → removido" : ""}`);
    if (deleteEmpty) {
      fs.unlinkSync(filePath);
      deletedFiles++;
    }
  } else {
    fs.writeFileSync(filePath, output.join("\n"), "utf-8");
    changedFiles++;
  }

  removedTotal += (destaqueRemoved ? 1 : 0) + removedItems.length;
  if (remainingNews > 0) {
    report.push(
      `- ${relative}: ${(destaqueRemoved ? 1 : 0) + removedItems.length} removida(s), ${remainingItems.length} referência(s) restante(s)`,
    );
  }
}

console.log(report.length > 0 ? report.join("\n") : "Nenhuma notícia da lista encontrada.");
console.log(
  `\n${removedTotal} notícia(s) removida(s), ${changedFiles} arquivo(s) alterado(s), ${deletedFiles} removido(s).`,
);
