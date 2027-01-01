"""Änderung: Startanzeige, Startreihenfolge und Bereinigung lokal prüfen."""
import contextlib
import gc
import io
from types import SimpleNamespace
from unittest.mock import patch

from anwendung.startanzeige import Startanzeige


def pruefen():
    # Änderung: Mehrfaches Öffnen/Schließen darf weder Tk-Fenster noch Threads hinterlassen.
    for fertig in (False, True, True):
        with Startanzeige() as anzeige:
            assert anzeige._sichtbar.is_set() and anzeige._thread.is_alive()
            anzeige.status(55, 'Oberfläche wird vorbereitet …')
            if fertig:
                anzeige.bereit()
                anzeige._thread.join(timeout=3)
                assert not anzeige._thread.is_alive()
        assert not anzeige._thread.is_alive()
        gc.collect()
    # Änderung: Das Programm muss auch ohne verfügbare Tk-Anzeige weiter starten können.
    with patch.dict('sys.modules', {'tkinter': None}), contextlib.redirect_stderr(io.StringIO()):
        with Startanzeige() as anzeige:
            anzeige._thread.join(timeout=3)
        assert not anzeige._thread.is_alive()
    # Änderung: Der Einstieg lädt die Fachoberfläche erst nach dem Start der Anzeige.
    import sys
    assert 'anwendung.oberflaeche' not in sys.modules
    import ana
    # Nach 2.09.00: Im eigenen Prozess genau den Colorama-Aufruf aus dem
    # Fehlerbild unterbrechen. Der Testprozess selbst behält sein SIGINT.
    import subprocess
    # Nach 2.10.00: Das native Stoppsignal genau in der Windows-Aufräumphase
    # auslösen. Ein normaler Abbruch vor dem Stopp muss weiterhin ankommen.
    aufraeumen = """
import _thread, asyncio
from types import SimpleNamespace
import ana
app = SimpleNamespace(is_stopped=False)
ana.stoppsignal_vorbereiten(app)
try:
    _thread.interrupt_main()
except KeyboardInterrupt:
    pass
else:
    raise AssertionError('Abbruch vor dem Serverstopp fehlt')
class TestLoop(asyncio.ProactorEventLoop):
    def _run_forever_cleanup(self):
        _thread.interrupt_main()
        super()._run_forever_cleanup()
async def beenden():
    app.is_stopped = True
asyncio.run(beenden(), loop_factory=TestLoop)
"""
    subprocess.run([sys.executable, '-c', aufraeumen], check=True, timeout=30)
    probe = """
import _thread
from types import SimpleNamespace
from colorama import initialise, win32
import ana

ana.spaetes_stoppsignal_absichern(SimpleNamespace(is_stopped=False))
try:
    _thread.interrupt_main()
except KeyboardInterrupt:
    pass
else:
    raise AssertionError('Tastaturabbruch im Betrieb unterdrückt')

def konsolenabfrage(*args):
    _thread.interrupt_main()
    print('Konsolenabfrage abgeschlossen')
    return False

# Die echte atexit-Funktion läuft erst nach dem Stopp der Anwendung.
initialise.init()
win32._winapi_test = konsolenabfrage
ana.spaetes_stoppsignal_absichern(SimpleNamespace(is_stopped=True))
"""
    # Gegenprobe ohne Schutz muss die ursprüngliche atexit-Ausnahme auslösen.
    vorher = probe.replace('is_stopped=True', 'is_stopped=False')
    alt = subprocess.run([sys.executable, '-c', vorher], capture_output=True, check=True)
    assert b'KeyboardInterrupt' in alt.stderr and b'reset_all' in alt.stderr
    ergebnis = subprocess.run([sys.executable, '-c', probe], capture_output=True, check=True)
    assert b'Konsolenabfrage abgeschlossen' in ergebnis.stdout
    assert b'KeyboardInterrupt' not in ergebnis.stderr and b'Exception ignored' not in ergebnis.stderr
    # Die folgenden simulierten App-Starts dürfen den laufenden Test nicht umstellen.
    for fehler in (False, True):
        ereignisse = []
        callbacks = {}
        class Anzeige:
            def __enter__(self):
                ereignisse.append('Anzeige geöffnet')
                return self
            def status(self, wert, text):
                ereignisse.append(wert)
            def bereit(self):
                ereignisse.append('Verbunden')
            def __exit__(self, *args):
                ereignisse.append('Anzeige bereinigt')
        def oberflaeche():
            ereignisse.append('Oberfläche gestartet')
            if fehler:
                raise RuntimeError('Lokaler Startfehler')
            callbacks['startup']()
            callbacks['connect']()
        # Nach 2.09.00: Die simulierte Anwendung meldet das reguläre Ende.
        app = SimpleNamespace(is_stopped=True, on_startup=lambda f: callbacks.update(startup=f),
                              on_connect=lambda f: callbacks.update(connect=f))
        with patch('signal.signal'), patch.object(ana, 'Startanzeige', Anzeige), patch.dict('sys.modules', {
            'anwendung.oberflaeche': SimpleNamespace(main=oberflaeche),
            'nicegui': SimpleNamespace(app=app)}):
            try:
                ana.main()
            except RuntimeError:
                assert fehler
        assert ereignisse[0] == 'Anzeige geöffnet'
        assert ereignisse[-1] == 'Anzeige bereinigt'
        if not fehler:
            assert ereignisse == ['Anzeige geöffnet',55,'Oberfläche gestartet',85,'Verbunden','Anzeige bereinigt']
    # Nach 2.08.00: Spätes NiceGUI-Signal und echten Abbruch unterscheiden.
    for gestoppt in (False, True):
        app.is_stopped = gestoppt
        def unterbrechen():
            raise KeyboardInterrupt
        with patch('signal.signal'), patch.object(ana, 'Startanzeige', Anzeige), patch.dict('sys.modules', {
            'anwendung.oberflaeche': SimpleNamespace(main=unterbrechen),
            'nicegui': SimpleNamespace(app=app)}):
            try:
                ana.main()
            except KeyboardInterrupt:
                assert not gestoppt
            else:
                assert gestoppt
            assert ereignisse[-1] == 'Anzeige bereinigt'
    print('Startanzeige: echte Fenster, Abschluss, Startfehler, Ausfall und Ladefolge bestanden.')


if __name__ == '__main__':
    pruefen()
