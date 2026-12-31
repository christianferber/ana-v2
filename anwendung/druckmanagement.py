"""Änderung nach 2.07.00: Lokaler Stapeldruck über die Windows-Dateizuordnung."""
import asyncio
import math
from concurrent.futures import ProcessPoolExecutor
from anwendung.druckauftrag import senden
from pathlib import Path

from nicegui import app, ui
import webview


def dateien(ordner):
    # Nur die sichtbare Ordnerebene lesen, keine verlinkten Ziele drucken.
    return sorted((p for p in ordner.iterdir() if p.is_file() and not p.is_symlink()),
                  key=lambda p: p.name.casefold())


def alle_markieren(auswahl, markiert):
    # Auch Dateien außerhalb des sichtbaren Listenbereichs umschalten.
    for box in auswahl.values():
        box.set_value(markiert)


def drucker_laden():
    import win32print
    flags = win32print.PRINTER_ENUM_LOCAL | win32print.PRINTER_ENUM_CONNECTIONS
    namen = sorted({p[2] for p in win32print.EnumPrinters(flags)}, key=str.casefold)
    try:
        standard = win32print.GetDefaultPrinter()
    except win32print.error:
        standard = None
    return namen, standard if standard in namen else None


async def stapel(auswahl, drucker, pause, melden, stopp):
    # Nur eine Datei gleichzeitig übergeben, damit keine weiteren Aufträge anstehen.
    fehler = []
    bearbeitet = 0
    gesamt = len(auswahl)
    loop = asyncio.get_running_loop()
    with ProcessPoolExecutor(max_workers=1) as prozess:
        for nummer, pfad in enumerate(auswahl, 1):
            if stopp.is_set():
                break
            dokument = f'{nummer} von {gesamt} · {pfad.name}'
            if nummer > 1 and pause:
                # Abbruch beendet auch eine lange Pause sofort.
                melden((nummer - 1) / gesamt, f'Druckpause · Danach Dokument {dokument}')
                try:
                    await asyncio.wait_for(stopp.wait(), timeout=pause)
                except TimeoutError:
                    pass
                if stopp.is_set():
                    break
            melden(bearbeitet / gesamt, f'Druckauftrag für Dokument {dokument}')
            try:
                await loop.run_in_executor(prozess, senden, pfad, drucker)
            except Exception as grund:
                # Windows-Fehler sichtbar machen, damit die Ursache erkennbar bleibt.
                fehler.append(f'{pfad.name} ({grund or type(grund).__name__})')
            bearbeitet += 1
    return bearbeitet, fehler


async def ordnerdialog(fenster, downloads):
    # Änderung: Bei jeder Auswahl prüfen, ob der ANA-Downloads-Ordner noch existiert.
    if downloads and Path(downloads).is_dir():
        return await fenster.create_file_dialog(webview.FOLDER_DIALOG, directory=str(Path(downloads).absolute()))
    return await fenster.create_file_dialog(webview.FOLDER_DIALOG)


def aufbauen(anwendung):
    # Alle Häkchen und die laufende Druckserie gehören zu dieser Ansicht.
    auswahl = {}
    aktiv = False
    # Das Stoppsignal gilt nur für die aktuelle Serie dieser Ansicht.
    stopp = asyncio.Event()

    def abbrechen():
        if aktiv:
            stopp.set()
            stopptaste.disable()
            status.set_text('Abbruch angefordert. Eine laufende Übergabe wird noch abgeschlossen.')

    def alle(markiert):
        if not aktiv:
            alle_markieren(auswahl, markiert)

    async def laden():
        # Bei gestopptem Druckdienst keine veraltete Auswahl anbieten.
        try:
            namen, standard = await asyncio.to_thread(drucker_laden)
        except Exception:
            drucker.set_options([], value=None)
            ui.notify('Windows-Drucker konnten nicht geladen werden. Bitte Druckdienst prüfen und Ordner erneut wählen.', type='negative')
            return
        drucker.set_options(namen, value=drucker.value if drucker.value in namen else standard)
        if not namen:
            ui.notify('Keine Windows-Drucker verfügbar.', type='warning')

    async def waehlen():
        pfade = await ordnerdialog(app.native.main_window, anwendung.ordner_downloads)
        if not pfade:
            return
        ordner = Path(pfade[0])
        liste.clear()
        auswahl.clear()
        titel.set_text(str(ordner))
        # Bei einem Ordnerwechsel den vorherigen Druckfortschritt ausblenden.
        balken.set_visibility(False)
        status.set_text('')
        try:
            inhalt = await asyncio.to_thread(dateien, ordner)
        except OSError:
            status.set_text('Ordner konnte nicht gelesen werden.')
            return
        with liste:
            for pfad in inhalt:
                auswahl[pfad] = ui.checkbox(pfad.name, value=True)
        status.set_text(f'{len(inhalt)} Dateien gefunden.')
        await laden()

    # Dokumentname und Fortschritt gemeinsam über der Dateiliste anzeigen.
    def fortschritt(anteil, text):
        balken.set_value(anteil)
        balken.set_visibility(True)
        status.set_text(text)

    async def drucken():
        nonlocal aktiv
        if aktiv:
            return
        dateiliste = [p for p, box in auswahl.items() if box.value]
        if not dateiliste or not drucker.value:
            ui.notify('Bitte Dateien und einen Drucker auswählen.', type='warning')
            return
        if pause.value is None or not math.isfinite(pause.value) or pause.value < 0:
            ui.notify('Bitte eine Verzögerung ab 0 Sekunden eingeben.', type='warning')
            return
        aktiv = True
        stopp.clear()
        stopptaste.enable()
        elemente = [start, ordnerknopf, drucker, pause, anwahl, abwahl, *auswahl.values()]
        for element in elemente:
            element.disable()
        try:
            # Übersprungene Dateien weder als Erfolg noch als Fehler zählen.
            anzahl, fehler = await stapel(dateiliste, drucker.value, pause.value, fortschritt, stopp)
            gesamt = len(dateiliste)
            text = f'{anzahl - len(fehler)} von {gesamt} Dateien an Windows übergeben.'
            if anzahl < gesamt:
                text = f'Abgebrochen. {gesamt - anzahl} Dateien übersprungen. ' + text
            if fehler:
                text += ' Übergabe fehlgeschlagen für ' + ', '.join(fehler)
            fortschritt(anzahl / gesamt, text)
        finally:
            stopptaste.disable()
            aktiv = False
            for element in elemente:
                element.enable()

    with ui.column().classes('w-full'):
        with ui.row().classes('w-full items-center'):
            ordnerknopf = ui.button('Ordner auswählen', icon='folder', on_click=waehlen)
            titel = ui.label('Kein Ordner ausgewählt').classes('break-all')
        with ui.row().classes('w-full items-center'):
            drucker = ui.select([], label='Drucker').classes('grow min-w-64')
            pause = ui.number('Verzögerung in Sekunden', value=10, min=0, step=1).classes('w-56')
            start = ui.button('Drucken', icon='print', on_click=drucken)
            stopptaste = ui.button('Abbrechen', icon='stop', on_click=abbrechen)
            stopptaste.disable()
        ui.label('Windows benötigt für jeden Dateityp ein Programm, das „Drucken an“ unterstützt.')
        status = ui.label().classes('break-all')
        # Erst beim Start einer gültigen Druckserie einblenden.
        balken = ui.linear_progress(value=0, show_value=False).classes('w-full').props('rounded size=10px')
        balken.set_visibility(False)
        # Sammelauswahl bleibt beim Scrollen erreichbar.
        with ui.row():
            anwahl = ui.button('Alle auswählen', on_click=lambda: alle(True))
            abwahl = ui.button('Alle abwählen', on_click=lambda: alle(False))
        liste = ui.column().classes('w-full gap-0 overflow-auto max-h-[45vh]')
