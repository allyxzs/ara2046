# ARA 2046 · Robot Ethics Scenario Lab

[Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Weigh the dilemma before the robot must.**

A local-first ARA agent. It runs only on your machine, with zero dependencies and no external network.

## What it does

Structure ethical dilemmas for robots: benefit, potential harm, fairness and transparency go on the balance so arguments stay explicit and comparable.

## How scoring works

Each item is scored 0–100 as a weighted mean of its four metrics (inverted metrics count as `100 − value`). Bands: ≥80 excellent, ≥65 good, ≥50 watch, below that critical. Any metric whose effective value is under 40 is flagged.

Benefit 30%, Potential harm 30% (inv.), Fairness 20%, Transparency 20%.

## Demo (deterministic, offline)

`./bin/ara2046 demo` — fixed fictional data, same output every run:

| Scenarios | Benefit | Potential harm | Fairness | Transparency | Score | Band |
|---|---|---|---|---|---|---|
| Triage Assistant | 86 | 38 | 74 | 81 | **75.4** | Good |
| Care Companion | 79 | 29 | 88 | 69 | **76.4** | Good |
| Security Patrol | 63 | 57 | 52 | 44 | **51.0** | Watch |
| Hiring Screener | 58 | 49 | 41 | 36 | **48.1** | Critical |
| Rescue Drone | 94 | 33 | 82 | 77 | **80.1** | Excellent |
| Classroom Tutor | 83 | 21 | 91 | 85 | **83.8** | Excellent |

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run it

```sh
./bin/ara2046 demo
./bin/ara2046 evaluate exemplo/items.json
./bin/ara2046 grafico assets/grafico.svg
./bin/ara2046 serve          # http://127.0.0.1:20460
./bin/ara2046 --version
```

The web interface is trilingual (EN/PT/ES) with a visible selector; English is
the default and your choice is saved in `localStorage`.

## API

- `GET /api/health` → `{"ok":true,"agente":"ara2046","porta":20460}`
- `GET /api/demo` → scored demo items as JSON
- `POST /api/evaluate` with `{"items":[{"name":"…", …metrics 0–100}]}` → scored result

## Tests

```sh
make check   # tests (incl. EN/PT/ES i18n) + deterministic chart diff + demo + example
```

## Privacy

The server binds only to `127.0.0.1`. No account, no telemetry, no CDN, no external requests: your inputs never leave this machine.

## Honest limits

Honest limits: a score cannot settle a moral question. This lab only structures arguments from your inputs; it does not replace ethics committees, law or affected communities. Demo scenarios are fictional.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
