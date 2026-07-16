#!/usr/bin/env bash
set -Eeuo pipefail

APP_NAME="WiFi Mode Switcher"
APP_ID="wifimode"
INSTALL_DIR="/opt/$APP_ID"
BIN_PATH="/usr/local/bin/$APP_ID"
DESKTOP_PATH="/usr/share/applications/$APP_ID.desktop"
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

log() { printf '\033[1;36m[WiFi Mode Switcher]\033[0m %s\n' "$*"; }
fail() { printf '\033[1;31m[WiFi Mode Switcher]\033[0m %s\n' "$*" >&2; exit 1; }

[[ "${EUID}" -eq 0 ]] || exec sudo -E bash "$0" "$@"

command -v apt-get >/dev/null 2>&1 || fail "This installer currently supports Kali Linux and Debian-based systems only."

ENTRYPOINT=""
for candidate in wifimode.py main.py app.py src/wifimode.py; do
  if [[ -f "$SCRIPT_DIR/$candidate" ]]; then ENTRYPOINT="$candidate"; break; fi
done
[[ -n "$ENTRYPOINT" ]] || fail "Could not find the project entrypoint. Put this installer beside wifimode.py, main.py, app.py, or src/wifimode.py."

log "Installing system requirements..."
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq python3 python3-venv python3-pip iw aircrack-ng >/dev/null

log "Installing $APP_NAME..."
rm -rf "$INSTALL_DIR"
mkdir -p "$INSTALL_DIR"
cp -a "$SCRIPT_DIR/." "$INSTALL_DIR/"

if [[ -f "$INSTALL_DIR/requirements.txt" ]]; then
  python3 -m venv "$INSTALL_DIR/.venv"
  "$INSTALL_DIR/.venv/bin/python" -m pip install --disable-pip-version-check -q -r "$INSTALL_DIR/requirements.txt"
  RUNTIME=("$INSTALL_DIR/.venv/bin/python" "$INSTALL_DIR/$ENTRYPOINT")
else
  RUNTIME=("/usr/bin/python3" "$INSTALL_DIR/$ENTRYPOINT")
fi

cat > "$BIN_PATH" <<LAUNCHER
#!/usr/bin/env bash
set -Eeuo pipefail
if [[ "\$EUID" -ne 0 ]]; then exec sudo "$BIN_PATH" "\$@"; fi
exec ${RUNTIME[*]@Q} "\$@"
LAUNCHER
chmod 0755 "$BIN_PATH"

cat > "$DESKTOP_PATH" <<DESKTOP
[Desktop Entry]
Name=$APP_NAME
Comment=Switch wireless adapters between Managed and Monitor mode
Exec=$BIN_PATH
Icon=network-wireless
Terminal=true
Type=Application
Categories=Network;System;
Keywords=WiFi;wireless;monitor;managed;Kali;
DESKTOP
chmod 0644 "$DESKTOP_PATH"

if command -v update-desktop-database >/dev/null 2>&1; then update-desktop-database >/dev/null 2>&1 || true; fi

log "Installed successfully."
printf '\nOpen it from your applications menu, or run: %s\n' "$APP_ID"
printf 'To remove it later: sudo rm -rf %s %s %s\n' "$INSTALL_DIR" "$BIN_PATH" "$DESKTOP_PATH"
