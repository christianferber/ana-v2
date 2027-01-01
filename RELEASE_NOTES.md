# ANA Release Notes

<!-- Änderung 2.06.00: Nur Versionen 2.xx aufführen und Zwischenstände knapp zusammenfassen. -->
<!-- Änderung 2.06.00: Technische Dokumentation wird gemäß Freigabeprozess 7 separat geführt. -->

<!-- Änderung 2.06.01: Geprüften Quellstand bereitstellen; sichtbare Version bleibt 2.06. -->
<!-- Änderung 2.06.02: Verbesserungen an Statistik, Einstellungen und Rechnungsprüfung gebündelt. -->
## Version 2.11 – 01.01.2027

- Beim Beenden zeigt ANA die laufende Sicherungsprüfung und gegebenenfalls den Fortschritt der Sicherung an. Der Dialog schließt automatisch.
- Ein verspätetes Stoppsignal konnte beim Schließen unter Windows eine Fehlermeldung auslösen. ANA behandelt dieses Signal jetzt bereits während der letzten Aufräumarbeiten.

## Version 2.10 – 01.01.2027

### Neuerungen

- Das Windows-Paket enthält jetzt das Benutzerhandbuch und die technische Dokumentation als Word-Dateien direkt neben ANA.exe.

### Fehlerbehebungen

- Die PDF-Erstellung für Abrechnungen und Rückvergütungen startet Word getrennt von ANA. Das hilft bei Startproblemen von Word und bei relativen Arbeitsordnern.
- Beim Schließen von ANA unterbricht ein verspätetes Stoppsignal die letzten Konsolenausgaben nicht mehr.

- Fehlt beim Beenden der Sicherungsordner, zeigt ANA den Pfad an und beendet sich nach „OK“ ohne Sicherung. Der Ordner wird dabei nicht neu angelegt.

- Nach erfolgreicher Prüfung der importierten Zählerstände ist „Speichern“ wieder aktiv.

## Version 2.09 – 31.12.2026

- Die Windows-Anwendung trägt jetzt die digitale Signatur „ANA Software“. Da das Zertifikat selbstsigniert ist, kann Windows beim ersten Start weiterhin warnen.

- Beim Schließen von ANA erscheint keine Fehlermeldung mehr, wenn das Fenster nach dem Beenden der Anwendung noch ein Stoppsignal sendet.

## Version 2.08 – 31.12.2026

- Im Druckmanagement können Sie alle gefundenen Dateien auf einmal auswählen oder abwählen. „Abbrechen“ beendet auch eine Druckpause sofort. Bereits gestartete Druckaufträge bleiben bestehen.
- ANA startet die Druckübergabe getrennt von der Oberfläche, um Windows-Startfehler beim Drucken zu vermeiden. Schlägt eine Übergabe fehl, sehen Sie den Fehler beim Dateinamen.

- ANA wartet beim Abschließen der Datenbanksicherung kurz auf gesperrte Ordner. Bleibt der Zugriff beim Start blockiert, erhalten Sie einen Hinweis zur Behebung.

- Beim Drucken zeigt ANA den Dateinamen, die Dokumentnummer und den Fortschritt der Übergabe an Windows. In Druckpausen sehen Sie, welche Datei als Nächstes folgt.
- Die Ordnerauswahl im Druckmanagement öffnet sich im Ordner „Downloads“ des ANA-Arbeitsordners, sofern er vorhanden ist.

- Unter „Tools → Druckmanagement“ können Sie die Dateien eines Ordners einzeln abwählen, einen Windows-Drucker auswählen und die Pause zwischen Aufträgen einstellen. Voreingestellt sind 10 Sekunden. Unterordner bleiben unberücksichtigt.
- ANA erstellt beim Beenden nur dann automatisch eine ZIP-Sicherung, wenn im Sicherungsziel keine Sicherung desselben Arbeitsordners aus den letzten sieben Tagen liegt. „Jetzt sichern“ ist jederzeit möglich.
- Die ZIP-Datei enthält nur die von ANA verwalteten Unterordner und die Programmeinstellungen. Bitte sichern Sie eigene Ordner und lose Dateien im Arbeitsordner separat.

## Version 2.07 – 26.12.2026

- Neu: Im Word-Ordner liegt zusätzlich `_gesamt.docx` mit allen Serienbriefen in der Reihenfolge der Mitgliederliste. Jeder Brief beginnt auf einer neuen Seite.
- Verbesserung: Die Schaltfläche „Serienbrief“ zeigt den Fortschritt als Balken und Prozentwert an.

<!-- Änderung 26.12.2026: Arbeitsordner, Sicherungen und Bedienung. -->
- Verbesserung: Wenn der Arbeitsordner fehlt oder unvollständig ist, führt ANA beim Start direkt zur Ordnerwahl. Erst nach der Auswahl ergänzt ANA fehlende Verzeichnisse.
- Verbesserung: Liegt ANA im Arbeitsordner oder in einem seiner Unterordner, bleibt die Zuordnung beim gemeinsamen Verschieben erhalten. Auch für die Datensicherung lässt sich ein relativer Pfad zum Programmordner wählen.
- Verbesserung: Beim Aufräumen bleiben mindestens so viele der neuesten Vollsicherungen erhalten wie eingestellt, auch über die Wochenfrist hinaus. Bei 0 gilt allein die Wochenfrist.
- Bugfix: „Buchungsvorlagen“ steht mit dem Symbol in einer Zeile. Mitglieder lassen sich über „Eintrag editieren“ ändern. Direkte Eingaben in Tabellenzellen sind gesperrt.

## Version 2.06 – 14.11.2026

<!-- Änderung 17.11.2026: Statistiknavigation an Tools angeglichen. -->
- Verbesserung: Die Statistik beginnt wie die Tools-Seite direkt mit Symbolreitern für „Allgemein“ und „Verbraucherspezifisch“.
- Verbesserung: Die Einstellungen sind in vier Reiter für Betreiber und Preise, Arbeitsordner, Datensicherung und Darstellung gegliedert.

<!-- Änderung: Datumsanzeige, feste Sortierung, Aktivsymbole und relative Arbeitsordner. -->
- Verbesserung: Die Rechnungsprüfung zeigt das vollständige Datum als TT.MM.JJJJ in einer Zeile und die neuesten Buchungen zuerst. Die Spalte „Aktiv“ kennzeichnet aktive Buchungen mit grünem Haken, inaktive mit rotem Kreuz.
- Verbesserung: Arbeitsordner werden relativ zum Programmordner gespeichert, soweit möglich. Bei anderen Laufwerken bleibt der absolute Pfad erhalten. Eine unveränderte Ordnerauswahl erfordert keinen Neustart; Abbrechen behält den bisherigen Pfad.

<!-- Änderung 16.11.2026: Prüfung vereinheitlicht, Fortschritt und Tabelle verdichtet. -->
- Verbesserung: Die Rechnungsprüfung enthält jetzt alle Umsatzaktionen. Die separate Umsatzverwaltung entfällt; die Spalte „Aktiv“ zeigt den Zustand jeder zugeordneten Buchung.
- Verbesserung: Der Prüffortschritt zählt die bearbeiteten Objekte durchgehend ohne Rücksprünge zwischen den Phasen. Das vorbereitende Einlesen erhält eine Aktivitätsanzeige.
- Verbesserung: Kompaktere Prüftabelle mit kleinerer Schrift. Lange Hinweise und Beschreibungen belegen höchstens zwei Zeilen; der vollständige Text erscheint beim Darüberfahren. Bedienhinweise lassen sich aufklappen.

<!-- Änderung 16.11.2026: Zweckanzeige und anklickbare Rechnungsübersicht ergänzt. -->
- Verbesserung: Die Zweckanzeige im Buchungsmanagement enthält keine Verweise auf Secure, Secure Go, Secure Go Plus oder gängige TAN-Verfahren mehr.
- Feature: Die Rechnungsprüfung zeigt drei farbige Filterbuttons mit Symbol und Anzahl: „OK“, „Betrag prüfen“ und „Fehlerhaft“. Ein Klick zeigt die Gruppe, ein erneuter Klick wieder alle Ergebnisse. Nicht prüfbare Beträge zählen zu „Betrag prüfen“.
<!-- Änderung 16.11.2026: Gesamtstatus ergänzt und Dropdown durch direkte Filterbuttons ersetzt. -->
- Verbesserung: Ein grüner Haken zeigt an, dass keine fehlerhaften Rechnungen vorliegen. Sobald mindestens eine Rechnung fehlerhaft ist, erscheint ein rotes Fehlersymbol. Die Filterauswahl erfolgt direkt über die Buttons.

<!-- Änderung nach 2.06.00: Neue Tools und einzeilige Navigation im aktuellen Quellstand. -->
- Feature: Tools mit den Unterbereichen PDF-Zusammenführung und Buchungsmanagement. PDF-Kontoauszüge lokal einlesen, Buchungen nach Betreff ausblenden oder reaktivieren und fehlende bzw. fehlerhaft benannte Rechnungen erkennen.
<!-- Änderung nach 2.06.00: Ergänzte Rechnungsbetragsprüfung mit lokaler Texterkennung. -->
- Verbesserung: Rechnungsendbeträge werden mit den Buchungen verglichen, bei gescannten Rechnungen mit lokaler Windows-Texterkennung. Abweichende und nicht eindeutig lesbare Beträge werden zur Prüfung angezeigt.
<!-- Änderung nach 2.06.00: Gelockerte Dateinamen und sichtbarer Prüffortschritt gemäß ergänzter Vorgabe. -->
- Verbesserung: Rechnungsdateinamen dürfen statt eines Empfängers auch einen Zweck enthalten. Rechnungsnummer, „vom“ und Rechnungsdatum sind optional. Die Prüfung zeigt ihren Fortschritt an.
<!-- Änderung nach 2.06.00: Ausschlüsse in eigener CSV-Datenbank ablegen. -->
- Verbesserung: Ausgeblendete Buchungen werden in einer eigenen CSV-Datei im Datenbankverzeichnis gespeichert. Die bisherige Auswahl wird automatisch übernommen.
<!-- Änderung nach 2.06.00: Empfänger/Zweck anzeigen und passende Buchungen automatisch ausblenden. -->
- Verbesserung: Empfänger und Zweck werden aus den Buchungsdetails ermittelt und angezeigt. Ausblenden erfasst sofort und bei späteren Importen auch Buchungen mit demselben Empfänger und Zweck. Bestehende Ausschlüsse bleiben erhalten.
<!-- Änderung nach 2.06.00: Getrennte Status, reine Anzeigefilter und feste Tabellenüberschriften. -->
- Verbesserung: Rechnungszuordnung und Betrag erhalten getrennte Prüfstatus. Erfolgreiche Ergebnisse lassen sich gezielt ausblenden. Tagesnummern berücksichtigen ausgeblendete Buchungen; die doppelte Betreff-Spalte entfällt.
- Verbesserung: Tabellenüberschriften bleiben beim Scrollen sichtbar.
<!-- Änderung nach 2.06.01: Buchungs-IDs nach Ausblenden und Aktivieren in beiden Ansichten aktualisieren. -->
- Verbesserung: Buchungs-IDs werden nach Ausblenden und Reaktivieren in Umsatzverwaltung und Rechnungsprüfung sofort neu berechnet. Ist nur noch eine Tagesbuchung aktiv, entfällt ihr Nummernanhang.
<!-- Änderung: Maßgeblichen Tag für die Rechnungsbewertung ausdrücklich festhalten. -->
- Hinweis: Für Buchungs-ID und Rechnungszuordnung gilt der Buchungstag des Kontoauszugs, auch bei abweichender Wertstellung.
- Verbesserung: Alle Einträge der Seitennavigation bleiben einzeilig.
<!-- Änderung nach 2.06.00: Fehlende Datenordner anhand des INI-Arbeitsordners ergänzen. -->
- Bugfix: Fehlende Datenordner werden im eingestellten Arbeitsordner angelegt. Bei leerem INI-Pfad wird der Programmordner verwendet.
- Verbesserung: ANA startet automatisch maximiert mit erreichbarem Fenster-X.
- Verbesserung: Kompaktes Windows-Paket mit EXE, Bildern, INI und Release Notes. Die EXE enthält ihre Laufzeitdateien.
- Verbesserung: Kompakte Release Notes nach Versionen 2.xx.

## Version 2.05 – 13.11.2026

- Feature: ZIP-Vollsicherung mit Ordnerwahl, manueller Sicherung, Sicherung beim Beenden und Aufbewahrung in Wochen.
- Verbesserung: Sichtbarer Sicherungsfortschritt und feste Dialoggrößen. Einstellungen übersichtlich in Tabs gegliedert.
- Feature: Verbrauchsübersicht und jährlicher Kostenvergleich mit Verbraucherauswahl, Mindestabnahme und Abweichungen.
- Feature: Fettformatierung in Serienbriefen mit `<bold>Text</bold>`.

## Version 2.04 – 08.–11.11.2026

- Verbesserung: Seitennavigation, kompakte Bedienflächen und Startanzeige mit ANA-Logo.
- Verbesserung: Erweiterte Änderungsprotokolle für Daten und Einstellungen.
- Bugfix: Schutz bestehender Dateien bei Speicher- und Sicherungsfehlern sowie verständliche PDF-Exportfehler.

## Version 2.03 – 06.11.2026

- Verbesserung: Wartung von Jahresabrechnung, Stammdaten, Einstellungen und Werkzeugen.

## Version 2.02 – 06.11.2026

- Verbesserung: Wartung der Rückvergütung.

## Version 2.01 – 06.11.2026

- Verbesserung: Stabilere PDF-Stapelerstellung für Rückvergütungen und Bereinigung der gestarteten Word-Sitzung bei Fehlern.

## Version 2.00 – 05.11.2026

- Bugfix: Korrigierte Buchungs-CSV für Rückvergütungen bei „von Netto“ und Zwischenablesung.
