# ARA 2046 · Laboratorio de Escenarios de Ética de Robots

[English](README.md) · [Português](README.pt-BR.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Pesa el dilema antes de que el robot deba hacerlo.**

Un agente ARA local-first. Se ejecuta solo en tu máquina, con cero dependencias y sin red externa.

## Qué hace

Estructura dilemas éticos para robots: beneficio, daño potencial, equidad y transparencia van a la balanza para que los argumentos sean explícitos y comparables.

## Cómo funciona la puntuación

Cada elemento recibe 0–100 como media ponderada de sus cuatro métricas (las invertidas cuentan como `100 − valor`). Bandas: ≥80 excelente, ≥65 bueno, ≥50 atención, por debajo crítico. Toda métrica con valor efectivo bajo 40 se marca.

Beneficio 30%, Daño potencial 30% (inv.), Equidad 20%, Transparencia 20%.

## Demo (determinista, sin conexión)

`./bin/ara2046 demo` — fixed fictional data, same output every run:

| Escenarios | Beneficio | Daño potencial | Equidad | Transparencia | Score | Band |
|---|---|---|---|---|---|---|
| Triage Assistant | 86 | 38 | 74 | 81 | **75.4** | Bueno |
| Care Companion | 79 | 29 | 88 | 69 | **76.4** | Bueno |
| Security Patrol | 63 | 57 | 52 | 44 | **51.0** | Atención |
| Hiring Screener | 58 | 49 | 41 | 36 | **48.1** | Crítico |
| Rescue Drone | 94 | 33 | 82 | 77 | **80.1** | Excelente |
| Classroom Tutor | 83 | 21 | 91 | 85 | **83.8** | Excelente |

## Captura de pantalla

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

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

## Pruebas

```sh
make check   # tests (incl. EN/PT/ES i18n) + deterministic chart diff + demo + example
```

## Privacidad

El servidor escucha solo en `127.0.0.1`. Sin cuenta, sin telemetría, sin CDN, sin solicitudes externas: tus entradas nunca salen de esta máquina.

## Límites honestos

Límites honestos: una puntuación no resuelve una cuestión moral. Este laboratorio solo estructura argumentos desde tus entradas; no reemplaza comités de ética, la ley ni comunidades afectadas. Los escenarios de la demo son ficticios.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
