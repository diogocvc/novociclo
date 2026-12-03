import Image from "next/image";
import Link from "next/link";
import type { Episode } from "@/data/wrapped-2026-edition";

type EpisodeCardProps = {
  episode: Episode;
  index: number;
};

export default function EpisodeCard({ episode, index }: EpisodeCardProps) {
  return (
    <Link
      href={`/wrapped-2026/episodio/${episode.slug}`}
      className="w26-card"
      aria-label={`${episode.eyebrow}: ${episode.title} — ${episode.tagline}`}
    >
      <Image
        src={episode.cover}
        alt=""
        fill
        sizes="(max-width: 680px) 78vw, (max-width: 980px) 33vw, 20vw"
        className="w26-card__image"
        priority={index === 0}
      />
      <span className="w26-card__shade" aria-hidden="true" />
      <span className="w26-card__copy">
        <small>{episode.eyebrow}</small>
        <strong>{episode.title}</strong>
        <span>{episode.tagline}</span>
      </span>
    </Link>
  );
}
