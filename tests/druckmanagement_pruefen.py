"""Änderung: Windows-Drucker lesen, die eigentliche Ausgabe nur simulieren."""
import asyncio
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import AsyncMock, patch

from anwendung import druckmanagement as druck


def windows_probe(pfad, drucker):
    # Im echten Hilfsprozess ausschließlich eine nicht vorhandene Aktion ausführen.
    from win32com.shell import shell
    aufruf = shell.ShellExecuteEx

    def ohne_druck(**werte):
        assert werte['lpVerb'] == 'printto'
        werte['lpVerb'] = 'ana_test_ohne_druck_71234'
        return aufruf(**werte)

    with patch.object(shell, 'ShellExecuteEx', ohne_druck):
        druck.senden(pfad, drucker)


async def pruefen():
    namen, standard = druck.drucker_laden()
    assert standard is None or standard in namen
    with TemporaryDirectory() as temp:
        basis = Path(temp)
        # Änderung: Vorhandenen ANA-Ordner und Rückfall auf die Standardauswahl prüfen.
        fenster = AsyncMock()
        downloads = basis / 'Downloads'
        await druck.ordnerdialog(fenster, str(downloads))
        fenster.create_file_dialog.assert_awaited_once_with(druck.webview.FOLDER_DIALOG)
        downloads.mkdir()
        await druck.ordnerdialog(fenster, str(downloads))
        fenster.create_file_dialog.assert_awaited_with(druck.webview.FOLDER_DIALOG, directory=str(downloads))
        (basis / 'Unterordner').mkdir()
        (basis / 'Unterordner' / 'ignoriert.txt').touch()
        for name in ['c.pdf', 'B.txt', 'a.docx']:
            (basis / name).touch()
        liste = druck.dateien(basis)
        assert [p.name for p in liste] == ['a.docx', 'B.txt', 'c.pdf']
        # Mittlere Datei abgewählt, nach einem Fehler mit der letzten fortfahren.
        with patch.object(druck, 'ProcessPoolExecutor', ThreadPoolExecutor), \
                patch('win32com.shell.shell.ShellExecuteEx', side_effect=[OSError('Test'), 42]) as senden:
            # Fortschritt einschließlich Pause und fehlgeschlagener Übergabe prüfen.
            meldungen = []
            await_meldung = lambda anteil, text: meldungen.append((anteil, text))
            anzahl, fehler = await druck.stapel(liste[::2], 'Test Drucker', 0.01, await_meldung, asyncio.Event())
            assert meldungen == [
                (0, 'Druckauftrag für Dokument 1 von 2 · a.docx'),
                (0.5, 'Druckpause · Danach Dokument 2 von 2 · c.pdf'),
                (0.5, 'Druckauftrag für Dokument 2 von 2 · c.pdf'),
            ]
            assert anzahl == 2 and fehler == ['a.docx (Test)']
            assert [(a.kwargs['lpVerb'], a.kwargs['lpFile'], a.kwargs['lpParameters']) for a in senden.call_args_list] == [
                ('printto', str(p), '"Test Drucker"') for p in liste[::2]]

            # Während der Übergabe ohne Pause und während einer langen Pause stoppen.
            for pause in (0, 60):
                stopp = asyncio.Event()
                senden.reset_mock()
                senden.side_effect = None

                def melden(anteil, text):
                    if not pause or text.startswith('Druckpause'):
                        asyncio.get_running_loop().call_soon(stopp.set)

                lauf = druck.stapel(liste, 'Test', pause, melden, stopp)
                assert await asyncio.wait_for(lauf, 2) == (1, [])
                assert senden.call_count == 1

        # Windows muss den unbekannten Befehl ablehnen, ohne OLE-Startfehler.
        with patch.object(druck, 'senden', windows_probe):
            anzahl, fehler = await druck.stapel(liste[:1], 'Test', 0, await_meldung, asyncio.Event())
            assert anzahl == 1 and len(fehler) == 1 and '1155' in fehler[0], fehler


if __name__ == '__main__':
    # NiceGUI benötigt beim Aufbau den ursprünglichen Seitenkontext.
    druck.aufbauen(None)
    # Gemischte Auswahl mit echten NiceGUI-Kontrollkästchen umschalten.
    boxen = {i: druck.ui.checkbox(str(i), value=bool(i % 2)) for i in range(50)}
    for wert in (False, True):
        druck.alle_markieren(boxen, wert)
        assert all(box.value == wert for box in boxen.values())
    asyncio.run(pruefen())
