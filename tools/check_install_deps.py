#!/usr/bin/env python3
"""Report ZIP installation prerequisites without installing packages or using the network."""
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import sysconfig


def probe(command):
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=20,
            env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1", DENO_NO_UPDATE_CHECK="1"))
        return {"ok": result.returncode == 0,
                "output": (result.stdout + result.stderr).strip()}
    except (OSError, subprocess.TimeoutExpired) as error:
        return {"ok": False, "error": type(error).__name__}


def main():
    try:
        system = platform.freedesktop_os_release()
    except OSError:
        system = {}
    report = {"system": system.get("PRETTY_NAME", platform.system()),
        "architecture": platform.machine(), "python": platform.python_version(),
        "python_executable": sys.executable,
        "in_virtualenv": sys.prefix != sys.base_prefix}
    report["imports"] = {name: probe([sys.executable, "-B", "-c", "import " + name])
        for name in ("venv", "ensurepip", "gi", "dbus")}
    report["gstreamer"] = probe([sys.executable, "-B", "-c", """
import json
import gi
gi.require_version('Gst', '1.0')
from gi.repository import Gst
Gst.init(None)
print(Gst.version_string())
print(json.dumps({name: Gst.ElementFactory.find(name) is not None
    for name in ('playbin', 'pulsesink', 'qtdemux', 'avdec_aac', 'opusdec')}))
"""])
    deno = shutil.which("deno") or str(Path(os.environ.get("DENO_INSTALL", str(Path.home() / ".deno"))) / "bin/deno")
    report["deno"] = probe([deno, "--version"])
    report["build_tools"] = {name: bool(shutil.which(name)) for name in ("cc", "gcc", "pkg-config")}
    report["python_headers"] = {
        "Python.h": (Path(sysconfig.get_path("include")) / "Python.h").is_file(),
        "pyconfig.h": Path(sysconfig.get_config_h_filename()).is_file()}
    report["build_libraries"] = {name: probe(["pkg-config", "--modversion", name])
        for name in ("dbus-1", "glib-2.0")}
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
