<p align="center"><img src="assets/demo.gif" alt="ARA 1882 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1882 logo" width="120"></p>

# ARA 1882 — Hospital Transport Planner

**Horas de salida calculadas hacia atrás desde la cita — con calma, temprano y en el vehículo correcto.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1882/actions/workflows/ci.yml/badge.svg)

## Qué hace

Planifica el transporte a citas médicas que listas (hora, minutos de viaje y preparación, movilidad, acompañante, zona de recogida): hora de salida con margen por movilidad, tipo de vehículo (coche común, furgoneta accesible, ambulancia), orden de recogidas y conflictos de horario en el mismo tipo de vehículo.

- Dark premium interface: hospital entrance loop with bays (accent `#f9a8d4`)
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself
- Python, standard library only, zero dependencies

## Interfaz

![ARA 1882](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar.

```bash
./bin/ara1882 demo
./bin/ara1882 schedule exemplo/appointments.json
./bin/ara1882 grafico assets/grafico.svg
./bin/ara1882 serve   # http://127.0.0.1:18820
make check
```

## Demostración determinista

```text
ARA 1882 — Hospital Transport Planner (demo, 2026-12-18)
- P-103 · 06:55    lead  110 min  bad   leave 06:55 for 08:45 appointment, ambulance, zone South, with companion
- P-101 · 08:15    lead   75 min  warn  leave 08:15 for 09:30 appointment, accessible van, zone North, with companion
- P-105 · 08:50    lead   55 min  good  leave 08:50 for 09:45 appointment, standard car, zone Central, with companion
- P-102 · 09:10    lead   50 min  good  leave 09:10 for 10:00 appointment, standard car, zone Central, no companion
- P-104 · 09:55    lead   80 min  warn  leave 09:55 for 11:15 appointment, accessible van, zone East, no companion
5 appointments · earliest leave 06:55 (P-103) · 3 special vehicles · 3 with companion · conflicts: P-105/P-102 (standard car)
```

## Entrada de ejemplo

See [`exemplo/`](exemplo/) — Datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1882","porta":18820}` |
| GET | `/api/demo` | resumen determinista de la demostración |
| POST | `/api/schedule` | analiza el JSON mostrado en el ejemplo |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Esto es solo una ayuda de programación y NO sustituye el consejo médico, el servicio de transporte del hospital ni los servicios de emergencia. Los márgenes (10/20/30 min por movilidad) son ilustrativos; confirma la recogida con el equipo de atención y llama a emergencias en una urgencia.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
