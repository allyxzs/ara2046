# ARA 2046 · Laboratório de Cenários de Ética de Robôs

[English](README.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Pese o dilema antes que o robô precise.**

Um agente ARA local-first. Roda só na sua máquina, com zero dependências e sem rede externa.

## O que faz

Estruture dilemas éticos para robôs: benefício, dano potencial, justiça e transparência vão para a balança para os argumentos ficarem explícitos e comparáveis.

## Como funciona a pontuação

Cada item recebe 0–100 como média ponderada das quatro métricas (métricas invertidas contam como `100 − valor`). Faixas: ≥80 excelente, ≥65 bom, ≥50 atenção, abaixo disso crítico. Qualquer métrica com valor efetivo abaixo de 40 é sinalizada.

Benefício 30%, Dano potencial 30% (inv.), Justiça 20%, Transparência 20%.

## Demo (determinística, offline)

`./bin/ara2046 demo` — fixed fictional data, same output every run:

| Cenários | Benefício | Dano potencial | Justiça | Transparência | Score | Band |
|---|---|---|---|---|---|---|
| Triage Assistant | 86 | 38 | 74 | 81 | **75.4** | Bom |
| Care Companion | 79 | 29 | 88 | 69 | **76.4** | Bom |
| Security Patrol | 63 | 57 | 52 | 44 | **51.0** | Atenção |
| Hiring Screener | 58 | 49 | 41 | 36 | **48.1** | Crítico |
| Rescue Drone | 94 | 33 | 82 | 77 | **80.1** | Excelente |
| Classroom Tutor | 83 | 21 | 91 | 85 | **83.8** | Excelente |

## Print da interface

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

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

## Testes

```sh
make check   # tests (incl. EN/PT/ES i18n) + deterministic chart diff + demo + example
```

## Privacidade

O servidor escuta só em `127.0.0.1`. Sem conta, sem telemetria, sem CDN, sem requisições externas: suas entradas nunca saem desta máquina.

## Limites honestos

Limites honestos: uma pontuação não resolve uma questão moral. Este laboratório só estrutura argumentos a partir das suas entradas; não substitui comitês de ética, a lei ou comunidades afetadas. Os cenários da demo são fictícios.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
