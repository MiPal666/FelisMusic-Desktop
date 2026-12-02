#!/usr/bin/env bash
set -euo pipefail

source_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
install_dir="$HOME/.local/opt/felismusic"
applications_dir="${XDG_DATA_HOME:-$HOME/.local/share}/applications"
desktop_file="$applications_dir/felismusic.desktop"

if [[ -e "$install_dir" || -L "$install_dir" || -e "$desktop_file" || -L "$desktop_file" ]]; then
    echo "FelisMusic already has an installation or launcher. This installer supports fresh installations only." >&2
    exit 1
fi

if ! command -v python3 >/dev/null 2>&1; then
    echo "Install Python 3, then rerun bash install.sh." >&2
    exit 1
fi
python3 -B "$source_dir/desktop/felismusic_gui/install_check.py"

mkdir -p -- "$(dirname -- "$install_dir")" "$applications_dir"
mkdir -- "$install_dir"
launcher_tmp=""
cleanup() {
    rm -rf -- "$install_dir"
    if [[ -n "$launcher_tmp" ]]; then
        rm -f -- "$launcher_tmp"
    fi
    echo "FelisMusic installation failed." >&2
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

cp -R -- "$source_dir/desktop" "$source_dir/run-gui.sh" "$source_dir/requirements-gui.txt" "$source_dir/uninstall.sh" "$install_dir/"
chmod +x -- "$install_dir/run-gui.sh"
python3 -m venv --system-site-packages "$install_dir/env"
"$install_dir/env/bin/python" -m pip --disable-pip-version-check install -r "$install_dir/requirements-gui.txt"
# Upgrade explicitly: --system-site-packages may expose an older system yt-dlp
# that would otherwise satisfy the unpinned requirement without downloading it.
"$install_dir/env/bin/python" -m pip --disable-pip-version-check install --upgrade 'yt-dlp[default]'
"$install_dir/env/bin/python" -c 'import PySide6.QtQuick, ytmusicapi, yt_dlp, pychromecast, dbus'

launcher_tmp="$(mktemp "$applications_dir/.felismusic.XXXXXX")"
python3 - "$install_dir" > "$launcher_tmp" <<'PY'
import sys

path = sys.argv[1]
exec_path = path.replace("%", "%%")
for character in ('\\', '"', '`', '$'):
    exec_path = exec_path.replace(character, '\\' + character)

print("[Desktop Entry]")
print("Type=Application")
print("Name=FelisMusic")
print("GenericName=YouTube Music player")
print("GenericName[cs]=Přehrávač YouTube Music")
print("Comment=Play music from YouTube Music on your desktop")
print("Comment[cs]=Poslouchejte hudbu z YouTube Music na počítači")
print(f'Exec="{exec_path.replace(chr(92), chr(92) * 2)}/run-gui.sh"')
print(f"Icon={path.replace(chr(92), chr(92) * 2)}/desktop/felismusic.svg")
print("Categories=AudioVideo;Audio;Player;")
print("Terminal=false")
PY
chmod 644 -- "$launcher_tmp"
ln -- "$launcher_tmp" "$desktop_file"
trap - EXIT INT TERM
rm -f -- "$launcher_tmp"

echo "FelisMusic is installed. Start it from the application menu. You can delete the extracted ZIP folder."
