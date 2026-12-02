"""ZIP prerequisite checks using only the system Python standard library."""
import ctypes
import json
import os
from pathlib import Path
import platform
import re
import shlex
import shutil
import subprocess
import sys


def probe(code):
    try:
        result = subprocess.run([sys.executable, "-B", "-c", code],
            capture_output=True, text=True, timeout=20)
        return result.returncode == 0, result.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return False, ""


def check():
    missing = []
    try:
        ctypes.CDLL("libgthread-2.0.so.0")
    except OSError:
        missing.append("Qt runtime library: libgthread-2.0.so.0")
    modules = {}
    for name in ("venv", "ensurepip", "gi", "dbus"):
        modules[name], _ = probe("import " + name)
        if not modules[name]:
            missing.append("Python module: " + name)
    if modules["gi"]:
        ok, output = probe("""
import gi, json
gi.require_version('Gst', '1.0')
from gi.repository import Gst
Gst.init(None)
print(json.dumps({name: Gst.ElementFactory.find(name) is not None
    for name in ('playbin', 'pulsesink', 'qtdemux', 'avdec_aac', 'opusdec')}))
""")
        if not ok:
            missing.append("GStreamer introspection: Gst-1.0")
        else:
            try:
                elements = json.loads(output)
                for name in ("playbin", "pulsesink", "qtdemux", "avdec_aac", "opusdec"):
                    if not elements.get(name):
                        missing.append("GStreamer element: " + name)
            except (ValueError, AttributeError):
                missing.append("GStreamer element detection")
    deno = shutil.which("deno") or str(Path(os.environ.get("DENO_INSTALL", str(Path.home() / ".deno"))) / "bin/deno")
    try:
        result = subprocess.run([deno, "--version"], capture_output=True, text=True,
            timeout=10, env=dict(os.environ, DENO_NO_UPDATE_CHECK="1"))
        match = re.match(r"deno\s+(\d+)\.(\d+)\.", result.stdout)
        if result.returncode != 0 or match is None or tuple(map(int, match.groups())) < (2, 3):
            missing.append("Deno 2.3 or newer")
    except (OSError, subprocess.TimeoutExpired):
        missing.append("Deno 2.3 or newer")
    return missing


def hints(system_id, missing):
    python_tag = "python" + str(sys.version_info.major) + str(sys.version_info.minor)
    packages = []
    if system_id == "opensuse-tumbleweed":
        if any("venv" in item or "ensurepip" in item for item in missing):
            packages.append(python_tag + "-pip")
        if "Python module: gi" in missing:
            packages.append(python_tag + "-gobject")
        if "Python module: dbus" in missing:
            packages.append(python_tag + "-dbus-python")
        if any("GStreamer" in item for item in missing) or "Python module: gi" in missing:
            packages += ["typelib-1_0-Gst-1_0", "gstreamer-plugins-base",
                "gstreamer-plugins-good", "gstreamer-plugins-libav"]
        if "Qt runtime library: libgthread-2.0.so.0" in missing:
            packages.append("libgthread-2_0-0")
        command = "sudo zypper install "
    elif system_id in ("debian", "ubuntu"):
        if any("venv" in item or "ensurepip" in item for item in missing):
            packages.append("python3-venv")
        if "Python module: gi" in missing:
            packages.append("python3-gi")
        if "Python module: dbus" in missing:
            packages.append("python3-dbus")
        if "Qt runtime library: libgthread-2.0.so.0" in missing:
            packages.append("libglib2.0-0t64")
        if any("GStreamer" in item for item in missing) or "Python module: gi" in missing:
            packages += ["gir1.2-gstreamer-1.0", "gstreamer1.0-plugins-base",
                "gstreamer1.0-plugins-good", "gstreamer1.0-libav", "gstreamer1.0-pulseaudio"]
        command = "sudo apt install "
    else:
        command = ""
    lines = []
    if packages:
        lines += ["Install the missing system prerequisites, then rerun bash install.sh:",
            command + " ".join(shlex.quote(p) for p in dict.fromkeys(packages))]
    if "Deno 2.3 or newer" in missing:
        lines += ["Deno installation/update instructions:",
            "https://docs.deno.com/runtime/getting_started/installation/",
            "Install Deno for your user account (without sudo):",
            "curl -fsSL https://deno.land/install.sh | sh"]
    if not lines:
        lines.append("Install the missing prerequisites for this Python, then rerun bash install.sh.")
    return lines


def main():
    missing = check()
    if not missing:
        print("FelisMusic prerequisites OK (system D-Bus; no compilation required).")
        return 0
    print("FelisMusic cannot be installed yet. Missing prerequisites:", file=sys.stderr)
    for item in missing:
        print("  - " + item, file=sys.stderr)
    try:
        system = platform.freedesktop_os_release().get("ID", "")
    except OSError:
        system = ""
    for line in hints(system, missing):
        print(line, file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
