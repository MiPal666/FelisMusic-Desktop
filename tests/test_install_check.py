"""Prerequisite failures are aggregated; distro hints never run package managers."""
import json
from pathlib import Path
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'desktop'))
from felismusic_gui import install_check as check

ELEMENTS = dict.fromkeys(('playbin','pulsesink','qtdemux','avdec_aac','opusdec'), True)


class InstallCheckTests(unittest.TestCase):
    def setUp(self):
        loader = patch.object(check.ctypes, 'CDLL')
        loader.start()
        self.addCleanup(loader.stop)

    def run_check(self, probes, deno='deno 2.9.0\nv8 1.0'):
        with patch.object(check, 'probe', side_effect=probes), patch.object(check.shutil, 'which', return_value='/usr/bin/deno'), patch.object(check.subprocess, 'run', return_value=SimpleNamespace(returncode=0, stdout=deno)):
            return check.check()

    def test_complete_runtime_needs_no_build_tools(self):
        self.assertEqual(self.run_check([(True,'')]*4+[(True,json.dumps(ELEMENTS))]), [])

    def test_suse_missing_typelib_and_deno_are_both_reported(self):
        missing=self.run_check([(True,'')]*4+[(False,'')],deno='')
        self.assertEqual(missing,['GStreamer introspection: Gst-1.0','Deno 2.3 or newer'])
        hints='\n'.join(check.hints('opensuse-tumbleweed',missing))
        self.assertIn('sudo zypper install typelib-1_0-Gst-1_0',hints)
        self.assertIn('deno',hints)
        self.assertNotIn('gstreamer-plugins-libav deno',hints)
        self.assertIn('curl -fsSL https://deno.land/install.sh | sh',hints)
        self.assertNotIn('gcc',hints)
        self.assertNotIn('dbus-python',hints)

    def test_debian_missing_ensurepip_preserves_working_audio(self):
        missing=self.run_check([(True,''),(False,''),(True,''),(True,''),(True,json.dumps(ELEMENTS))],deno='')
        self.assertEqual(missing,['Python module: ensurepip','Deno 2.3 or newer'])
        hints='\n'.join(check.hints('debian',missing))
        self.assertIn('sudo apt install python3-venv',hints)
        self.assertNotIn('gstreamer1.0-',hints)
        self.assertIn('https://docs.deno.com/',hints)

    def test_missing_python_modules_are_all_reported(self):
        missing=self.run_check([(False,'')]*4)
        self.assertEqual(missing,['Python module: '+name for name in ('venv','ensurepip','gi','dbus')])
        hints='\n'.join(check.hints('debian',missing))
        self.assertIn('python3-gi',hints)
        self.assertIn('python3-dbus',hints)
        self.assertIn('gir1.2-gstreamer-1.0',hints)

    def test_missing_decoder_is_found_even_with_working_typelib(self):
        elements=dict(ELEMENTS,avdec_aac=False)
        self.assertEqual(self.run_check([(True,'')]*4+[(True,json.dumps(elements))]), ['GStreamer element: avdec_aac'])

    def test_missing_qt_library_is_reported_before_pip_installation(self):
        with patch.object(check.ctypes, 'CDLL', side_effect=OSError):
            missing=self.run_check([(True,'')]*4+[(True,json.dumps(ELEMENTS))])
        self.assertEqual(missing,['Qt runtime library: libgthread-2.0.so.0'])
        self.assertIn('sudo zypper install libgthread-2_0-0', '\n'.join(check.hints('opensuse-tumbleweed',missing)))
        self.assertIn('sudo apt install libglib2.0-0t64', '\n'.join(check.hints('debian',missing)))

    def test_unsupported_deno_versions_are_rejected(self):
        for version in ('deno 1.45.0','deno 2.2.9','unexpected'):
            self.assertIn('Deno 2.3 or newer',self.run_check([(True,'')]*4+[(True,json.dumps(ELEMENTS))],version))

    def test_unknown_distro_gets_no_guessed_package_manager(self):
        hints='\n'.join(check.hints('unknown',['Python module: dbus']))
        self.assertNotIn('sudo',hints)
        self.assertIn('Install the missing prerequisites',hints)
