# Änderung für v2: In anwendung/ eingeordnet; Modul- und Dateipfade angepasst.
"""Änderung für v2: Arbeitsordnerpfade ohne Abhängigkeit von der Oberfläche bilden."""

import configparser
import os
from pathlib import Path


def arbeitsordner_relativ(pfad, basis=None):
    # Änderung: Relative Arbeitsordner beziehen sich auf den beim Start gesetzten Programmordner.
    if not pfad:
        return ''
    basis = Path(basis or Path.cwd()).resolve()
    ziel = Path(pfad)
    ziel = (ziel if ziel.is_absolute() else basis / ziel).resolve()
    try:
        return os.path.relpath(ziel, basis)
    except ValueError:
        # Änderung: Andere Laufwerke/UNC-Freigaben sind nicht relativ erreichbar.
        return str(ziel)


def arbeitsordner_pruefen(ini):
    # Änderung: Vor der Startanzeige nur eine vollständige Struktur akzeptieren.
    config = ini_datei_lesen(ini) if Path(ini).is_file() else configparser.ConfigParser()
    pfad = config.get('Anwendung', 'Arbeitsordner', fallback='')
    if config.has_option('Anwendung', 'Arbeitsordner') and all(
            Path(p).is_dir() for p in pfade_erstellen(pfad).values()):
        return True

    # Änderung: Beim Abbruch weder Ordner noch INI anlegen.
    from tkinter import Tk, filedialog, messagebox
    fenster = Tk()
    fenster.withdraw()
    try:
        messagebox.showwarning('ANA', 'Das Arbeitsverzeichnis wurde nicht erkannt. Bitte wählen Sie das Arbeitsverzeichnis aus.', parent=fenster)
        while True:
            auswahl = filedialog.askdirectory(parent=fenster, title='ANA – Arbeitsverzeichnis auswählen', mustexist=True)
            if not auswahl:
                return False
            try:
                datenstruktur_anlegen(auswahl)
                if not config.has_section('Anwendung'):
                    config.add_section('Anwendung')
                werte = config['Anwendung']
                werte.setdefault('FarbeSpezial', 'dark')
                werte.setdefault('FarbeTabelleEdit', '#E3E7F1')
                werte.setdefault('TabellenZeilenProSeite', '12')
                werte['Arbeitsordner'] = arbeitsordner_relativ(auswahl)
                ini_datei_schreiben(ini, config)
                return True
            except (OSError, ValueError) as fehler:
                messagebox.showerror('ANA', str(fehler), parent=fenster)
    finally:
        fenster.destroy()


def datenstruktur_anlegen(ziel):
    # Änderung: Bestehende Pfaddefinitionen wiederverwenden, vorhandene Verzeichnisse überspringen.
    for name, pfad in pfade_erstellen(str(ziel)).items():
        if name == 'arbeitsordner':
            continue
        ordner = Path(pfad)
        if not ordner.is_dir():
            ordner.mkdir(parents=True, exist_ok=True)


def ini_datei_lesen(datei):
    # Änderung für v2: Bisherigen UTF-8-Lesezugriff zentral bereitstellen.
    config = configparser.ConfigParser()
    with open(datei, 'r', encoding='utf-8') as f:
        config.read_file(f)
    return config


def ini_datei_schreiben(datei, config):
    # Änderung für v2: ConfigParser und bisherige Schreibparameter beibehalten.
    with open(datei, 'w', encoding='utf-8') as configfile:
        config.write(configfile)


def pfade_erstellen(arbeitsordner):
    # Änderung für v2: Bisherige Pfadbildung aus pfade_setzen übernehmen.
    # Absichtlich keine Normalisierung: Auch relative Pfade bleiben wie bisher.
    if arbeitsordner == "":
        arbeitsordner = "."
    ordner_abrechnungen = str(arbeitsordner) + "\\Abrechnungen"
    ordner_rueckv = str(arbeitsordner) + "\\Rückvergütungen"
    ordner_logs = str(arbeitsordner) + "\\Logs"
    ordner_datenbank = str(arbeitsordner) + "\\Datenbank"
    ordner_sicherungen = str(arbeitsordner) + "\\Sicherungen"
    ordner_downloads = str(arbeitsordner) + "\\Downloads"
    ordner_vorlagen = str(arbeitsordner) + "\\Vorlagen"

    # Änderung für v2: Werte zurückgeben, statt globale Variablen zu verändern.
    return {
        'arbeitsordner': arbeitsordner,
        'ordner_abrechnungen': ordner_abrechnungen,
        'ordner_rueckv': ordner_rueckv,
        'ordner_logs': ordner_logs,
        'ordner_datenbank': ordner_datenbank,
        'ordner_sicherungen': ordner_sicherungen,
        'ordner_downloads': ordner_downloads,
        'ordner_vorlagen': ordner_vorlagen,
    }
