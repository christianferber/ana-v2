"""Änderung für v2: Einfacher Programmeinstieg; Oberfläche liegt in anwendung/."""

import multiprocessing
import os
import signal
from pathlib import Path

# Änderung: Die Startanzeige vor den großen Oberflächenbibliotheken laden.
from anwendung.startanzeige import Startanzeige


def spaetes_stoppsignal_absichern(app):
    # Nach 2.09.00: NiceGUI kann interrupt_main erst während der atexit-
    # Aufrufe senden. Erst nach beendetem Server bis zum Prozessende schützen.
    # Eigene Signalbehandlungen eines aufrufenden Programms bleiben erhalten.
    if app.is_stopped and signal.getsignal(signal.SIGINT) is signal.default_int_handler:
        signal.signal(signal.SIGINT, signal.SIG_IGN)


def stoppsignal_vorbereiten(app):
    # Nach 2.10.00: Vor asyncio.run installieren. Uvicorn stellt beim
    # Serverende diesen Handler wieder her, noch bevor Windows aufräumt.
    # NiceGUI ruft interrupt_main() auf, sobald is_stopped gesetzt ist.
    def bei_sigint(nummer, frame):
        if not app.is_stopped:
            signal.default_int_handler(nummer, frame)

    if signal.getsignal(signal.SIGINT) is signal.default_int_handler:
        signal.signal(signal.SIGINT, bei_sigint)


def main():
    # Änderung: Anzeige und Fachanwendung laufen in derselben App-Instanz.
    with Startanzeige() as startanzeige:
        from anwendung.oberflaeche import main as oberflaeche_starten
        from nicegui import app

        startanzeige.status(55, 'Oberfläche wird vorbereitet …')
        app.on_startup(lambda: startanzeige.status(85, 'Anwendungsfenster wird geöffnet …'))
        app.on_connect(startanzeige.bereit)
        stoppsignal_vorbereiten(app)
        try:
            oberflaeche_starten()
            spaetes_stoppsignal_absichern(app)
        except KeyboardInterrupt:
            # Nach 2.08.00: NiceGUI sendet beim Schließen des nativen Fensters
            # noch ein Stoppsignal. Nur nach beendetem Shutdown ist es erwartet.
            if not app.is_stopped:
                raise
            spaetes_stoppsignal_absichern(app)


def starten(ini='ana.ini'):
    # Änderung: Erst nach der Ordnerprüfung Startanzeige und Datenzugriffe zulassen.
    from anwendung.einstellungen import arbeitsordner_pruefen
    if arbeitsordner_pruefen(ini):
        main()


if __name__ == '__main__':
    # Änderung für v2: Bisherigen Python-Befehl und den Start aus anderen Ordnern unterstützen.
    multiprocessing.freeze_support()
    os.chdir(Path(__file__).resolve().parent)
    starten()
