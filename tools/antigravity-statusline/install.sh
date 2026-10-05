#!/usr/bin/env bash
set -e

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR="${HOME}/.gemini/antigravity-cli"
TARGET_SCRIPT="${TARGET_DIR}/statusline.py"
SETTINGS_FILE="${TARGET_DIR}/settings.json"

echo "============================================="
echo "  Antigravity CLI Statusline Installer"
echo "============================================="

if ! command -v python3 >/dev/null 2>&1; then
    echo "[-] Error: python3 is required but not found in PATH."
    exit 1
fi

mkdir -p "${TARGET_DIR}"

echo "[+] Installing statusline.py to ${TARGET_SCRIPT}..."
cp "${DIR}/statusline.py" "${TARGET_SCRIPT}"
chmod +x "${TARGET_SCRIPT}"

# Configure settings.json
if [ -f "${SETTINGS_FILE}" ]; then
    echo "[+] Updating ${SETTINGS_FILE}..."
    python3 - <<EOF
import json

path = "${SETTINGS_FILE}"
try:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
except Exception:
    data = {}

data["statusLine"] = {
    "type": "command",
    "command": "${TARGET_SCRIPT}"
}

with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)

print("[✓] Statusline hook configured in settings.json")
EOF
else
    echo "[+] Creating new ${SETTINGS_FILE}..."
    cat > "${SETTINGS_FILE}" <<EOF
{
  "statusLine": {
    "type": "command",
    "command": "${TARGET_SCRIPT}"
  }
}
EOF
    echo "[✓] Created settings.json with statusline hook"
fi

echo ""
echo "============================================="
echo "  Installation completed successfully!"
echo "  Restart your Antigravity CLI to see it live."
echo "============================================="
