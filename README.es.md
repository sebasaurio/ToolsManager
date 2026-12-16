# Trading Tools — Algo Trading Toolkit

[English](README.md) | **Español**

**Un directorio de las herramientas que construyo para diseñar, calibrar, analizar y organizar estrategias de trading algorítmico.**

[![Demo en vivo](https://img.shields.io/badge/Demo-tools--manager--eight.vercel.app-000?style=flat-square&logo=vercel&logoColor=white)](https://tools-manager-eight.vercel.app)
[![Next.js](https://img.shields.io/badge/Next.js-16-000?style=flat-square&logo=nextdotjs&logoColor=white)](https://nextjs.org)
[![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)](https://www.typescriptlang.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)

![Dashboard de MetaTrader Analyzer](public/screenshots/metatrader-analysis.png)

## Por qué

Uso [StrategyQuant X](https://strategyquant.com) y MetaTrader 5 todos los días para trading sistemático. Con el tiempo construí utilidades para cubrir huecos de ese flujo de trabajo: calibrar configuración de bloques, revisar historial de trades, enviar notificaciones a Telegram y organizar cientos de estrategias generadas.

**ToolsManager** es el punto único donde se indexan todas — en español e inglés, con estado, stack, capturas y metadatos de cada herramienta.

## Las herramientas

| Herramienta | Tipo | Estado | Qué hace |
| --- | --- | --- | --- |
| [**SQX ResultsPlugins**](https://github.com/sebasaurio/SQXPlugins) | Plugin / HTML | Live | 18 plugins de un solo archivo que corren dentro de la pestaña *Results* de StrategyQuant X. Suite de validación offline: rendimiento anual, costos reales de ejecución, anatomía del drawdown, degradación del edge (IS/OOS), tests de permutación, Monte Carlo y más. |
| [**Block Settings Generator**](https://github.com/sebasaurio/BlockSettings) | Web | Live | Lee `config.xml` de `BlockSettings.zip` de SQX, calcula rangos de indicadores calibrados (escala power-law según modo de estrategia y volatilidad real) y descarga un `.sqb` parcheado listo para importar en AlgoWizard. |
| [**MetaTrader Analyzer**](https://github.com/sebasaurio/MetatraderAnalysis) | Web | Live | Convierte exportes CSV (nativos o de StrategyQuant) en dashboards interactivos: profit factor, win rate, drawdown, curvas de equity, Monte Carlo, risk of ruin, heatmaps temporales y análisis MAE/MFE. |
| [**SQX Organizer**](https://github.com/sebasaurio/VirtualSQX) | Escritorio | MVP | App de escritorio para Windows (Tauri) que organiza estrategias de SQX sin mover archivos físicos: carpetas virtuales, colecciones, tags, tablero Kanban, historial y detección de duplicados por SHA-256. |
| **TradeToTelegram** | Script / EA | Live | Puente completo MT5 ↔ Telegram: notificaciones en tiempo real de posiciones/órdenes/balance, sumario diario y comandos remotos desde el chat (`/posiciones`, `/estadisticas`, `/historial`, `/screenshot`). |
| **SQXTools** | CLI / Python | Live | Toolkit de investigación y orquestación de builds: parsea archivos `.cfx` / `.sqb` a JSON/YAML/Markdown, detecta inconsistencias de configuración del builder y orquesta builds de SQX. |
| [**Antigravity Statusline**](https://github.com/sebasaurio/antigravity-statusline) | Script / Python | Live | Statusline sin dependencias para Google Antigravity CLI con cuota en vivo, medidor de contexto, rama de Git y métricas de RTK. |

> Las herramientas con nombre enlazado tienen código público en GitHub (licencia MIT). El resto todavía no es público.

## Capturas

| Block Settings Generator | SQX Organizer |
| --- | --- |
| ![Block Settings Generator](public/screenshots/block-settings.png) | ![SQX Organizer](public/screenshots/sqx-organizer-1.png) |

| TradeToTelegram | |
| --- | --- |
| ![TradeToTelegram](public/screenshots/trade-to-telegram-1.png) | ![TradeToTelegram](public/screenshots/trade-to-telegram-2.png) |

## Características

- **Bilingüe ES / EN** — cambio de idioma instantáneo, todo el contenido está localizado.
- **Tema claro / oscuro**.
- **Tarjetas filtrables** — filtra por tipo (Web, Escritorio, Script/CLI) y estado (Live, Dev, MVP, WIP).
- **Secciones de flujo, comparación, roadmap y FAQ** que explican cómo encajan las herramientas.
- **Lightbox de capturas** con `yet-another-react-lightbox`.
- **Privacidad primero** — las herramientas corren localmente en tu máquina; el sitio es un índice estático y nunca recibe tus datos de trading.
- **Metadatos autogenerados** — `scripts/gen-tools-meta.py` obtiene versión, última actualización y enlaces de changelog/README desde GitHub hacia `public/tools-meta.json`.

## Stack

- [Next.js](https://nextjs.org) 16 (App Router) + React 19 + TypeScript
- [Tailwind CSS](https://tailwindcss.com) 4
- Fuentes Geist vía `next/font`
- `yet-another-react-lightbox` para la galería de capturas
- Scripts Python para generar metadatos

## Estructura del proyecto

```text
app/                  Páginas y layout de Next.js App Router
components/           UI: ToolCard, FilterBar, CompareSection, FAQSection,
                      FlowSection, RoadmapSection, toggles de idioma/tema, ...
data/tools.ts         Fuente única: las 7 herramientas y sus textos
public/
  screenshots/        Capturas usadas en el sitio y en este README
  tools-meta.json     Metadatos generados (versión, fechas, enlaces)
scripts/              Helpers Python para generar metadatos
```

## Inicio

```bash
npm install
npm run dev
```

Abre [http://localhost:3000](http://localhost:3000).

```bash
npm run build   # build de producción
npm run start   # servir el build de producción
npm run lint    # eslint
```

### Agregar o editar una herramienta

Edita `data/tools.ts` — cada entrada define slug, nombre, tipo, estado, taglines/descripciones localizadas, stack, tags y enlaces/capturas opcionales. Luego regenera los metadatos:

```bash
python scripts/gen-tools-meta.py
```

## Licencia

[MIT](LICENSE) © Sebastian Cardoza
