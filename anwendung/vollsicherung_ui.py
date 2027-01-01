"""Änderung nach 2.05.00: Sicherungseinstellungen und Fortschritt ohne Fachänderungen."""
import threading
from pathlib import Path
from anwendung.einstellungen import arbeitsordner_relativ
from types import SimpleNamespace

from nicegui import app, ui
import webview

from anwendung.vollsicherung import (einstellungen_lesen, einstellungen_pruefen,
                                    vorhandenes_sicherungsziel, vollsicherung_erstellen)


class VollsicherungSteuerung:
    # Änderung: Eine gemeinsame Startsperre verhindert gleichzeitige manuelle/automatische ZIPs.
    def __init__(self, anwendung):
        self.anwendung = anwendung
        self.sperre = threading.Lock()
        self.thread = None
        self.status = SimpleNamespace(wert=0, text='', fertig=False, fehler=None, ergebnis=None)

    # Nach 2.09.00: Den tatsächlichen Anlass unabhängig vom Automatik-Häkchen übergeben.
    def starten(self, werte, *, beim_beenden=False):
        if not self.sperre.acquire(blocking=False):
            raise ValueError('Eine Sicherung läuft bereits. Bitte warten.')
        self.status = SimpleNamespace(wert=0, text='Sicherung wird vorbereitet …', fertig=False,
                                      fehler=None, ergebnis=None)
        def fortschritt(wert, text):
            self.status.wert, self.status.text = wert, text
        def sichern():
            try:
                self.status.ergebnis = vollsicherung_erstellen(
                    self.anwendung.arbeitsordner, self.anwendung.ini, dict(werte), fortschritt,
                    beim_beenden=beim_beenden)
            except Exception as fehler:
                # Änderung: Dateninhalte und interne Fehlermeldungen nicht in der Oberfläche ausgeben.
                self.status.fehler = str(fehler) if isinstance(fehler, ValueError) else (
                    'Sicherung fehlgeschlagen. Bitte freien Speicher, Zugriffsrechte und geänderte oder geöffnete Dateien prüfen.')
            finally:
                self.status.fertig = True
                self.sperre.release()
        try:
            self.thread = threading.Thread(target=sichern, name='ANA-Vollsicherung', daemon=False)
            self.thread.start()
        except Exception:
            self.sperre.release()
            raise

    def manuell(self, werte):
        # Änderung: Der Hintergrundthread meldet nur Status; UI-Zugriffe bleiben im Client-Kontext.
        try:
            einstellungen_pruefen(werte, self.anwendung.arbeitsordner)
            self.starten(werte)
        except (ValueError, TypeError, OSError) as fehler:
            ui.notify(str(fehler) if isinstance(fehler, ValueError) else 'Sicherung konnte nicht gestartet werden.', type='negative')
            return
        with ui.dialog().props('persistent') as dialog, ui.card().classes('ana-backup-progress'):
            ui.label('Vollsicherung').classes('text-xl shrink-0')
            # Änderung: Fester, scrollbarer Meldungsbereich hält den Dialog auch bei langen Pfaden stabil.
            with ui.column().classes('ana-backup-message'):
                text = ui.label(self.status.text)
                pfad = ui.label('')
            # Änderung: Ein Gesamtbalken für Komprimieren, ZIP-Prüfung und fertige Sicherung.
            # Änderung: Automatische Rohwertbeschriftung (zum Schluss „1“) ausdrücklich deaktivieren.
            balken = ui.linear_progress(value=0, show_value=False, size='12px').classes('w-full shrink-0 ana-backup-total').props('aria-label="Gesamtfortschritt Komprimieren und Sichern"')
            prozent = ui.label('Gesamtfortschritt: 0 %').classes('shrink-0')
            # Änderung: Buttonplatz von Anfang an reservieren, erst nach Abschluss freigeben.
            schliessen = ui.button('Schließen', on_click=dialog.close).classes('self-start shrink-0')
            schliessen.disable()
        def aktualisieren():
            balken.set_value(self.status.wert)
            # Änderung: Vor Abschluss keine auf 100 % aufgerundete Anzeige.
            prozent.set_text(f'Gesamtfortschritt: {int(self.status.wert * 100)} %')
            text.set_text(self.status.text)
            if not self.status.fertig:
                return
            timer.deactivate()
            schliessen.enable()
            if self.status.fehler:
                text.set_text(self.status.fehler)
                prozent.set_text('Nicht abgeschlossen')
            else:
                archiv, warnungen = self.status.ergebnis
                text.set_text('Sicherung gespeichert:')
                pfad.set_text(str(archiv))
                if warnungen:
                    text.set_text('Sicherung vollständig. Einige alte Sicherungen konnten nicht gelöscht werden.')
        timer = ui.timer(.1, aktualisieren)
        dialog.open()

    def beim_beenden(self):
        # Nach 2.10.00: Ein Fenster für Prüfung, laufende und neue Sicherungen.
        try:
            sicherung_beim_beenden_anzeigen(self)
        except Exception:
            native_fehler_anzeigen('Die Sicherung beim Programmende konnte nicht erstellt werden. Bitte Sicherungseinstellungen, Zielordner und Zugriffsrechte prüfen.')

    def abschliessen(self, melden):
        # Eine laufende manuelle Sicherung auch bei deaktivierter Automatik abwarten.
        from anwendung.vollsicherung import aktuell
        if self.thread is not None and self.thread.is_alive():
            melden('Laufende Sicherung wird abgeschlossen …')
        else:
            werte = einstellungen_lesen(self.anwendung.ini)
            if not werte['automatisch']:
                return 'Automatische Sicherung ist deaktiviert.', None
            melden('Sicherungsordner wird geprüft …')
            try:
                ziel = vorhandenes_sicherungsziel(werte['ordner'])
            except ValueError as fehler:
                return '', str(fehler)
            einstellungen_pruefen(werte, self.anwendung.arbeitsordner)
            melden('Letzte Sicherung und Wochenfrist werden geprüft …')
            if aktuell(self.anwendung.arbeitsordner, ziel):
                return 'Sicherung ist aktuell. Keine neue Sicherung erforderlich.', None
            self.starten(werte, beim_beenden=True)
        return None, None


def native_fehler_anzeigen(text):
    # Änderung: Auch nach geschlossenem Hauptfenster bleibt ein Sicherungsfehler erkennbar.
    import ctypes
    # Änderung: Auch Anzeige-/Aufräumhinweise können eine erfolgreich erstellte Sicherung betreffen.
    ctypes.windll.user32.MessageBoxW(None, text, 'ANA – Datensicherung', 0x30)


def sicherung_beim_beenden_anzeigen(steuerung):
    # Nach 2.10.00: Die Anzeige bleibt unabhängig vom geschlossenen Hauptfenster.
    from anwendung.sicherungsanzeige import Sicherungsanzeige
    anzeige = None
    sichtbar = False

    def melden(text):
        if sichtbar:
            anzeige.aktivitaet(text)

    try:
        try:
            anzeige = Sicherungsanzeige()
            sichtbar = anzeige.starten()
        except Exception:
            # Auch ohne Fenster die Sicherung vollständig durchführen.
            sichtbar = False
        abschluss, hinweis = steuerung.abschliessen(melden)
        if abschluss is None:
            # Derselbe Dialog zeigt ab jetzt den tatsächlichen ZIP-Fortschritt.
            while steuerung.thread.is_alive():
                if sichtbar:
                    sichtbar = anzeige.aktualisieren(steuerung.status)
                steuerung.thread.join(timeout=.075)
            if sichtbar:
                sichtbar = anzeige.aktualisieren(steuerung.status)
            hinweis = steuerung.status.fehler
            if not hinweis and not sichtbar:
                hinweis = 'Die Sicherung ist abgeschlossen. Die Fortschrittsanzeige konnte nicht geöffnet werden.'
            elif not hinweis and steuerung.status.ergebnis[1]:
                hinweis = 'Die neue Sicherung ist vollständig. Einige alte Sicherungen konnten nicht gelöscht werden.'
        elif sichtbar:
            anzeige.aktivitaet(abschluss, fertig=True, fehler=bool(hinweis))
    except Exception:
        # Bei einer fehlgeschlagenen Vorprüfung sofort Platz für den OK-Hinweis machen.
        if sichtbar:
            anzeige.aktivitaet('', fertig=True, fehler=True)
        raise
    finally:
        if steuerung.thread is not None and steuerung.thread.is_alive():
            steuerung.thread.join()
        if anzeige is not None:
            anzeige.schliessen()
    # Den OK-Hinweis erst nach dem Schließen des Vordergrundfensters zeigen.
    if hinweis:
        native_fehler_anzeigen(hinweis)

def sicherungswerte(ansicht):
    # Änderung: Noch nicht gespeicherte Auswahl wird für „Jetzt sichern“ unmittelbar verwendet.
    # Änderung: Dieselbe Pfadwahl für Sofortsicherung und INI verwenden.
    ordner = ansicht.backup_ordner.value or ''
    if ordner.strip():
        pfad = Path(ordner).expanduser()
        if ansicht.backup_relativ.value:
            ordner = arbeitsordner_relativ(pfad)
        elif not pfad.anchor:
            ordner = str(pfad.resolve())
    return dict(ordner=ordner, mindestanzahl=ansicht.backup_minimum.value, automatisch=ansicht.backup_automatisch.value,
                aufraeumen=ansicht.backup_aufraeumen.value, wochen=ansicht.backup_wochen.value)


def sicherungskonfiguration_ergaenzen(ansicht, config):
    # Änderung: Unveränderte Einstellungsaufrufe ohne Backup-Bereich weiterhin unterstützen.
    if not hasattr(ansicht, 'backup_ordner'):
        return
    werte = sicherungswerte(ansicht)
    config['Sicherung'] = dict(Ordner=werte['ordner'], BeiProgrammende='ja' if werte['automatisch'] else 'nein',
                              Aufraeumen='ja' if werte['aufraeumen'] else 'nein',
                              Mindestanzahl=str(int(werte['mindestanzahl'])),
                              AufbewahrungWochen=str(int(werte['wochen'])))


def sicherungskonfiguration_pruefen(ansicht):
    # Änderung: Vor dem bisherigen Speichern validieren; Fehler lassen alle INIs unverändert.
    if not hasattr(ansicht, 'backup_ordner'):
        return True
    try:
        einstellungen_pruefen(sicherungswerte(ansicht), ansicht.ini_arbeitsordner.text or '.')
        return True
    except ValueError as fehler:
        ui.notify(str(fehler), type='negative')
        return False
    except (TypeError, OverflowError):
        ui.notify('Bitte Sicherungsordner und Aufbewahrung (1 bis 520 ganze Wochen) prüfen.', type='negative')
        return False


def sicherungseinstellungen_aufbauen(ansicht, ziel):
    # Änderung: Sicherung ist im bisherigen Einstellungsdialog verwaltbar und über Speichern persistent.
    try:
        werte = einstellungen_lesen(ansicht.anwendung.ini)
    except ValueError as fehler:
        ui.notify(str(fehler), type='negative')
        werte = dict(ordner='', automatisch=False, aufraeumen=False, wochen=12, mindestanzahl=0)
    with ziel:
        ui.label('Datensicherung').classes('ana-settings-section')
        with ui.column().classes('w-full ana-backup-settings'):
            # Änderung: Umfang und Abstand der automatischen ZIPs sichtbar machen.
            ui.label('Gesichert werden die von ANA verwalteten Unterordner und die Programmeinstellungen. Lose Dateien im Arbeitsordner bleiben ausgeschlossen.').classes('ana-settings-note')
            ansicht.backup_ordner = ui.input('Sicherungsordner', value=werte['ordner']).classes('w-full')
            # Änderung: Beim Umschalten bleibt das Ziel gleich, auch bei anderer Platte.
            def pfad_anzeigen():
                pfad = ansicht.backup_ordner.value
                if not pfad or not pfad.strip():
                    return
                if ansicht.backup_relativ.value:
                    pfad = arbeitsordner_relativ(pfad)
                    if Path(pfad).is_absolute():
                        ansicht.backup_relativ.set_value(False)
                        ui.notify('Auf einem anderen Laufwerk wird der absolute Pfad verwendet.')
                else:
                    pfad = str(Path(pfad).resolve())
                ansicht.backup_ordner.set_value(pfad)

            async def auswaehlen():
                auswahl = await app.native.main_window.create_file_dialog(webview.FOLDER_DIALOG)
                if auswahl:
                    ansicht.backup_ordner.set_value(str(auswahl[0]))
                    pfad_anzeigen()
            ui.button('Sicherungsordner auswählen', icon='folder', on_click=auswaehlen).classes('ana-secondary-button')
            # Änderung: Die Pfadoption direkt unter der Ordnerauswahl zuerst anzeigen.
            relativ = bool(werte['ordner']) and not Path(werte['ordner']).is_absolute()
            ansicht.backup_relativ = ui.checkbox('Pfad relativ zum Programmordner speichern', value=relativ, on_change=pfad_anzeigen)
            ansicht.backup_automatisch = ui.checkbox('Beim Beenden sichern, wenn seit 7 Tagen keine Vollsicherung vorliegt', value=werte['automatisch'])
            ansicht.backup_aufraeumen = ui.checkbox('Alte Vollsicherungen nach erfolgreicher Sicherung aufräumen', value=werte['aufraeumen'])
            # Änderung: Wochen nur bei aktiviertem Aufräumen zeigen; gewählten Wert erhalten.
            with ui.column().classes('w-full ana-backup-retention').bind_visibility_from(ansicht.backup_aufraeumen, 'value'):
                ansicht.backup_wochen = ui.number('Aufbewahrung in Wochen', value=werte['wochen'], min=1, max=520, step=1, precision=0).classes('w-full')
                # Änderung: Mindestanzahl hat Vorrang vor der Wochenfrist.
                ansicht.backup_minimum = ui.number('Mindestanzahl der Sicherungen', value=werte['mindestanzahl'], min=0, step=1).classes('w-full')
                ui.label('Die neuesten Sicherungen bleiben bis zur Mindestanzahl auch nach Ablauf der Frist erhalten.').classes('ana-settings-note')
            ui.label('Aufräumen betrifft nur eigene ZIP-Vollsicherungen im gewählten Zielordner. Ein Sicherungsziel innerhalb des Arbeitsordners wird nicht mitgesichert.').classes('ana-settings-note')
            ui.button('Jetzt sichern', icon='backup', on_click=lambda: ansicht.anwendung.vollsicherung.manuell(sicherungswerte(ansicht)))
