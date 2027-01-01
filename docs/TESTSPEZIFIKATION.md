# Praxistest für den Jahreslauf 2026

Vor der Freigabe zusätzlich zu den bisherigen Referenztests auf Windows mit
installiertem Microsoft Word ausführen. Eine laufende ANA-Instanz vorher schließen.
Im Projektverzeichnis in PowerShell starten.

```powershell
& 'C:\Users\christi\AppData\Local\Programs\Python\Python313\python.exe' -m tests.oberflaeche_pruefen --jahr2026
```

## Ausgangsdaten

Die lokalen Beispieldaten unter `../_Vorlagen/ana Beispieldaten` müssen
die Stände zum 31.12.2025 enthalten. Jahresendstände und Ergebnisordner für
2026 dürfen noch nicht vorhanden sein. Unter `Vorlagen` werden benötigt

- `Verbrauch_2026_anon.csv` im unveränderten Exportformat
- `Vorlage-Abrechnung-2026.docx`
- `Vorlage-Rückvergütung-2026.docx` oder ersatzweise `Vorlage-Rückvergütung-2024.docx`

Der Test arbeitet in einer eigenen Kopie unter `.lokal`. Nur dort darf die
2024er Vorlage bei fehlender 2026er Vorlage unter dem neuen Namen verwendet
werden. Sie dient ausschließlich der technischen Prüfung des Exports.

## Ablauf und Abnahmekriterien

1. In „Zähler“ die CSV hochladen, Daten überprüfen und speichern. Für alle
   73 Anschlüsse müssen die Werte zum 31.12.2026 mit der Spalte
   `Zaehlerstand BIS(kWh)` übereinstimmen. Jede erwartete Kennung muss
   genau einmal vorkommen. Die Vorjahresstände müssen unverändert bleiben.
2. Ohne Zwischenablesung für 2026 mit 19 % Mehrwertsteuer berechnen und
   speichern. Eine Nachfrage zur weiteren Aussetzung der Mindestabnahme
   mit „Nein“ beantworten. Je Anschluss Verbrauch, Wärmekosten unter
   Berücksichtigung der Mindestabnahme, Saldo nach vier Abschlägen und
   Jahresgrundgebühr nachrechnen. Die Übernahme des neuen Abschlags und
   das Vorhandensein der Spalte für die Mindestleistung 2027 prüfen.
3. „Word/PDF erstellen“ ausführen und den vollständigen Stapel prüfen.
4. Für 2026 mit 2,5 % und Beschlussdatum 15.03.2027 die Rückvergütung
   berechnen und speichern. Alle Parameter sind fiktive Testwerte.
   Die Kennungen müssen mit der Abrechnung übereinstimmen. Je Anschluss
   Grundgebühr und Wärmekosten addieren, den Umsatz auf Cent runden und
   daraus die Rückvergütung auf Cent berechnen. Satz und Datum prüfen.
5. Den zweiten Word/PDF-Stapel erstellen. Beide Exporte müssen 100 %
   erreichen und jeweils 73 DOCX und 73 PDF mit den erwarteten Dateinamen
   enthalten. DOCX-Archiv und Dokument-XML prüfen. Aus der ersten Seite
   jeder PDF muss Text lesbar sein. Layout und Wortlaut bleiben Sichtprüfungen.
6. ANA über das Fenster-X schließen, Fehlerprotokoll und Unversehrtheit
   der Originaldaten prüfen. Bei Abweichungen den Lauf als fehlgeschlagen
   dokumentieren und mit einer frischen Kopie wiederholen.
