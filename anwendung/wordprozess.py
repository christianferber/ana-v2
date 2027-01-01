"""Nach 2.09.00: Word im Hauptthread eines eigenen Prozesses betreiben."""
import multiprocessing
from pathlib import Path

from anwendung import dokumente


def _export(konvertieren, quelle, ziel, ausgabe):
    # Nur Fortschrittswerte und Ergebnis senden, keine Kundendaten oder COM-Objekte.
    with ausgabe:
        try:
            konvertieren(quelle, ziel, ausgabe.send)
        except Exception:
            ausgabe.send('Fehler')
        else:
            ausgabe.send('Fertig')


def _stapel(konvertieren, quelle, ziel, fortschritt):
    # Word kann ein anderes Arbeitsverzeichnis als ANA verwenden.
    quelle = str(Path(quelle).resolve())
    ziel = str(Path(ziel).resolve())
    kontext = multiprocessing.get_context('spawn')
    eingang, ausgabe = kontext.Pipe(duplex=False)
    prozess = kontext.Process(target=_export, args=(konvertieren, quelle, ziel, ausgabe))
    with eingang, ausgabe:
        prozess.start()
        # Bei einem unerwarteten Prozessende muss der Leser EOF erhalten.
        ausgabe.close()
        try:
            wert = eingang.recv()
            while isinstance(wert, int):
                fortschritt(wert)
                wert = eingang.recv()
        finally:
            eingang.close()
            prozess.join()
            code = prozess.exitcode
            prozess.close()
    # Die bestehende Exportsteuerung zeigt den Fehler und entsperrt die Taste.
    if wert != 'Fertig' or code != 0:
        raise RuntimeError('Word konnte die PDF-Erstellung nicht abschließen.')


def abrechnung_pdf_konvertieren(quelle, ziel, fortschritt):
    _stapel(dokumente.abrechnung_pdf_konvertieren, quelle, ziel, fortschritt)


def rueckverguetung_pdf_konvertieren(quelle, ziel, fortschritt):
    _stapel(dokumente.rueckverguetung_pdf_konvertieren, quelle, ziel, fortschritt)
