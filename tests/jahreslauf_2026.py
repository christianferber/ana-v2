"""Lokaler Jahreslauf 2026 mit Zählerupload und beiden vollständigen Word-Stapeln."""
import csv
import json
import shutil
import time

from pathlib import Path
from zipfile import ZipFile

from pypdf import PdfReader

from anwendung.datenhaltung import datei_oeffnen
from anwendung.einstellungen import ini_datei_lesen


# Fiktive Prüfparameter, keine Vorgaben für die produktive Abrechnung.
SATZ = 2.5
BESCHLUSS = '15.03.2027'
STICHTAG = '20261231-zaehler'


def importdatei(kopie):
    # Beide Schreibweisen akzeptieren, aber nie zwischen zwei Quellen raten.
    dateien = [kopie / 'Vorlagen' / f'Verbrauch_2026{zeichen}anon.csv' for zeichen in ('-', '_')]
    gefunden = [p for p in dateien if p.is_file()]
    assert len(gefunden) == 1
    return gefunden[0]


def vorbereiten(kopie):
    # Nur die isolierte Kopie ergänzen. Keine vorhandenen Ausgaben als Ergebnis zählen.
    assert kopie.resolve().is_relative_to(Path(__file__).resolve().parents[1] / '.lokal')
    vorlagen = kopie / 'Vorlagen'
    assert (vorlagen / 'Vorlage-Abrechnung-2026.docx').is_file()
    assert not (kopie / 'Abrechnungen/Abrechnung-2026').exists()
    assert not (kopie / 'Rückvergütungen/Rückvergütung-2026').exists()
    ziel = vorlagen / 'Vorlage-Rückvergütung-2026.docx'
    if not ziel.exists():
        shutil.copyfile(vorlagen / 'Vorlage-Rückvergütung-2024.docx', ziel)
        print('Nur Testkopie: Rückvergütung mit Ersatzvorlage 2024.', flush=True)


def tabelle(datei):
    # Keine doppelten Schlüssel beim Vergleich übergehen.
    zeilen = datei_oeffnen(datei)
    ergebnis = {int(z['Ident']): z for z in zeilen}
    assert len(ergebnis) == len(zeilen) > 0
    return ergebnis


def staende(kopie, vorher):
    # Unabhängig vom ANA-Parser direkt aus dem Export lesen.
    zeilen = importdatei(kopie).read_bytes().decode('iso-8859-1').splitlines()
    assert any(z.startswith('Tag bis;2026-12-31') for z in zeilen[:6])
    werte = {}
    for zeile in csv.DictReader(zeilen[6:], delimiter=';'):
        if not zeile['0'].isdigit() or int(zeile['0']) not in vorher:
            continue
        ident = int(zeile['0'])
        assert ident not in werte and zeile['TAG BIS'] in ('2026-12-31', '2027-01-01')
        werte[ident] = int(zeile['Zaehlerstand BIS(kWh)'])
    assert werte.keys() == vorher.keys()
    return werte


def pruefe_betraege(kopie, rechnung, vorher, ende):
    # Die zentralen Beträge unabhängig von berechnungen.py nachrechnen.
    db = kopie / 'Datenbank'
    kunden = tabelle(db / 'db_abnehmer.csv')
    abschlag = tabelle(db / 'db_abschlag.csv')
    preise = ini_datei_lesen(kopie / 'ana-betreiber.ini')['Betreiber']
    assert kunden.keys() == abschlag.keys() == rechnung.keys() == ende.keys()
    for ident, zeile in rechnung.items():
        verbrauch = ende[ident] - int(vorher[ident]['20251231-zaehler'])
        minimum = int(kunden[ident]['Mindest-Vertragsleistung-2026'])
        kosten = round(max(verbrauch, minimum) * float(preise['Waermepreis']) / 100, 2)
        saldo = round(kosten - 4 * float(abschlag[ident]['Abschlag-2026'].replace(',', '.')), 2)
        if verbrauch <= minimum and abs(saldo) < 0.03:
            saldo = 0
        assert zeile['Abrechnungsjahr'] == '2026' and zeile['MwSt-Satz'] == '19'
        assert int(zeile['verbrauchte kWh']) == verbrauch
        assert float(zeile['Kosten Wärme']) == kosten
        assert float(zeile['Jahresabrechnung']) == saldo
        assert float(zeile['Grundgebühr bez']) == float(preise['Grundgebuehr']) * 12
        assert float(abschlag[ident]['Abschlag-2027']) == float(zeile['neuer Abschlag'])
        assert 'Mindest-Vertragsleistung-2027' in kunden[ident]


def dokumente(ordner, zeilen, export_starten, warten):
    # Für jede Ident müssen Word und PDF neu entstehen und lesbar sein.
    namen = {f"{ordner.name}-{z['Ident']}-{z['Name']}-{z['Vorname']}".replace(' ', '-')
             for z in zeilen.values()}
    export_starten('Word/PDF erstellen')
    warten("document.getElementById(window.anaExportButtonId)?.disabled", 60)
    warten("document.getElementById(window.anaExportButtonId)?.disabled===false", 420)
    warten("document.getElementById(window.anaExportButtonId).textContent.includes('100 %')")
    for teil, endung in [('word', '.docx'), ('pdf', '.pdf')]:
        dateien = list((ordner / teil).glob('*' + endung))
        assert {p.stem for p in dateien} == namen
        for datei in dateien:
            if teil == 'word':
                with ZipFile(datei) as doc:
                    assert doc.testzip() is None and doc.read('word/document.xml')
            else:
                pdf = PdfReader(datei)
                assert len(pdf.pages) and pdf.pages[0].extract_text().strip()
    print(ordner.name, len(namen), 'Word-/PDF-Paare geprüft.', flush=True)


def pruefen(kopie, js, cdp, warten, knopf, auswahl, eingabe, export_starten):
    # Alle drei Ansichten nacheinander in derselben ANA-Instanz bedienen.
    def tab(name):
        feld = ("Array.from(document.querySelectorAll('.ana-nav .q-tab')).find(e=>"
                "e.querySelector('.q-tab__label')?.textContent.trim()===" + json.dumps(name) + ")")
        warten('Boolean(' + feld + ')')
        js(feld + '.click()')
        warten(feld + ".getAttribute('aria-selected')==='true'")
        time.sleep(0.7)
        print('Ansicht', name, flush=True)

    def speichern():
        knopf('Speichern')
        dialog = "Array.from(document.querySelectorAll('.q-dialog')).find(e=>e.getClientRects().length && e.textContent.includes('wirklich speichern'))"
        warten('Boolean(' + dialog + ')')
        knopf('Ja', '(' + dialog + ')')
        for _ in range(120):
            frage = "Array.from(document.querySelectorAll('.q-dialog')).find(e=>e.getClientRects().length && e.textContent.includes('Mindestabnahme auch im folgenden Jahr aussetzen'))"
            if js('Boolean(' + frage + ')'):
                knopf('Nein', '(' + frage + ')')
            elif js("!document.querySelector('.q-dialog') && Array.from(document.querySelectorAll('button')).some(e=>e.getClientRects().length && e.textContent.includes('Word/PDF erstellen') && !e.disabled)"):
                return
            time.sleep(.25)
        raise TimeoutError('Speichern')

    db = kopie / 'Datenbank/db_zaehler.csv'
    vorher = tabelle(db)
    assert all(STICHTAG not in z for z in vorher.values())
    ende = staende(kopie, vorher)
    tab('Zähler')
    # Die lokale Datei über das tatsächliche Dateifeld hochladen.
    feld = "Array.from(document.querySelectorAll('.q-uploader')).find(e=>e.getClientRects().length).querySelector('input[type=file]')"
    objekt = cdp('Runtime.evaluate', {'expression': feld})['result']['objectId']
    cdp('DOM.setFileInputFiles', {'objectId': objekt, 'files': [str(importdatei(kopie))]})
    warten("Boolean(document.querySelector('[col-id=\"20261231-zaehler\"]'))", 40)
    knopf('Daten überprüfen')
    knopf('Speichern')
    nachher = tabelle(db)
    assert vorher.keys() == nachher.keys()
    for ident, alt in vorher.items():
        assert int(nachher[ident][STICHTAG]) == ende[ident]
        assert nachher[ident]['20251231-zaehler'] == alt['20251231-zaehler']
    print('Import aller Jahresendstände bestanden.', flush=True)
    tab('Abrechnungen')
    auswahl('Abrechnungsjahr', '2026')
    auswahl('Mehrwertsteuer in %', '19')
    knopf('Berechnen')
    speichern()
    ordner = kopie / 'Abrechnungen/Abrechnung-2026'
    rechnung = tabelle(ordner / 'Abrechnung-2026.csv')
    pruefe_betraege(kopie, rechnung, vorher, ende)
    dokumente(ordner, rechnung, export_starten, warten)
    tab('Rückvergütung')
    auswahl('Jahr der Rückvergütung', '2026')
    eingabe('Rückergütung in %', SATZ)
    eingabe('Datum Beschluss', BESCHLUSS)
    knopf('Berechnen')
    speichern()
    ordner = kopie / 'Rückvergütungen/Rückvergütung-2026'
    rueck = tabelle(ordner / 'Rückvergütung-2026.csv')
    assert rechnung.keys() == rueck.keys()
    for ident, z in rueck.items():
        basis = rechnung[ident]
        umsatz = round(float(basis['Grundgebühr bez']) + float(basis['Kosten Wärme']), 2)
        assert float(z['Gesamtumsatz']) == umsatz and z['Datum Beschluss'] == BESCHLUSS
        assert float(z['Rückvergütungssatz']) == SATZ
        assert float(z['Rückvergütung']) == round(umsatz / 100 * SATZ, 2)
    dokumente(ordner, rueck, export_starten, warten)
