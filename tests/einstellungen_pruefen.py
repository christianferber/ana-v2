"""Änderung 2.038: Einstellungen mit lokalen Konfigurationskopien gegen Original prüfen."""
import ast
import asyncio
import configparser
import contextlib
import copy
import io
from pathlib import Path
import tempfile
import hashlib
import shutil
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock, patch
import anwendung.einstellungen_ui as modul
from anwendung.einstellungen import ini_datei_lesen, ini_datei_schreiben, arbeitsordner_pruefen, pfade_erstellen, arbeitsordner_relativ


def ordneranlage_pruefen(basis, beispieldaten):
    # Änderung nach 2.06.00: Externe, relative und leere INI-Pfade mit lokalen Daten prüfen.
    with tempfile.TemporaryDirectory(dir=basis / '.lokal') as tmp:
        wurzel = Path(tmp)
        programm = wurzel / 'programm'
        programm.mkdir()
        ini = programm / 'ana.ini'
        daten = wurzel / 'vorhandene-daten'
        shutil.copytree(beispieldaten, daten)
        namen = [Path(p).name for k, p in pfade_erstellen(str(daten)).items() if k != 'arbeitsordner']
        for name in namen:
            (daten / name).mkdir(exist_ok=True)
        vorher = {p.relative_to(daten): hashlib.sha256(p.read_bytes()).digest()
                  for p in daten.rglob('*') if p.is_file()}
        config = configparser.ConfigParser()
        def pfad_setzen(wert):
            config['Anwendung'] = {'Arbeitsordner': wert}
            ini_datei_schreiben(ini, config)
        pfad_setzen(str(daten))
        # Änderung: Auswahl und Abbruch ohne echten Systemdialog nachstellen.
        with patch('tkinter.Tk'), patch('tkinter.messagebox.showwarning') as hinweis, patch('tkinter.filedialog.askdirectory') as wahl:
            assert arbeitsordner_pruefen(ini)
            hinweis.assert_not_called()
            neu = wurzel / 'neu'
            pfad_setzen(str(neu))
            wahl.return_value = ''
            assert not arbeitsordner_pruefen(ini) and not neu.exists()
            hinweis.assert_called_once()
            neu.mkdir()
            wahl.return_value = str(neu)
            assert arbeitsordner_pruefen(ini)
            assert all((neu / name).is_dir() for name in namen)
            assert arbeitsordner_pruefen(ini) and wahl.call_count == 2
            # Änderung: Eine Lücke im Bestand darf beim Abbruch nicht ergänzt werden.
            (neu / namen[0]).rmdir()
            wahl.return_value = ''
            assert not arbeitsordner_pruefen(ini) and not (neu / namen[0]).exists()
            ini.unlink()
            wahl.return_value = ''
            assert not arbeitsordner_pruefen(ini) and not ini.exists()
        assert vorher == {p.relative_to(daten): hashlib.sha256(p.read_bytes()).digest()
                          for p in daten.rglob('*') if p.is_file()}
        assert arbeitsordner_relativ(daten, daten) == '.'
        assert arbeitsordner_relativ(daten, daten / 'ana') == '..'


class Textfeld:
    # Änderung: Textänderung des Anzeigeelements ohne echten Dialog nachvollziehen.
    def __init__(self, text):
        self.text = text

    def set_text(self, text):
        self.text = text


# Änderung: Fachvergleich isoliert Zusatzprotokoll; echte Protokolle separat prüfen.
@patch('anwendung.aenderungsprotokoll.protokolliere', lambda *args: None)
def pruefen():
    basis = Path(__file__).resolve().parents[1]
    # Änderung: Unter-/Nachbarordner relativ, anderes Laufwerk absolut, Standard leer.
    assert arbeitsordner_relativ('C:/ANA/Daten', 'C:/ANA') == 'Daten'
    assert arbeitsordner_relativ('C:/Daten', 'C:/ANA') == '..\\Daten'
    assert arbeitsordner_relativ('D:/Daten', 'C:/ANA') == 'D:\\Daten'
    assert arbeitsordner_relativ('', 'C:/ANA') == ''
    config = ini_datei_lesen(basis / 'ana.ini')
    daten = Path(config['Anwendung']['Arbeitsordner']).resolve()
    assert daten == (basis.parent / '_Vorlagen' / 'ana Beispieldaten').resolve()
    ordneranlage_pruefen(basis, daten)
    original = {p: p.read_bytes() for p in (basis / 'ana.ini', daten / 'ana-betreiber.ini')}
    betreiber = ini_datei_lesen(daten / 'ana-betreiber.ini')['Betreiber']
    baum = ast.parse((basis.parent / '_Vorlagen' / 'ana' / 'ana.py').read_text(encoding='utf-8-sig'))
    namen = {'ini_speichern', 'ordner_standard', 'ordner_auswaehlen'}
    fs = [copy.deepcopy(n) for n in baum.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name in namen]
    alt = dict(configparser=configparser, Path=Path, webview=modul.webview)
    exec(compile(ast.Module(body=fs, type_ignores=[]), 'original_einstellungen', 'exec'), alt)
    app = SimpleNamespace()
    ansicht = modul.EinstellungenOberflaeche(app)
    # Änderung: Echte lokale Werte verwenden, aber ausschließlich temporäre Ziele beschreiben.
    felder = {'ini_betreiber_name': betreiber['BetreiberName'], 'ini_glaeubiger_id': betreiber['GlaeubigerID'],
              'ini_betreiber_iban': betreiber['BetreiberIBAN'], 'ini_arbeitspreis': betreiber['Waermepreis'],
              'ini_grundgebuehr': betreiber['Grundgebuehr'], 'ini_farbe_spezial': config['Anwendung']['FarbeSpezial'],
              'ini_farbe_tabelle_edit': config['Anwendung']['FarbeTabelleEdit'],
              'ini_tabelle_pagination': config['Anwendung']['TabellenZeilenProSeite']}
    for name, wert in felder.items():
        alt[name] = SimpleNamespace(value=wert)
        setattr(ansicht, name, SimpleNamespace(value=wert))
    with tempfile.TemporaryDirectory(dir=basis / '.lokal') as tmp:
        wurzel = Path(tmp)
        alt['ini'], app.ini = str(wurzel / 'ana.ini'), str(wurzel / 'ana.ini')
        alt['ini_betreiber'] = app.ini_betreiber = 'ana-betreiber.ini'
        alt['arbeitsordner'] = app.arbeitsordner = str(wurzel)
        for ausgewaehlt in (str(wurzel), str(wurzel / 'neuer-ordner'), ''):
            alt['ini_arbeitsordner'] = Textfeld(ausgewaehlt)
            ansicht.ini_arbeitsordner = Textfeld(ausgewaehlt)
            for name in ('dialog_neustart', 'dialog_einstellungen'):
                alt[name] = Mock()
                setattr(ansicht, name, Mock())
            alt['ini_einlesen'], app.ini_einlesen = Mock(), Mock()
            alt['ini_speichern']()
            vorher = {p.name: p.read_bytes() for p in wurzel.glob('*.ini')}
            # Änderung: Die Standardauswahl darf im Test keine echten Ordner erzeugen.
            with patch('anwendung.einstellungen_ui.datenstruktur_anlegen'):
                ansicht.ini_speichern()
            # Änderung: Ausschließlich die angeforderte relative Pfadschreibweise vom Originalvergleich ausnehmen.
            erwartet = configparser.ConfigParser()
            erwartet.read_string(vorher['ana.ini'].decode('utf-8'))
            erwartet['Anwendung']['Arbeitsordner'] = arbeitsordner_relativ(ausgewaehlt)
            assert dict(ini_datei_lesen(app.ini)['Anwendung']) == dict(erwartet['Anwendung'])
            assert vorher[app.ini_betreiber] == (wurzel / app.ini_betreiber).read_bytes()
            assert alt['dialog_neustart'].method_calls == ansicht.dialog_neustart.method_calls
            assert ansicht.dialog_neustart.open.call_count == int(ausgewaehlt != str(wurzel))
            assert alt['dialog_einstellungen'].method_calls == ansicht.dialog_einstellungen.method_calls
            assert app.ini_einlesen.call_count == alt['ini_einlesen'].call_count == 1
            assert not (wurzel / 'neuer-ordner').exists()
        alt['ordner_standard']()
        ansicht.ordner_standard()
        assert alt['ini_arbeitsordner'].text == ansicht.ini_arbeitsordner.text == ''
        # Änderung: Native Ordnerwahl einschließlich bisheriger Abbruchbehandlung vergleichen.
        async def dialoge():
            for wert in ((str(wurzel),), None, ()):
                links = SimpleNamespace(native=SimpleNamespace(main_window=SimpleNamespace(create_file_dialog=AsyncMock(return_value=wert))))
                rechts = SimpleNamespace(native=SimpleNamespace(main_window=SimpleNamespace(create_file_dialog=AsyncMock(return_value=wert))))
                alt['app'] = links
                with patch.object(modul, 'app', rechts):
                    await alt['ordner_auswaehlen']()
                    await ansicht.ordner_auswaehlen()
                # Änderung: Auswahl relativ anzeigen; bei Abbruch den letzten gültigen Wert behalten.
                assert ansicht.ini_arbeitsordner.text == arbeitsordner_relativ(str(wurzel))
                assert links.native.main_window.create_file_dialog.call_args_list == rechts.native.main_window.create_file_dialog.call_args_list
        asyncio.run(dialoge())
    assert original == {p: p.read_bytes() for p in original}


if __name__ == '__main__':
    try:
        # Änderung: Keine Konfigurationsinhalte oder Tracebacks weitergeben.
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            pruefen()
        print('Einstellungen: INI-Inhalte, Arbeitsordnerwechsel, Dialoge, Standard und Ordnerwahl gegen Original bestanden.')
    except Exception as fehler:
        print('Einstellungsprüfung nicht bestanden: ' + type(fehler).__name__)
        raise SystemExit(1)
