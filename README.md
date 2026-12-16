# Trading Tools — Algo Trading Toolkit

**English** | [Español](README.es.md)

**A directory of the tools I build to design, calibrate, analyze and organize algorithmic trading strategies.**

[![Live demo](https://img.shields.io/badge/Live%20demo-tools--manager--eight.vercel.app-000?style=flat-square&logo=vercel&logoColor=white)](https://tools-manager-eight.vercel.app)
[![Next.js](https://img.shields.io/badge/Next.js-16-000?style=flat-square&logo=nextdotjs&logoColor=white)](https://nextjs.org)
[![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)](https://www.typescriptlang.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)

![MetaTrader Analyzer dashboard](public/screenshots/metatrader-analysis.png)

## Why

I use [StrategyQuant X](https://strategyquant.com) and MetaTrader 5 every day for systematic trading. Over time I built utilities to fill gaps in that workflow: calibrating block settings, reviewing trade history, sending trade notifications to Telegram and organizing hundreds of generated strategies.

**ToolsManager** is the single place that indexes all of them — in Spanish and English, with status, stack, screenshots and metadata for each tool.

## The tools

| Tool | Type | Status | What it does |
| --- | --- | --- | --- |
| [**SQX ResultsPlugins**](https://github.com/sebasaurio/SQXPlugins) | Plugin / HTML | Live | 18 single-file plugins that run inside the StrategyQuant X *Results* tab. Offline validation suite: yearly performance, real execution costs, drawdown anatomy, edge decay (IS/OOS), permutation tests, Monte Carlo and more. |
| [**Block Settings Generator**](https://github.com/sebasaurio/BlockSettings) | Web | Live | Reads `config.xml` from SQX's `BlockSettings.zip`, computes calibrated indicator ranges (power-law scale based on strategy mode and real volatility) and downloads a patched `.sqb` ready to import into AlgoWizard. |
| [**MetaTrader Analyzer**](https://github.com/sebasaurio/MetatraderAnalysis) | Web | Live | Turns CSV exports (native or from StrategyQuant) into interactive dashboards: profit factor, win rate, drawdown, equity curves, Monte Carlo, risk of ruin, temporal heatmaps and MAE/MFE analysis. |
| [**SQX Organizer**](https://github.com/sebasaurio/VirtualSQX) | Desktop | MVP | Windows desktop app (Tauri) that organizes SQX strategies without moving physical files: virtual folders, collections, tags, Kanban status board, history and SHA-256 duplicate detection. |
| **TradeToTelegram** | Script / EA | Live | Full MT5 ↔ Telegram bridge: real-time position/order/balance notifications, daily summary and remote commands from chat (`/posiciones`, `/estadisticas`, `/historial`, `/screenshot`). |
| **SQXTools** | CLI / Python | Live | Research and build-orchestration toolkit: parses `.cfx` / `.sqb` files to JSON/YAML/Markdown, detects builder configuration inconsistencies and orchestrates SQX builds. |
| [**Antigravity Statusline**](https://github.com/sebasaurio/antigravity-statusline) | Script / Python | Live | Zero-dependency statusline for Google Antigravity CLI with live quota, context window meter, Git branch and RTK metrics. |

> Tools with a linked name have public source on GitHub (MIT licensed). The remaining tools are not public yet.

## Screenshots

| Block Settings Generator | SQX Organizer |
| --- | --- |
| ![Block Settings Generator](public/screenshots/block-settings.png) | ![SQX Organizer](public/screenshots/sqx-organizer-1.png) |

| TradeToTelegram | |
| --- | --- |
| ![TradeToTelegram](public/screenshots/trade-to-telegram-1.png) | ![TradeToTelegram](public/screenshots/trade-to-telegram-2.png) |

## Features

- **Bilingual ES / EN** — instant language toggle, every tool has localized copy.
- **Dark / light theme**.
- **Filterable tool cards** — filter by type (Web, Desktop, Script/CLI) and status (Live, Dev, MVP, WIP).
- **Flow, comparison, roadmap and FAQ sections** explaining how the tools fit together.
- **Screenshot lightbox** powered by `yet-another-react-lightbox`.
- **Privacy first** — the tools run locally on your machine; the site is a static index and never receives your trading data.
- **Auto-generated metadata** — `scripts/gen-tools-meta.py` pulls version, last update and changelog/README links from GitHub into `public/tools-meta.json`.

## Tech stack

- [Next.js](https://nextjs.org) 16 (App Router) + React 19 + TypeScript
- [Tailwind CSS](https://tailwindcss.com) 4
- Geist fonts via `next/font`
- `yet-another-react-lightbox` for the screenshot gallery
- Python scripts for metadata generation

## Project structure

```text
app/                  Next.js App Router pages and layout
components/           UI: ToolCard, FilterBar, CompareSection, FAQSection,
                      FlowSection, RoadmapSection, Lang/Theme toggles, ...
data/tools.ts         Single source of truth: the 7 tools and their copy
public/
  screenshots/        App screenshots used on the site and in this README
  tools-meta.json     Generated metadata (version, dates, links)
scripts/              Python helpers to generate tools metadata
```

## Getting started

```bash
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000).

```bash
npm run build   # production build
npm run start   # serve the production build
npm run lint    # eslint
```

### Adding or editing a tool

Edit `data/tools.ts` — each entry defines slug, name, type, status, localized taglines/descriptions, stack, tags and optional links/screenshots. Then regenerate the metadata:

```bash
python scripts/gen-tools-meta.py
```

## License

[MIT](LICENSE) © Sebastian Cardoza
