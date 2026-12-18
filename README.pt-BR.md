<p align="center"><img src="assets/demo.gif" alt="ARA 1882 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1882 logo" width="120"></p>

# ARA 1882 — Hospital Transport Planner

**Horários de saída calculados de trás para frente a partir da consulta — com calma, cedo e no veículo certo.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1882/actions/workflows/ci.yml/badge.svg)

## O que faz

Planeja o transporte para consultas médicas que você lista (horário, minutos de viagem e preparo, mobilidade, acompanhante, zona de embarque): horário de saída com margem por mobilidade, tipo de veículo (carro comum, van acessível, ambulância), ordem de embarques e conflitos de horário no mesmo tipo de veículo.

- Dark premium interface: hospital entrance loop with bays (accent `#f9a8d4`)
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself
- Python, standard library only, zero dependencies

## Interface

![ARA 1882](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão.

```bash
./bin/ara1882 demo
./bin/ara1882 schedule exemplo/appointments.json
./bin/ara1882 grafico assets/grafico.svg
./bin/ara1882 serve   # http://127.0.0.1:18820
make check
```

## Demonstração determinística

```text
ARA 1882 — Hospital Transport Planner (demo, 2026-12-18)
- P-103 · 06:55    lead  110 min  bad   leave 06:55 for 08:45 appointment, ambulance, zone South, with companion
- P-101 · 08:15    lead   75 min  warn  leave 08:15 for 09:30 appointment, accessible van, zone North, with companion
- P-105 · 08:50    lead   55 min  good  leave 08:50 for 09:45 appointment, standard car, zone Central, with companion
- P-102 · 09:10    lead   50 min  good  leave 09:10 for 10:00 appointment, standard car, zone Central, no companion
- P-104 · 09:55    lead   80 min  warn  leave 09:55 for 11:15 appointment, accessible van, zone East, no companion
5 appointments · earliest leave 06:55 (P-103) · 3 special vehicles · 3 with companion · conflicts: P-105/P-102 (standard car)
```

## Entrada de exemplo

See [`exemplo/`](exemplo/) — Dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1882","porta":18820}` |
| GET | `/api/demo` | resumo determinístico da demonstração |
| POST | `/api/schedule` | analisa o JSON mostrado no exemplo |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Isto é apenas um auxílio de agendamento e NÃO substitui orientação médica, o serviço de transporte do hospital nem serviços de emergência. As margens (10/20/30 min por mobilidade) são ilustrativas; confirme o embarque com a equipe de cuidado e ligue para a emergência numa urgência.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
