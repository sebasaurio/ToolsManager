# Antigravity CLI Statusline

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Antigravity CLI](https://img.shields.io/badge/Antigravity-CLI-9cf.svg)](https://antigravity.google)

A clean, responsive, zero-external-dependencies statusline script for **Google Antigravity CLI** (`agy`).

It provides real-time visibility into quota consumption, model reasoning state, context window usage, Git repository status, current working directory or git worktree, and RTK optimization stats.

```text
⚙ WORKING ┃ 🤖 Gemini 3.8 Flash (High) ┃ ctx ▰▱▱▱▱▱▱▱▱▱ 5% (81.5k/1.0M) ┃ ⚡ 5h: 74% ⏳2h42m ┃ Wk: 95% ┃ ⎇ main* ┃ 🌳 edge-lab
```

---

## Features

- **⚡ Real-Time Quota & Reset Timers**:
  - **5-Hour Rolling Window (`5h`)**: Displays remaining percentage and hours/minutes until quota reset (e.g. `⚡ 5h: 74% ⏳2h42m`).
  - **Weekly Balance (`Wk`)**: Shows overall weekly quota remaining (e.g. `Wk: 95%`).
  - **Dynamic Traffic-Light Colors**:
    - 🟢 **Green**: Remaining quota > 50%
    - 🟡 **Yellow**: Remaining quota between 20% and 50%
    - 🔴 **Red**: Remaining quota < 20%
  - **Multi-Model Support**: Automatically detects and switches between Gemini and 3P (Claude, GPT, etc.) quota buckets.
- **📊 Visual Context Window Meter**:
  - Progress bar (`▰▰▱▱▱▱▱▱▱▱`) showing token fill percentage.
  - Formatted token counts and max context window size (`81.5k/1.0M`).
- **🤖 Agent Lifecycle State**:
  - Real-time indicator badges: `⚡ THINKING`, `⚙ WORKING`, `✍ EDITING`, or `● IDLE`.
  - Active model identifier and reasoning effort level (`Gemini 3.8 Flash (High)`).
- **⎇ Git Repository Integration**:
  - Active branch, uncommitted dirty status (`*`), and ahead/behind upstream commits (`↑1`, `↓2`).
- **📁 Directory & Worktree Display**:
  - Current workspace or folder name (`📁 SQXTools`).
  - Inside a linked git worktree it shows the worktree name instead (`🌳 edge-lab`).
- **🛡 RTK Token Savings**:
  - Reads local `history.db` from [RTK](https://github.com/sebasaurio/rtk) if available, displaying total saved tokens and percentage reduction.
- **📐 Responsive Terminal Auto-Trimming**:
  - Automatically adapts to terminal width (`terminal_width`). On narrower windows, it gracefully drops lower-priority badges to prevent ugly line wrapping while keeping the core agent status and quota visible.

---

## Installation

### Option 1: Quick Install (Clone & Run)

```bash
git clone https://github.com/sebasaurio/antigravity-statusline.git
cd antigravity-statusline
./install.sh
```

### Option 2: Manual Installation

1. Copy `statusline.py` into your Antigravity CLI directory:

```bash
mkdir -p ~/.gemini/antigravity-cli
cp statusline.py ~/.gemini/antigravity-cli/statusline.py
chmod +x ~/.gemini/antigravity-cli/statusline.py
```

2. Add or update the `statusLine` configuration in `~/.gemini/antigravity-cli/settings.json`:

```json
{
  "statusLine": {
    "type": "command",
    "command": "/home/<your-user>/.gemini/antigravity-cli/statusline.py"
  }
}
```

3. Restart your Antigravity CLI session.

---

## How It Works

Antigravity CLI passes session state and telemetry to the command specified in `statusLine.command` via standard input (`stdin`) as a JSON payload on every state change.

`statusline.py` parses this payload (containing `quota`, `context_window`, `model`, `agent_state`, and `terminal_width`), formats it using standard ANSI escape codes, and prints a single formatted line to standard output (`stdout`).

Zero external Python packages are required (uses only Python standard library: `json`, `os`, `re`, `shutil`, `sqlite3`, `subprocess`, `sys`).

---

## Related

The upstream repo [`antigravity-statusline`](https://github.com/sebasaurio/antigravity-statusline) also ships `claude_statusline.py` (Claude Code, two-line layout) and `codex_statusline.py` (Codex MCP statusline provider) with the same styling and worktree indicator.

---

## License

[MIT](LICENSE) © Sebastian
