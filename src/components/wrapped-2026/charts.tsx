import { numbers } from "@/data/wrapped-2026-edition";

const pt = (value: number) => String(value).replace(".", ",");
const pct = (value: number) => `${pt(value)}%`;

export function BarChart({
  rows,
  max,
  label,
}: {
  rows: readonly { name: string; news: number; days?: number }[];
  max: number;
  label: string;
}) {
  return (
    <div className="w26-bars" role="group" aria-label={label}>
      {rows.map((row) => (
        <div key={row.name} className="w26-bars__row">
          <div>
            <span>{row.name}</span>
            <b>{row.news}</b>
          </div>
          <div className="w26-bars__track" aria-hidden="true">
            <i style={{ width: `${(row.news / max) * 100}%` }} />
          </div>
          <small>
            {typeof row.days === "number"
              ? `${row.days} dias com presença`
              : "notícias únicas"}
          </small>
        </div>
      ))}
    </div>
  );
}

export function MiniLines({
  labels,
  sets,
  title,
}: {
  labels: readonly string[];
  sets: readonly { name: string; values: readonly number[] }[];
  title: string;
}) {
  const description = sets
    .map((set) => `${set.name}: ${set.values.map((value, i) => `${labels[i]} ${pct(value)}`).join(", ")}`)
    .join(". ");

  return (
    <div className="w26-mini" role="img" aria-label={`${title}. ${description}`}>
      <div className="w26-mini__legend" aria-hidden="true">
        {sets.map((set, index) => (
          <span key={set.name} className={`line-${index}`}>
            {set.name}
          </span>
        ))}
      </div>
      <div className="w26-mini__plot" aria-hidden="true">
        {sets.map((set, index) => (
          <div key={set.name} className={`w26-mini__set line-${index}`}>
            {set.values.map((value, valueIndex) => (
              <div key={`${set.name}-${labels[valueIndex]}`}>
                <i style={{ height: `${Math.max(value, 4) * 2}px` }} />
                <b>{pct(value)}</b>
              </div>
            ))}
          </div>
        ))}
      </div>
      <div className="w26-mini__labels" aria-hidden="true">
        {labels.map((label) => (
          <span key={label}>{label}</span>
        ))}
      </div>
    </div>
  );
}

export function MonthStrip() {
  return (
    <div className="w26-months">
      {numbers.monthLeaders.map((month) => (
        <div key={month.month}>
          <b>{month.month}</b>
          <span>{month.theme}</span>
          <strong>{month.share}</strong>
        </div>
      ))}
    </div>
  );
}

export function ThemeMultiples() {
  const max = Math.max(...numbers.themeSeries.flatMap((series) => series.values));
  const labels = numbers.trajectories.labels;

  return (
    <div className="w26-multiples">
      {numbers.themeSeries.map((series) => {
        const peakValue = Math.max(...series.values);
        const description = series.values
          .map((value, index) => `${labels[index]} ${pct(value)}`)
          .join(", ");

        return (
          <figure
            key={series.name}
            className={`w26-multiple w26-multiple--${series.color}`}
            role="img"
            aria-label={`${series.name}: ${description}. Pico em ${series.peak}, com ${pct(peakValue)}.`}
          >
            <header aria-hidden="true">
              <span>{series.name}</span>
              <b>
                pico {series.peak} · {pct(peakValue)}
              </b>
            </header>
            <div className="w26-multiple__plot" aria-hidden="true">
              {series.values.map((value, index) => (
                <i
                  key={`${series.name}-${labels[index]}`}
                  style={{
                    height: value === 0 ? "2px" : `${Math.max((value / max) * 100, 4)}%`,
                    opacity: value === 0 ? 0.25 : 1,
                  }}
                />
              ))}
            </div>
            <div className="w26-multiple__labels" aria-hidden="true">
              {labels.map((label) => (
                <span key={label}>{label}</span>
              ))}
            </div>
          </figure>
        );
      })}
    </div>
  );
}

export function Discoveries() {
  return (
    <div className="w26-discoveries">
      {numbers.discoveries.map((discovery) => (
        <div key={discovery.value} className="w26-discovery">
          <strong>{discovery.value}</strong>
          <p>{discovery.text}</p>
        </div>
      ))}
    </div>
  );
}

export function SourceList() {
  return (
    <div className="w26-sources">
      {numbers.sources.map((source) => (
        <div key={source.name} className="w26-source">
          <span>{source.name}</span>
          <strong>{source.mentions}</strong>
          <small>menções</small>
        </div>
      ))}
    </div>
  );
}

const SOURCE_COLORS: Record<string, string> = {
  Placar: "#d12b25",
  ge: "#e9a63d",
  "Band Esportes": "#f5f3ef",
  "UOL Esporte": "#5d8a7e",
  UOL: "#a8a9a2",
  Folha: "#7a7b74",
  Outras: "#3a3b37",
};

export function SourceMonthChart() {
  const legend = ["Placar", "ge", "Band Esportes", "UOL Esporte", "Outras"];

  return (
    <div className="w26-source-chart">
      <div className="w26-source-chart__legend" aria-hidden="true">
        {legend.map((name) => (
          <span key={name}>
            <i style={{ background: SOURCE_COLORS[name] }} />
            {name}
          </span>
        ))}
      </div>
      {numbers.sourcesByMonth.map((month) => {
        const total = month.segments.reduce((sum, segment) => sum + segment.share, 0);
        const [top] = [...month.segments].sort((a, b) => b.share - a.share);
        const description = month.segments
          .map((segment) => `${segment.name} ${pct(segment.share)}`)
          .join(", ");

        return (
          <div key={month.month} className="w26-source-chart__row">
            <b>{month.month}</b>
            <div
              className="w26-source-chart__bar"
              role="img"
              aria-label={`${month.month}: ${description}. Total de ${month.total} notícias únicas.`}
            >
              {month.segments.map((segment) => (
                <i
                  key={`${month.month}-${segment.name}`}
                  style={{
                    width: `${(segment.share / total) * 100}%`,
                    background: SOURCE_COLORS[segment.name] ?? "#3a3b37",
                  }}
                />
              ))}
            </div>
            <span>
              <b>{top.name}</b> {pct(top.share)}
            </span>
          </div>
        );
      })}
    </div>
  );
}

export function OverlapPanel() {
  const { strict, withAncelotti, byMonth } = numbers.overlap;
  const max = Math.max(...byMonth.map((month) => month.count));

  return (
    <div className="w26-thesis">
      <div className="w26-thesis__panel">
        <h3>Reconstrução × nova geração</h3>
        <p>
          {strict} notícias têm conexão estrita entre os dois temas. Em {withAncelotti} delas,
          Ancelotti também aparece. A contagem frouxa, por palavras-semente, chegaria a 81 — e
          não deve ser usada.
        </p>
        <div
          className="w26-dots"
          role="img"
          aria-label={`${strict} notícias de sobreposição estrita; ${withAncelotti} delas citam Ancelotti.`}
        >
          {Array.from({ length: strict }, (_, index) => (
            <i key={index} data-ancelotti={index < withAncelotti ? "true" : "false"} />
          ))}
        </div>
        <div className="w26-dots__legend" aria-hidden="true">
          <span>
            <i data-ancelotti="true" /> {withAncelotti} com Ancelotti
          </span>
          <span>
            <i data-ancelotti="false" /> {strict - withAncelotti} sem Ancelotti
          </span>
        </div>
        <div className="w26-mini-bars">
          {byMonth.map((month) => (
            <div key={month.month} className="w26-mini-bars__row">
              <b>{month.month}</b>
              <div className="w26-mini-bars__track" aria-hidden="true">
                <i style={{ width: `${max === 0 ? 0 : (month.count / max) * 100}%` }} />
              </div>
              <span>{month.count}</span>
            </div>
          ))}
        </div>
      </div>

      <div className="w26-thesis__panel">
        <h3>2030: falado, pouco conectado</h3>
        <p>
          O futuro aparece no vocabulário, mas raramente se conecta ao que estava acontecendo em
          2026. {numbers.bridges.share2030} das notícias mencionam 2030.
        </p>
        <div className="w26-funnel">
          <div className="w26-funnel__step">
            <div>
              <span>Notícias que mencionam 2030</span>
              <b>{numbers.bridges.total2030}</b>
            </div>
            <div className="w26-funnel__track" aria-hidden="true">
              <i style={{ width: "100%" }} />
            </div>
          </div>
          <div className="w26-funnel__step w26-funnel__step--narrow">
            <div>
              <span>Conectam 2030 a 2026</span>
              <b>{numbers.bridges.links2026}</b>
            </div>
            <div className="w26-funnel__track" aria-hidden="true">
              <i
                style={{
                  width: `${(numbers.bridges.links2026 / numbers.bridges.total2030) * 100}%`,
                }}
              />
            </div>
          </div>
        </div>
        <p className="w26-caption">
          Sete notícias citam 2026 e 2030 na mesma construção. O resto é projeção solta.
        </p>
      </div>
    </div>
  );
}
