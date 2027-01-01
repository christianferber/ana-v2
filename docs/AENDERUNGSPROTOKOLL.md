# Technisches Änderungsprotokoll

## Version 2.11.00 – 01.01.2027

- ANA installiert bei Standardbehandlung vor dem Start der Ereignisschleife einen SIGINT-Handler. Nach der Rückgabe der Signalsteuerung durch Uvicorn lässt er das verspätete NiceGUI-Signal bei gestopptem Server folgenlos durchlaufen. Während des Betriebs bleibt der Tastaturabbruch erhalten.
- Der native Abschlussdialog begleitet bereits die Sicherungsprüfung. Ein laufender Balken zeigt Prüfphasen an. Beim Schreiben der ZIP-Datei wechselt er zum gemessenen Fortschritt. Der Dialog schließt vor einem etwaigen OK-Hinweis.

## Version 2.10.00 – 01.01.2027

- Die Windows-Paketierung prüft die DOCX-Archive und die Versionsangabe in der Kopfzeile beider Handbücher und legt sie neben ANA.exe ab.
- Nach erfolgreicher Prüfung des Zählerimports aktiviert die Oberfläche die Schaltfläche zum Speichern.
- Die Testumgebung erkennt PyInstaller als Buildprozess. Der Praxistest wartet bei der Rechnungsprüfung bis zu 420 Sekunden auf die lokale Texterkennung.

- Der Oberflächentest unterstützt mit `--jahr2026` den Zählerimport, die Abrechnung und die Rückvergütung in einer isolierten Datenkopie. `tests/jahreslauf_2026.py` vergleicht die Beträge und prüft beide Dokumentstapel gemäß [Testspezifikation](TESTSPEZIFIKATION.md).

- Für beide PDF-Stapel startet wordprozess.py einen eigenen Prozess mit absoluten Pfaden. Die bisherigen Word-Routinen laufen dort im Hauptthread. Eine unidirektionale Pipe meldet Fortschritt und Abschluss an die Exportsteuerung.
- Nach beendetem NiceGUI-Server ignoriert ANA bei Standard-Signalbehandlung SIGINT für den restlichen Prozessabbau. Damit kann ein verspätetes interrupt_main() die atexit-Funktionen nicht mehr unterbrechen. Colorama bleibt unverändert registriert.

- Beim Beenden prüft ANA den Sicherungspfad vor der Wochenfrist und nochmals im Hintergrundthread. Nur manuelle ZIP-Sicherungen dürfen das Ziel anlegen.

## Version 2.09.00 – 31.12.2026

- Der Windows-Bau signiert ANA.exe nach PyInstaller mit Authenticode und SHA-256. Das Kennwort wird lokal mit Windows-DPAPI entschlüsselt.
- Vor und nach dem Verpacken werden Zertifikatsfingerabdruck, Gültigkeit, CMS-Signatur und Dateihash geprüft. Der Download enthält keine separaten Schlüssel- oder Zertifikatsdateien.

- Der Startwrapper behandelt das späte KeyboardInterrupt-Signal von NiceGUI nur bei bereits gestoppter Anwendung als reguläres Ende.

## Version 2.08.00 – 31.12.2026

- PyInstaller bindet das Stylesheet in die EXE ein. Im Ressourcenordner des Downloads liegen nur Bilder und Symbole.
- Der Strukturvergleich prüft die Fehlerbehandlung der Startsicherung. Der Praxislauf prüft die Druckschaltflächen und die Wochenfrist nach einer manuellen Sicherung.

- 31.12.2026 – Stapeldruck mit ShellExecuteEx und DDEWAIT in einem separaten STA-Prozess pro Serie wegen OLE-Fehler 0x8007057f. Sammelauswahl, Abbruchsignal mit unterbrechbarer Pause und getrennte Zählung übersprungener Dateien ergänzt.

- 31.12.2026 – Beim Umbenennen der Datenbanksicherung werden Windows-Fehler 5, 32 und 33 über insgesamt 4,5 Sekunden siebenmal erneut versucht. Bei anhaltendem Dateifehler endet der Start mit einem Windows-Hinweis.

- Der Fortschrittsbalken zählt bearbeitete Druckaufträge einschließlich fehlgeschlagener Übergaben. Die Statuszeile nennt während der Pause die nächste Datei.
- Das Druckmanagement übergibt den vorhandenen ANA-Downloads-Ordner als Startpfad an den nativen Ordnerdialog. Ohne diesen Ordner bleibt die Standardauswahl erhalten.

- Beim Beenden prüft ANA die letzten sieben Tage anhand von Archivname, Arbeitsordnerkennung und Erstellungszeit. Manuelle ZIPs zählen mit. Datenbankkopien bleiben unverändert.
- Die ZIP-Auswahl verwendet die von `pfade_erstellen` gelieferten Unterordner und die aktive INI.
- Das Druckmanagement liest lokale und verbundene Windows-Drucker aus. Für jede ausgewählte Datei ruft ANA separat `printto` auf. Die Pause beginnt nach Rückkehr des Aufrufs. Die zugeordnete Windows-Anwendung übernimmt den Druck.

## 2.07.00 – 26.12.2026

- Serienbrief mit ButtonFortschritt und NiceGUI-Hintergrundausführung. Der erste Einzelbrief dient als Basis für _gesamt.docx. Weitere formatierte Briefinhalte derselben Vorlage folgen als neue Word-Abschnitte mit Seitenwechsel.

- Die relative Pfadwahl steht als erste Sicherungsoption direkt unter der Ordnerauswahl.

- Python und EXE prüfen vor der Startanzeige die sieben Datenordner. Die native Ordnerwahl und ein bestätigter Wechsel in den Einstellungen ergänzen fehlende Ordner. Relative Pfade verwenden das Startverzeichnis des Programms.
- Die ZIP-Sicherung speichert auf Wunsch relative Ziele. Beim Aufräumen zählt die neue Sicherung zur Mindestanzahl. Ältere Archive zählen nur bei passender Arbeitsordnerkennung. Ohne Mindestanzahl gilt weiterhin die Wochenfrist.
- Die Menübreite beträgt 260 Pixel. Das Mitgliederraster sperrt direkte Eingaben, die Bearbeitungsdialoge bleiben erhalten.

<!-- Änderung: Technische Details aus den Endbenutzer-Release-Notes hierher verschoben. -->

Dieses Protokoll dokumentiert interne Umbauten, technische Fehlerkorrekturen,
Testanpassungen und die Bereitstellung je Version. Die folgenden bisherigen
Einträge wurden vollständig aus den Release Notes übernommen; Prüfaussagen
beschreiben den jeweiligen damaligen Stand. Aktuelle Prüfungen stehen im
[Prüfbericht](TESTBERICHT.md).

Für Endbenutzer bestimmte Features, Verbesserungen und Fehlerkorrekturen stehen
in den [Release Notes](../RELEASE_NOTES.md).

## Quellbuild 2.06.02 – 17.11.2026

Die interne Buildnummer steigt auf 2.06.02. In der Anwendung wird weiterhin
2.06 angezeigt.

- 17.11.2026: Die Statistik verwendet wie Tools eine volle Tabbreite mit Symbolen. Die doppelte Seitenüberschrift und der Abstand vor dem Tabinhalt entfallen. Die Statistikberechnung und die Auswahlabläufe bleiben erhalten.

<!-- Änderung: Datum ungeteilt, Aktivhaken und zusätzliche TAN-Verweise in der Zweckanzeige. -->
Weiterer Folgeauftrag: Eigene Datumszelle mit Mindestbreite und nowrap verhindert
Zeilenumbrüche und Kürzungen. Aktive Buchungen zeigen check statt arrow_upward.
Die reine Zweckanzeige entfernt zusätzlich TAN sowie mobile-/SMS-/chip-/photo-/
push-/smart-/Sm@rt-TAN einschließlich Plus und VR-SecureGo. Schreibweise, Leerzeichen
und Bindestriche werden berücksichtigt. Wörter wie Tankstelle und Standard bleiben
erhalten. Buchungsrohtexte, Ausschlussregeln, Zuordnung und Exporte unverändert.

<!-- Änderung: Anzeigeformat und Arbeitsordnerschreibweise gemäß Folgeauftrag. -->
Weiterer Folgeauftrag: ISO-Buchungsdaten bleiben intern unverändert. Eine eigene
Anzeigespalte zeigt TT.MM.JJJJ. Die Tabellenkopie wird bei jeder Aktualisierung
absteigend nach dem ISO-Datum sortiert, ohne Datum am Ende; manuelle Spaltensortierung
ist deaktiviert. Aktiv: grüner Aufwärtspfeil oder rotes Kreuz mit Tooltip und
Bildschirmlesertext; reine Dateifehler ohne Buchung behalten einen Gedankenstrich.
Arbeitsordner werden in Anzeige, Auswahl und beim Speichern mit os.path.relpath
gegen den beim Programmstart gesetzten Programmordner umgerechnet. Andere Laufwerke
bleiben absolut, leerer Standard bleibt leer. Pfadvergleich für Neustart verwendet
aufgelöste Ziele. Native Ordnerauswahl wird ohne Entfernung von Sonderzeichen
übernommen; Abbrechen verändert nichts. Fach- und Exportlogik unverändert.

<!-- Änderung 16.11.2026: Objektfortschritt, gemeinsamer Prüfeinstieg und kompakte Tabelle. -->
Weiterer Folgeauftrag: Der einzige Oberflächeneinstieg führt zur vollständigen
Rechnungsprüfung. Die separate Umsatzaktion entfällt; dieselbe Prüfung unterstützt
weiter Ausschlüsse, Reaktivierung und Persistenz. „Aktiviert“ zeigt Ja/Nein, bei
Dateifehlern ohne Buchungszuordnung einen Gedankenstrich. Ausschlussregeln bleiben erhalten.
Der Rechnungsprüfer verwendet einen festen Gesamtumfang aus Rechnungsdateien und
Buchungen. Jede Zuordnung beziehungsweise Buchungsprüfung zählt ein Objekt;
übersprungene Objekte werden als bearbeitet berücksichtigt. Phasenwechsel setzen
den Zähler nicht zurück. Der vorausgehende Kontoimport ist eine unbestimmte Vorbereitung.
Die Tabelle verwendet dense, 12-Pixel-Schrift und geringere Zellabstände. Empfänger,
Zweck, Dateiname und Hinweise werden auf zwei Zeilen begrenzt und vollständig als
Tooltip angeboten. Allgemeine Bedienhinweise sind einklappbar. Keine Änderung an
Rechnungszuordnung, Betragsbewertung oder Exportlogik.

<!-- Änderung 16.11.2026: Reine Zweckanzeige und Prüfgruppen ergänzen. -->
Ergänzung 16.11.2026: Secure-/Secure-Go-/Secure-Go-Plus-Verweise werden ohne
Beachtung der Schreibweise aus der Tabellenkopie des Zwecks entfernt. Parser,
Originalbuchungen, Ausschlussregeln und Rechnungsbewertung bleiben unverändert.
Drei Schnellfilter zählen den vollständigen aktiven Prüfbestand unabhängig von
Suchtext und Statusfilter. Rechnung OK mit Betrag ungleich OK umfasst Abweichungen
und nicht prüfbare Beträge; Rechnung ungleich OK umfasst auch Dateizuordnungsfehler.
Ein Klick setzt Suche und Anzeige ausgeblendeter Buchungen zurück und wählt die
Gruppe im Statusfilter. Ausblenden/Reaktivieren berechnet alle Zähler erneut.
Version unverändert; kein neuer Build oder Veröffentlichung.

<!-- Änderung 16.11.2026: Folgeauftrag zu Gesamtstatus, Symbolen und Dropdown umgesetzt. -->
Folgeauftrag: Das Dropdown entfällt. Die Gruppen heißen jetzt „OK“ (grüner Haken),
„Betrag prüfen“ (gelbes Warnsymbol) und „Fehlerhaft“ (rotes Fehlersymbol).
Erneuter Klick auf die aktive Gruppe hebt ihren Filter auf; ein Text zeigt die
aktuelle Auswahl. Der Gesamtstatus zählt dieselben aktiven Rechnungsfehler wie
„Fehlerhaft“, unabhängig von Suche oder Filter. Ohne solche Fehler grüner Haken,
sonst rotes Symbol mit Text. Offene Betragsprüfungen ändern diesen Gesamtstatus nicht.

<!-- Änderung: Buchungstag gegenüber Wertstellung eindeutig benennen und absichern. -->
Die erste Datumsspalte „Bu-Tag“ bleibt maßgeblich für Datum, Tagesnummer und
Rechnungsbewertung. Die zweite Spalte „Wert“ wird dafür nicht verwendet.
Die Parservariablen benennen diese Rollen ausdrücklich. Ein gezielter Test mit
abweichender Wertstellung über den Jahreswechsel und außerhalb des Auszugszeitraums
prüft unveränderte Buchungsdaten und damit dieselbe Rechnungszuordnung.

<!-- Änderung: Sichtbare Buchungs-ID nach Ausschlüssen in beiden Dialogen sofort neu berechnen. -->
Die Umsatzverwaltung zeigte bisher die ursprüngliche ID, während die Rechnungsprüfung
bereits aktive Tagesnummern berechnete. Beide Tabellen verwenden nun dieselbe aktive
ID-Berechnung bei jeder Aktualisierung, auch nach Ausblenden und Reaktivieren.
Bleibt nur eine Tagesbuchung aktiv, entfällt ihr Anhang. Ausgeblendete Buchungen
erhalten bei ihrer Anzeige „—“, weil sie keine aktive Tagesnummer belegen.
Ein unveränderlicher interner Schlüssel bleibt ausschließlich für Auswahl und
Zuordnung erhalten. Rechnungsdateien, Buchungsdaten und gespeicherte Regeln werden
durch die Neunummerierung nicht geändert; reine Anzeigefilter beeinflussen sie nicht.

## Build 2.06.01 – 14.11.2026

<!-- Änderung 2.06.01: Explizit beauftragter Quellbuild ohne EXE; keine neue Fachänderung. -->
Buildnummer von 2.06.00 auf 2.06.01 erhöht; sichtbare Version bleibt 2.06.
Gemäß aktueller AGENTS.md wird bei einem Build keine EXE erstellt. Der Quellbuild
enthält die nachfolgend beschriebenen geprüften Tools- und Oberflächenänderungen.
Bestehende Windows-Auslieferungen bleiben unverändert. Ein zunächst aufgrund der
älteren Vorgaben gestarteter EXE-Bau wurde abgebrochen und vollständig verworfen.

## Arbeitsstand nach 2.06.00 – 14.11.2026

<!-- Änderung: Tools-Unterbereiche und eigenständiges PDF-Buchungsmanagement ergänzen. -->
WerkzeugeOberflaeche.aufbauen bettet den bisherigen, unveränderten PDF-Bereich in
den ersten Tab PDF-Zusammenführung ein. Zweiter Tab Buchungsmanagement mit eigenem
Zustand, nativen Ordnerdialogen und separaten tabellarischen Verwaltungsdialogen.
Seitennavigation: einzeilige Beschriftung und kompaktere Icon-/Textabstände.

buchungsmanagement.py liest das lokal verifizierte textbasierte PDF-Auszugsformat.
Jahr/Auszugsnummer, Zeitraum, Soll/Haben und Anfangs-/Endsaldo werden geprüft;
ein Fehler verhindert ein scheinbar vollständiges Ergebnis. Jahreswechsel werden
aus dem Zeitraum abgeleitet. Bytegleiche Auszugskopien werden nur einmal gelesen;
unterschiedliche Dateien derselben Auszugsnummer/Jahr werden abgelehnt.
Interne Buchungs-IDs folgen unverändert der ursprünglichen Auszugsreihenfolge.
<!-- Änderung: Rechnungsdateinamen gemäß neuer Vorgabe aus den aktiven Tagesbuchungen berechnen. -->
Für die Rechnungsprüfung werden Tagesnummern in Auszugsreihenfolge ohne ausgeblendete
Buchungen berechnet. Bleibt nur eine Buchung eines Tages übrig, entfällt der Anhang;
deren vorheriger nummerierter Dateiname bleibt ebenfalls gültig. Die interne ID
bleibt bei Neuberechnung und Auswahl stabil. Nicht zugeordnete Rechnungen haben
keine auswählbare Buchungs-ID, damit keine fremde Buchung versehentlich ausgeblendet wird.
<!-- Änderung: Gegenpartei und Zweck aus den Buchungsdetails ableiten und zusammengehörige Buchungen erfassen. -->
Empfänger/Auftraggeber ist die erste Detailzeile; weitere Detailzeilen bis zur
nächsten Buchung bzw. zum Seitenabschluss liefern den Zweck. Technische SEPA-Felder
(IBAN, BIC, EREF, MREF, CRED usw.) werden entfernt; ein explizites SVWZ wird bevorzugt.
Der vereinfachte Betreff kombiniert Gegenpartei und Geschäftszweck. Inhaltliche
Nummern, Datumsangaben und Zeiträume im Zweck werden nicht pauschal entfernt.

Neue Ausschlüsse passen bei gleichem Betreff oder vollständigem gleichem Empfänger-
Zweck-Paar, jeweils ohne Groß-/Kleinschreibung und mit einheitlichen Leerzeichen.
Unvollständige Paare erzeugen keine Paarregel. Passende vorhandene Buchungen werden
sofort gemeinsam erfasst; beim späteren Import werden passende Paare ergänzt und
gespeichert. Aktivieren entfernt die verantwortlichen zusammengehörigen Regeln.
Historische Betreff-Regeln aus der Zeit mit reiner Gegenparteianzeige behalten
ihre bisherige Wirkung; sie können ausdrücklich gemeinsam reaktiviert werden.

Rechnungszuordnung erfolgt ausschließlich über Buchungsdatum und Tagesnummer im
Dateinamen. Empfänger oder Zweck müssen vorhanden sein. Rechnungsnummer, „vom“ und
Rechnungsdatum sind gemäß erneuter Ergänzung optional. Vorhandene Datumsangaben
werden geprüft; achtstellige Rechnungsnummern ohne „vom“ werden nicht als ungültiges
Datum verworfen. Rechnungsnummern werden nicht aus mehrteiligen Zwecktexten erraten. b-Zusatzdateien
ersetzen keine Hauptrechnung. Fehlende, mehrfache, falsch benannte, datumsfehlerhafte
und nicht zuordenbare Rechnungen erscheinen als textlich und farblich markierte Fälle.
<!-- Änderung: Zuordnung und Betrag als unabhängige Statuswerte, auch erfolgreiche Zeilen sichtbar. -->
Die vollständige Prüftabelle enthält jetzt auch erfolgreiche Zuordnungen. Eine
vorhandene zugeordnete Hauptrechnung erhält Rechnung=OK/grün; die unabhängige Spalte
Betrag OK enthält OK/grün, Abweichung oder nicht prüfbar. Mehrere zugeordnete Rechnungen
geben keine positive Betragsbestätigung. Die Filter Status OK ausblenden bzw.
Status OK und Betrag OK ausblenden ändern ausschließlich die Anzeige, keine Regeln
oder Dateien. Die doppelte Betreff-Spalte entfällt; Datum, Betrag, Empfänger und Zweck
bleiben erhalten. In der Verwaltung werden leere Rechnungsspalten nicht dargestellt.
<!-- Änderung: Ergänzte Betragsprüfung und lokale Windows-OCR dokumentieren. -->
Nach eindeutiger Zuordnung wird der PDF-Endbetrag centgenau im Absolutwert mit der
Buchung verglichen. Layout-Text, gekennzeichnete Rechnungs-/Zahlbeträge und deutsche
Dezimalbeträge werden ausgewertet; Einzelpreise, Nettowerte und Steuersummen dienen
nicht als Ersatz für den Endbetrag. Mehrdeutige oder unlesbare Beträge bleiben offene
Prüffälle; abweichende Beträge werden nebeneinander angezeigt. XML ohne b gilt als
fehlerhaft. Der tatsächliche Rechnungsempfänger und andere Inhalte werden nicht geprüft.

pdf_texterkennung.py nutzt bei gescannten Rechnungen Windows.Data.Pdf und
Windows.Media.Ocr über einen ausgeblendeten PowerShell-Prozess. Seitenbilder und
erkannte Texte bleiben im Arbeitsspeicher; begrenzter RAM-Cache mit Inhaltsprüfsumme,
Prozesszeitlimit und Fehlerrückmeldung. Keine Cloud, keine zusätzliche Installation.
Voraussetzung: verfügbare lokale Windows-OCR-Sprache. Fehlende OCR wird ausdrücklich
als nicht prüfbarer Betrag angezeigt. Kontoauszüge benötigen weiterhin lesbaren Text
im verifizierten Banklayout. PDFs/XML werden nicht geändert.

<!-- Änderung: Ausschlüsse gemäß ergänzter Vorgabe in eigener CSV-Datenbank speichern. -->
Pfade bleiben in buchungsmanagement.json im aktuellen ANA-Arbeitsordner. Betreff-
Ausschlüsse stehen jetzt im konfigurierten Datenbankverzeichnis in
db_buchungsmanagement.csv: Spalten Betreff, Empfaenger und Zweck mit Semikolon als
Trenner. Neue Dateien verwenden UTF-8 mit BOM, weil die erkannten Zwecke auch Zeichen
außerhalb der alten Windows-Kodierung enthalten. Alte einspaltige CSVs werden in
ihrer bisherigen Standardkodierung gelesen und erst nach Prüfung verlustfrei erweitert.
Anführungszeichen/Semikola werden CSV-gerecht maskiert. Atomare temporäre Speicherung
mit fsync und Austausch schützt bestehende Daten bei Schreibfehlern. Die anderen
Datenbankleser/-schreiber bleiben unverändert. Eine leere
Auswahl ergibt eine gültige Datei mit Kopfzeile. Beim Laden wird eine beschädigte
CSV abgelehnt, statt sie durch einen leeren Bestand zu ersetzen.

Beim ersten Laden wird die CSV angelegt. Bisherige JSON-Ausschlüsse werden dabei
übernommen und erst nach erfolgreicher CSV-Anlage/-Prüfung aus JSON entfernt.
Eine vorhandene CSV ist maßgeblich; veraltete JSON-Regeln können bereits reaktivierte
Buchungen nicht erneut ausblenden. Arbeitsordnerwechsel lesen die jeweils zugehörige
CSV. Speicherung und Übernahme nutzen das bestehende Änderungslog (DATENBANK bzw.
EINSTELLUNGEN). Die bestehenden Datenbank- und ZIP-Sicherungen nehmen die Datei mit auf.
Bestehende ANA-Kontodaten, Berechnungen und Exporte bleiben unverändert. Neue lokale
Beispiel-/Fehlerfallprüfung im Freigabeskript; echte Tools-Bedienung im Praxislauf.
<!-- Änderung: Fortschritt bei Import, Prüfung und erneuter Prüfung nach Auswahl anzeigen. -->
Ein persistentes Fortschrittsfenster zeigt die jeweilige Phase, erledigte Einheiten,
Prozentwert und Aktivitätsanzeige. Gezählt werden Auszüge, Rechnungsdateien und
Buchungen. Worker übergeben Meldungen über eine Queue an einen UI-Timer; die Anzeige
wird nicht aus dem Hintergrundthread bedient. Bei langsamer OCR bleibt der echte
Dateizähler stehen. Abschluss oder Fehler räumt Timer und Dialog auf. Erneute
Prüfungen nach Ausschluss/Reaktivierung laufen ebenfalls im Hintergrund mit Anzeige.
Version bleibt 2.06/2.06.00; kein neuer EXE-Build oder Release beauftragt.
<!-- Änderung: Tabellenköpfe für Quasar-Tabellen und AG-Grids beim Scrollen sichtbar halten. -->
Quasar-Tabellen erhalten einen begrenzten eigenen Scrollbereich mit klebenden
Spaltenüberschriften. AutoHeight-AG-Grids scrollen im äußeren Rahmen; ihre Kopfzeile
bleibt darin stehen. Normale AG-Grids behalten ihre native feste Kopfzeile. Nur CSS,
keine Änderungen an Daten, Sortierung, Auswahl oder vorhandenen Grid-Konfigurationen.

## Version 2.06.00 – 13.11.2026

<!-- Änderung nach 2.06.00: Ordneranlage am konfigurierten Ort korrigieren. -->
Gemeinsame Starthilfe datenordner_anlegen liest Anwendung/Arbeitsordner aus der INI.
Sie ergänzt nur fehlende Standarddatenordner am eingetragenen Ziel; ein leerer oder
fehlender INI-Pfad verwendet den Programmordner. Relative Pfade beziehen sich auf
den Programmordner. Der gemeinsame Start ruft die Hilfe vor dem Laden der Daten auf.
Die bisherige unbedingte Ordneranlage im EXE-Einstieg entfällt. Gezielte Prüfungen
decken vorhandene, teilweise vorhandene und neue Ziele sowie den INI-Fallback ab.

<!-- Änderung 2.06.00: Paketierung gemäß nachträglich ergänztem Freigabeprozess 7 korrigieren. -->
Erneute Paketierung derselben Anwendungsversion als Onefile-EXE. ZIP und
Ausführungsordner enthalten EXE, Release Notes, neutrale INI und notwendige
Oberflächenressourcen. Laufzeitdateien sind eingebettet. Leere Datenordner werden
im EXE-Einstieg beim ersten Start angelegt. Frischer temporärer Paketordner
verhindert die Übernahme früherer Paketbestandteile.

<!-- Änderung 2.06.00: Maximierten Start freigeben und Endbenutzerhistorie zusammenfassen. -->
Versionsanzeige 2.06, vollständige Releasekennung 2.06.00. Maximierter Start mit
nativer Titelleiste und Fenster-X. RELEASE_NOTES.md auf kurze Abschnitte 2.00 bis
2.06 verdichtet; frühere technische Zwischenstände bleiben hier dokumentiert.
Windows-EXE und ZIP sowie zusätzlicher versionierter Ausführungsordner mit
Laufzeitdateien, Ressourcen, neutraler INI und Dokumentation werden bereitgestellt.

## Änderungen nach 2.05.01 – maximierter Start

<!-- Änderung nach 2.05.01: Native Maximierung beim Programmstart. -->
Startup-Hook ruft die unterstützte native WindowProxy-Maximierung auf. Pywebview
wartet vor der Ausführung auf das sichtbare Fenster. Native Windows-Titelleiste
mit Fenster-X verfügbar. Praxisprüfung kontrolliert SW_SHOWMAXIMIZED sowie die
Fensterstile WS_CAPTION und WS_SYSMENU, Strukturvergleich den exakten Startup-Hook.

## Build 2.05.01 – 13.11.2026

<!-- Änderung 2.05.01: Sicherungsfunktion und Oberflächenpflege als Windows-Build freigeben. -->
Buildnummer `build_version = '2.05.01'`, Versionsanzeige weiterhin 2.05.
Windows-Paketname verwendet die vollständige Buildnummer. Die bisherige numerische
Versionskonstante bleibt für bestehende Aufrufer erhalten. Dieser Build bündelt die
nachfolgend dokumentierte ZIP-Vollsicherung, Einstellungstabs, stabile Dialoggrößen,
Gesamtfortschritt und eigenständige Anzeige beim nativen Schließen.

Windows-EXE, Quellarchiv, Prüfbericht und SHA256-Prüfsummen gehören zur Bereitstellung.
Aktuelle Prüfungen und Grenzen stehen im Prüfbericht.

## Änderungen seit 2.05.00 – ZIP-Vollsicherung

<!-- Änderung nach 2.05.00: Sichtbare Shutdown-Anzeige unabhängig vom NiceGUI-Prozess. -->
`sicherungsanzeige.py` betreibt Tk im Hauptthread eines eigenen Spawn-Prozesses.
Ein Event bestätigt das tatsächlich eingeblendete Fenster vor Sicherungsbeginn,
eine Queue übermittelt Fortschritt und Abschluss. Der Elternprozess wartet die
Sicherung und die Abschlussanzeige ab und bereinigt seinen Fensterprozess.
Anzeigeausfälle werden nach erfolgter Sicherung ausdrücklich gemeldet.
Der frühere stille TclError-Pfad entfällt. Praxisprüfung kontrolliert sichtbare,
nicht minimierte Fenster samt Prozesszuordnung statt lediglich existierender Handles.

<!-- Änderung nach 2.05.00: Native Beendigungsanzeige mit sichtbarem Abschluss. -->
Native Sicherungsanzeige zentriert und angehoben. Nach erfolgreichem Abschluss
100 % und feste Bestätigung für 1200 ms anzeigen, anschließend automatisch schließen.
Fehler verwenden weiterhin die bestehende Fehlermeldung.

<!-- Änderung nach 2.05.00: Zusätzlichen Beenden-Button entfernen. -->
Beenden-Button aus der Anwendungskopfzeile entfernt, Callback-Erwartung im
bestehenden Navigations-Strukturvergleich angepasst. Natives Fenster-X verwendet
weiterhin den registrierten Shutdown-Hook für die Vollsicherung.

<!-- Änderung nach 2.05.00: Rohwertbeschriftung, Dialogsprünge und Phasengewichte beheben. -->
NiceGUI-LinearProgress ausdrücklich mit `show_value=False`, separate Prozentanzeige
ohne vorzeitiges Aufrunden auf 100. Sicherungsdialog 560×340 px mit viewportbegrenzter
Größe, reserviertem Meldungsbereich und von Anfang an sichtbarem deaktiviertem
Schließen-Button. Dateipfad separat im scrollbaren Meldungsbereich.

Fortschritt zählt geschriebene und CRC-geprüfte unkomprimierte Bytes gleichwertig,
zusätzlich je ZIP-Eintrag eine Einheit und eine Einheit für den erfolgreichen
Abschluss. Keine festen 90/7-Prozent-Phasengewichte mehr. ZIP-Verarbeitung,
Prüfreihenfolge und Aufräumregeln unverändert. Die Anzeige ist nach Datenmenge
linear; CPU-, Laufwerks- und Kompressionsgeschwindigkeit bestimmen die Laufzeit.

<!-- Änderung nach 2.05.00: Inhaltsunabhängige Dialoghöhe und stabile Tabposition. -->
Einstellungsdialog mit fester Höhe von 720 px, begrenzt auf 90 % der Fensterhöhe.
Tabinhalt weiterhin flexibel und scrollbar; reservierter Scrollleistenplatz hält
die Inhaltsbreite stabil. Bestehende Browserprüfung vergleicht Dialoghöhe und
Positionen von Dialog, Tabzeile und Aktionsleiste über alle vier Tabs, auch bei
600 px Fensterhöhe. Keine Änderung an Speicher- oder Sicherungslogik.

<!-- Änderung nach 2.05.00: Tabstruktur und gemeinsamer Gesamtfortschritt ergänzen. -->
Einstellungen in vier Tabs mit gemeinsamem Speichern/Abbrechen und `keep_alive`
strukturiert. Bestehende Felder in ihre Themenbereiche verschoben. Aufbewahrungsfeld
an den Wert der Aufräumen-Checkbox gebunden; Ausblenden löscht den Wochenwert nicht.
Ein einziger Gesamtbalken mit einheitlichem Statustext für Komprimieren/Sichern,
ZIP-Prüfung und Abschluss; nur Anzeige geändert, ZIP-Erstellung und Aufräumregeln
unverändert. Browserprüfung um Tabwechsel, Werterhalt, bedingte Sichtbarkeit,
schmale Ansichten und genau einen Gesamtbalken erweitert.

<!-- Änderung nach 2.05.00: Neue lokale Vollsicherung getrennt von Fachlogik ergänzen. -->
Arbeitsstand nach 2.05.00: `vollsicherung.py` erstellt komprimierte ZIPs des
gespeicherten Arbeitsordners einschließlich leerer Ordner und separater Programm-INI.
Blockweise Verarbeitung mit Fortschritt, Quelländerungserkennung, CRC-Leseprüfung,
temporärer Datei und abschließendem Umbenennen. Herkunftskennung begrenzt Aufräumen
auf eigene Archive desselben Arbeitsordners nach wählbarer Wochenfrist und erst
nach Erfolg. Fremde Dateien und bisherige Datenbanksicherung bleiben erhalten.

`vollsicherung_ui.py` ergänzt Einstellungen, native Ordnerwahl, manuelle Sicherung,
gemeinsame Startsperre und nativen Fortschritt beim NiceGUI-Shutdown einschließlich
Fenster-X. Optionen im neuen INI-Abschnitt `Sicherung`; alte INIs bleiben gültig.
Automatik/Aufräumen aus, Vorgabe 12 Wochen. Fachberechnungen, Importe und vorhandene
Speicherabläufe unverändert. Strukturvergleich nimmt nur die beiden expliziten
Backup-Ergänzungen aus; neue Funktion separat mit lokalen Daten/Fehlerfällen geprüft.
Keine Versionserhöhung, Veröffentlichung oder EXE für diesen Implementierungsauftrag.

## Pflege der Änderungsdokumentation

- `RELEASE_NOTES.md`: Änderungen beschreiben, die Anwender bei Bedienung oder
  Ergebnissen bemerken; wie bei Version 1.x mit `Feature:`, `Verbesserung:` oder
  `Bugfix:` kennzeichnen. Interne Umbauten nicht als neue Funktionen darstellen.
- `docs/AENDERUNGSPROTOKOLL.md`: Module, Implementierung, Tests, Versionierung und
  Bereitstellung mit der zugehörigen Version dokumentieren.
- `docs/TESTBERICHT.md`: Durchgeführte Prüfungen und deren Grenzen festhalten.

## Version 2.05.00 – 13.11.2026

<!-- Änderung 2.05.00: Geprüften Statistikstand und Serienbriefformatierung freigeben. -->
Neue Quellfreigabe mit Verbrauchsübersicht, allgemeiner und verbraucherspezifischer
Kostenmatrix, Jahrestabellen und Einheiten direkt an den Werten. kWh werden
ohne Nachkommastellen angezeigt. Serienbriefe unterstützen Fettmarkierungen.
Die Fachberechnungen und Importabläufe bleiben unverändert.

Versionskonstante 2.05 für die Anzeige, Freigabestand und Tag 2.05.00.
Bereitstellung als Quellarchiv mit Prüfbericht und SHA256-Prüfsummen;
keine neue Windows-EXE. Prüfungen siehe aktuellen Prüfbericht.
## Arbeitsstand nach 2.049 – Verbrauchsstatistik

<!-- Änderung 12.11.2026: Ausschließlich kWh-Anzeige auf ganze Zahlen umstellen. -->

- Verbrauch, Mindestabnahme und absolute Abweichung in der Statistik ohne
  Nachkommastellen formatieren, ebenso die Y-Achsenwerte. Hover bereits ganzzahlig.
  Nur Anzeige gerundet; gelesene Werte, Diagrammdaten und Berechnungen unverändert.
  Euro und Prozent weiterhin mit zwei Nachkommastellen, Lücken als Strich.
- Lokale Komponentenprüfung gegen Beispieldaten und unveränderte gebrochene
  Diagrammwerte ergänzt; Browser-Sollformat angepasst.

<!-- Änderung 12.11.2026: Einheitenanzeige der Statistikwerte vereinheitlichen. -->

- Verbrauchszellen mit kWh bzw. Prozent, Kennzahlüberschriften ohne Einheit.
  Absolute/prozentuale Abweichung durch Text unterschieden. Diagramm mit kWh
  an Y-Achsenwerten statt im Achsentitel; Hoverwerte weiterhin mit kWh.
- Allgemeine und verbraucherspezifische Kostenzellen mit Eurozeichen, Jahresköpfe
  ohne Einheit. Eurozeichen nur in der Darstellung ergänzt, numerische Sortierung
  und Kostenmatrixwerte unverändert. Fehlende Werte weiterhin nur als Strich.
- Lokale Komponentenprüfung und Browser-Zellvergleiche auf Einheiten angepasst.

<!-- Änderung 12.11.2026: Verbrauchertabellen auf Jahresspalten angleichen. -->

- Verbrauchstabelle gedreht: Kennzahlen als Zeilen, gespeicherte Jahre als
  chronologische Spalten. Bestehende Werte, Abweichungsformeln und Lücken erhalten.
- Verbraucherspezifische Kostenmatrix zeigt ausschließlich Jahresspalten;
  Ident, Name und Vorname sind nur in der allgemeinen Kostenmatrix sichtbar.
- Komponenten- und Browserprüfung auf neue Spalten/Zellen angepasst;
  unveränderte Jahreswerte, Auswahlwechsel und allgemeine Tabelle geprüft.

<!-- Änderung 12.11.2026: Allgemeine und verbraucherspezifische Bereiche dokumentieren. -->

- Zwei Register „Allgemein“ (Kostenmatrix aller Verbraucher) und
  „Verbraucherspezifisch“ mit gemeinsamer Verbraucherauswahl oben.
  Verbrauchsübersicht samt Jahrestabelle und gefilterte Kostenmatrix darunter
  gleichzeitig sichtbar. Kein Statistik-Dropdown mehr.
- Dieselbe Kostenmatrixklasse mit optionalem Verbraucherfilter; Text-Ident
  bestimmt die sichtbare Zeile. Ohne Auswahl oder bei entfernter Auswahl bleiben
  beide Einzelstatistiken leer. Allgemeine Kostenmatrix bleibt ungefiltert.
- Lokale Komponentenprüfung aller wählbaren Verbraucher, Leeren der Auswahl und
  unveränderter allgemeiner Werte. Browser prüft beide Bereiche, Verbraucherwechsel,
  gemeinsame Filterwirkung und die unveränderte allgemeine Jahresmatrix.

<!-- Änderung 12.11.2026: Kostenvergleich als zweite Statistik dokumentieren. -->

- „Kostenvergleich zu Mindestabnahme“ als gemeinsame Jahresmatrix
  ohne Jahresauswahl. `kostenstatistik.py` verbindet alle gespeicherten Abnehmer
  über Text-Ident, einschließlich historischer Abnehmer. Je Jahr eine Spalte,
  ausschließlich Differenzen; Namen aus dem neuesten vorhandenen Datensatz.
- Differenz der gespeicherten Felder `Wärmekosten tats Verbrauch` und
  `Mindestvertragssumme` in Euro mit Decimal; keine neue Abrechnungsberechnung.
  Numerisch aufsteigend nach neuestem Jahr, Jahresspalten per Klick sortierbar,
  Sortierung anhand numerischer Centwerte. Positive Zellen grün, negative rot,
  Null neutral. Fehlende/mehrdeutige Jahreswerte als Strich, beim aufsteigenden
  Sortieren zuletzt; Lesefehler/mehrdeutige Identen mit Hinweis.
- Lokaler Referenztest aller Jahresdateien und Matrixzellen, Centbeträge/Null/
  fehlende Jahre, Namenswechsel, doppelte Identen und echte Komponenten;
  Browserprüfung für Jahresmatrix, Reihenfolge, Spaltensortierung und Farben.

<!-- Änderung 12.11.2026: Statistikdarstellung ergänzen, Fachberechnung unverändert lassen. -->

- Y-Achse mit festem unteren Grenzwert 0. Tabelle unter dem Diagramm aus
  denselben gelesenen Jahreswerten, alle Jahre ohne Paginierung sichtbar.
- Abweichung = Verbrauch minus Mindestabnahme, prozentual geteilt durch die
  Mindestabnahme. Fehlende Werte und Prozent bei Nullbasis als „–“; deutsche
  Zahlen mit zwei Nachkommastellen. Keine Änderung an Abrechnungsberechnungen.
- Komponentenprüfung um Tabellenwerte, Nullbasis, Lücken und Auswahlwechsel
  erweitert; Browserprüfung kontrolliert tatsächliche Achsengrenze und Tabelle.

<!-- Änderung nach 2.049: Neuen ausschließlich lesenden Statistikbereich dokumentieren. -->

- Neuer Menüpunkt „Statistik“ und eigenes Panel mit `Verbrauchsstatistik`.
  Zwei Bereiche und durchsuchbare Verbraucherauswahl mit Ident, Name und Vorname.
  Beim Öffnen Daten erneut einlesen.
- `verbrauchsstatistik.py` liest ausschließlich gespeicherte
  `Abrechnung-JJJJ/Abrechnung-JJJJ.csv`. Ident bleibt Text, Jahre sind aufsteigend.
  Die zwei Linien verwenden `verbrauchte kWh` und `Mindestvertragsleistung` aus
  derselben Jahresabrechnung. Keine Neuberechnung und keine Schreibzugriffe.
- Fehlende Werte bleiben Lücken, echte Nullwerte erhalten. Ungültige Dateien,
  doppelte Ident-Zeilen und ungültige Zahlen führen zu einem Hinweis und werden
  nicht als Null dargestellt. UTF-8 und bisherige Windows-Kodierung unterstützt.
- Unabhängiger Vergleich sämtlicher verfügbarer lokaler Jahreswerte sowie
  Sonderfälle und tatsächliche NiceGUI-/Plotly-Komponenten ergänzt. Navigationstest
  erlaubt genau den neuen Tab und das neue Panel; bisherige neun Panels unverändert.
- Historische ungenutzte Statistikhilfen bleiben für den bisherigen Referenzvergleich
  erhalten. Der neue Bereich verwendet ausschließlich das neue Modul.
- Version bleibt 2.049; keine Veröffentlichung und kein EXE-Build.

## Arbeitsstand nach 2.049 – Fettmarkierungen im Serienbrief

<!-- Änderung nach 2.049: Autorisierte zusätzliche Textformatierung dokumentieren. -->

- `serienbrief_formatierung.py` wertet vollständige `<bold>…</bold>`-Paare nach
  der bisherigen Platzhalterersetzung aus. Nur betroffene Word-Textstücke werden
  aufgeteilt und fett gesetzt; vorhandene Eigenschaften und Umbrüche bleiben erhalten.
- Ausschließlich Serienbriefe verwenden die Hilfe. Berechnungen, Importe und
  Buchungsexporte bleiben unverändert. Der Dialog erläutert die Schreibweise.
- Lokaler Serienbrieftest mit tatsächlicher Vorlage und Mitgliederdaten sowie
  Sonderfällen ergänzt. Strukturvergleich nimmt exakt die zwei neuen Dialogzeilen aus.
- Version bleibt 2.049; keine Veröffentlichung und kein EXE-Build.

## Arbeitsstand nach 2.049 – verständlicher Einstellungsdialog

<!-- Änderung nach 2.049: Einstellungsdarstellung ohne Änderungen an Daten oder Speicherablauf. -->

- Bestehende acht Eingabefelder in Betreiber/Bankverbindung, Wärmepreise und
  ausklappbare Darstellung/Tabellen gegliedert. Arbeitsordner mit lesbarem Pfad,
  verständlichen Auswahl-/Standardaktionen und Hinweis auf den nötigen Neustart.
- Kürzere Feldnamen und Formathinweise; zweispaltige Darstellung auf breiten
  Fenstern, einspaltig bei schmaler Ansicht. Kopf und untere Aktionsleiste bleiben
  erreichbar, der mittlere Inhaltsbereich kann bei Bedarf scrollen.
- Neue reine Gestaltungshilfe `einstellungen_layout.py` verschiebt vorhandene
  Eingaben und Buttons. Werte, Callbacks, Ordnerdialog und INI-Schreibfolge unverändert.
- Strukturvergleich erlaubt nur Darstellungshilfe und lokale Buttonreferenzen;
  Konfigurations- und Dialogabläufe weiterhin gegen Original geprüft.
- Kein neuer Versionsstand, Release oder EXE-Build.

## Arbeitsstand nach 2.049 – weitere Ansichten und PDF-Fortschritt

<!-- Änderung nach 2.049: Kompakte Bedienung und platzsparende Anzeigen erweitern. -->

- Kompakte Buttongeometrie und helle Aktionsfarben für alle Arbeitsansichten;
  destruktive Sonderfarben bleiben erhalten. Rückvergütung mit denselben
  Bearbeitungs-/Ausgabegruppen und kurzen Beschriftungen wie die Jahresabrechnung.
- Nettoumsatz in einer kompakten Anzeige neben den Abrechnungsfeldern;
  bisherige separate Ergebniszeile ausgeblendet, Datenbindung unverändert.
- `ButtonFortschritt` stellt die bisherigen Prozentmeldungen von Abrechnung,
  Rückvergütung und PDF-Kombination als linearen Balken im jeweiligen Button dar.
  Vorhandene Aufrufe `set_value`, `value` und `classes` bleiben erhalten;
  ausschließlich Darstellungsmaßstab 0–100 auf 0–1 umgerechnet.
- Ergänzend zeigt derselbe Fortschrittsadapter die gemeldete Prozentzahl im
  Button an; Zahl und Balken werden gemeinsam sichtbar. Die Buttonbeschriftung
  bleibt erhalten. Komponenten- und Browserprüfung erfassen den Prozenttext.
- Keine Änderung an Berechnungen, Exportreihenfolge, Dateiinhalten oder Sperren.
  Neue Komponentenprüfung und gezielte AST-Rückführung für den Referenzvergleich.
- Versionskonstante bleibt 2.049; noch keine neue Veröffentlichung oder EXE.

## Arbeitsstand nach 2.049 – kompakte Aktionsleiste

<!-- Änderung nach 2.049: Gewählte kompakte Vorschau in der Jahresabrechnung umsetzen. -->

- Vorhandene Buttons in zwei beschriftete Gruppen verschoben: Berechnen/Laden/
  Speichern sowie Prüfen/CSV/Word-PDF. Kürzere sichtbare Beschriftungen;
  Berechnen als Hauptaktion, weitere Aktionen mit heller Primärfarbe.
- Vorhandene Buttonobjekte, Callbacks und Freigabebedingungen wiederverwendet;
  Umsatzanzeige und Exportfortschritt bleiben unter der Leiste erhalten.
- Gemeinsame CSS-Klassen für Abstände, Höhe, Rundung und deaktivierten Zustand.
  Strukturvergleich begrenzt neue Anweisungen auf die Darstellung und prüft
  weiter die bisherigen Fachkörper. Praxislauf bedient die neuen Beschriftungen.
- Version weiterhin 2.049, keine neue Veröffentlichung oder EXE.

## Arbeitsstand nach 2.049 – einheitliche Exportbuttons

<!-- Änderung nach 2.049: Ausschließlich angeforderte Buttondarstellung vereinheitlichen. -->

- Word/PDF-Ausgabe in Jahresabrechnung und Rückvergütung verwendet dieselbe
  gefüllte Primärfarbe wie die übrigen normalen Aktionsbuttons. Outline bzw.
  rote Sonderfarbe entfernt; Mitglieder-Word-Export hatte bereits den Standardstil.
- Strukturvergleich führt ausschließlich die beiden bekannten Farbänderungen
  auf die Vorlage zurück. Callbacks, Sperren und Exportabläufe unverändert.
- Versionskonstante bleibt 2.049; noch nicht als neue Version veröffentlicht.

## Version 2.049 – 11.11.2026

<!-- Änderung 2.049: UI-Modernisierung als neue Quellversion dokumentieren. -->

- Gemeinsamer Rahmen mit kompakter Kopfzeile und einklappbarer Seitennavigation.
  Die neun bestehenden Register, ihr Startwert und ihre Funktionsbindungen bleiben erhalten.
- Gemeinsame Gestaltung in `ressourcen/ana-ui.css`; Jahresabrechnung als Pilot
  mit getrennten Eingabe- und Aktionsflächen und dezenter Dokumentausgabe.
- Auf Benutzerwunsch Einstellungen ausschließlich links und keine wiederholte
  Produktbeschriftung in der Navigation. Partnerlogo rechts oben vergrößert.
  Die native Startanzeige verwendet die vorhandene Datei `ANA logo.png`
  anstelle des Textlogos, proportional verkleinert im Fensterthread.
- Einrückung, Iconbreite und Textabstand des Einstellungenknopfs an die
  Navigation angepasst. Startbalken zeigt die vorhandenen Startphasen
  10/55/85/100 als feste Füllstände ohne hin- und herlaufende Animation;
  die Werte sind keine Messung der verbleibenden Ladezeit.
- Strukturvergleiche erlauben gezielt die Darstellungsänderungen und prüfen weiterhin
  Panelinhalte, Registerwechsel, Callbacks und den vollständigen fachlichen Ablauf.
- Lokaler Browsertest prüft Navigation und Seitenüberlauf bei 1440 und 800 Pixeln.
  Nach dem Größenwechsel wird die erneut geöffnete mobile Navigation vor der
  Fachbedienung geschlossen. Prüfstatus und Grenzen stehen im Prüfbericht.
- Versionskonstante auf 2.049 erhöht; Bereitstellung als Quellrelease ohne neue EXE.

## Version 2.048 – 10.11.2026

<!-- Änderung 2.048: Zuvor separat geprüfte Wartungsstände als Quellrelease bündeln. -->

- Neuer Benutzerauftrag zur Versionierung: Versionskonstante von 2.047 auf 2.048,
  Release Notes und README aktualisiert. Die bewusst beibehaltene Formatierung
  der Versionsanzeige mit zwei Nachkommastellen bleibt unverändert.
- Bündelt Startanzeige, ergänzende Daten-/Einstellungsprotokolle, Exportfehlerbehandlung,
  Bereinigung ungenutzter Hilfen und sichere CSV-/Datenbankspeicherung und Sicherungen.
  Implementierungsdetails und damalige Prüfungen stehen in den folgenden Abschnitten.
- Veröffentlichung als Quellrelease mit Quell-ZIP, Prüfbericht und SHA256SUMS.
  Keine neue EXE: Kompilierung nicht beauftragt. Importlogik unverändert.

## Startanzeige nach Version 2.047 – 10.11.2026

<!-- Änderung: Startfortschritt ohne Änderung des Fachablaufs dokumentieren. -->

- `ana.py` lädt zunächst nur die Standardbibliothek und `Startanzeige`. Der Import
  der Fachoberfläche erfolgt innerhalb der geöffneten Anzeige. `ana_start.py`
  verwendet denselben Einstieg; Freeze-Support und Arbeitsverzeichnis erhalten.
- Native Tk-Anzeige in einem eigenen Thread desselben App-Prozesses. Ausschließlich
  dieser Thread erstellt, aktualisiert und zerstört Tk-Objekte. Lock und Events
  übertragen Status und Abschluss. Ein laufender Balken vermeidet unbegründete
  Prozent-/Restzeitschätzungen. Texte zeigen Laden, Vorbereitung und Fensteröffnung.
- NiceGUI-Startup meldet Fensteröffnung; die tatsächliche Clientverbindung meldet
  Bereit. Danach zeigt der Balken kurz vollständig gefüllt und das Fenster schließt.
  Kontextabschluss räumt auch bei Startfehlern auf. Keine zweite Fachanwendung.
- Bei nicht verfügbarer Tk-Anzeige fester Hinweis auf stderr, bisheriger App-Start
  läuft weiter. Keine Berechnungs-, Daten-, Import- oder Einstellungsänderungen.
- Tests prüfen echte Fenster/Threads wiederholt, Abschluss, Startfehler, fehlendes Tk
  und Reihenfolge der Importe. Regulärer Oberflächentest verwendet jetzt auch den
  echten Startwrapper und prüft den selbständigen Abschluss des Startfensters.
- Python313 enthält Tk 8.6. PyInstaller-Build nicht ausgeführt; keine neue EXE.
  Version/Anzeige 2.047 unverändert; kein neuer Versionstag oder Versionsrelease.

## Änderungsprotokoll nach Version 2.047 – 10.11.2026

<!-- Änderung: Autorisierten Umfang Daten und Einstellungen dokumentieren. -->

- Ergänzende Kontextverwaltung in `anwendung/aenderungsprotokoll.py` beobachtet
  22 Änderungswege. Daten werden vor dem bisherigen Fachkörper kopiert, Dateien
  über SHA256 verglichen. Der ursprüngliche Fachkörper bleibt jeweils unverändert.
- Erfasst werden Mitgliederanlage/-bearbeitung/-löschung/Anschlusswechsel und
  Verwerfen, alle fünf Uploads, Tabellen- und Zählerdialogänderungen, abhängige
  Mitgliederaktualisierung, Datenbankspeicherung, Mindestabnahmen/Folgeabschläge,
  Jahresabrechnungs- und Rückvergütungsdateien sowie beide Einstellungsdateien.
  Vorhandene Detailprotokolle, einschließlich Wartung, bleiben erhalten.
- Neue Einträge nennen Aktion und betroffene Bestände bzw. Dateinamen; sie
  unterscheiden Arbeitsspeicher von Dateispeicherung. Bei einer Ausnahme werden
  bereits erfolgte Änderungen als Teiländerung erfasst. Identische beobachtete
  Bestände erzeugen keinen zusätzlichen Eintrag. Keine zusätzlichen Datenwerte,
  Kontodaten oder Konfigurationsinhalte in den ergänzenden Zusammenfassungen.
- Keine Änderungen an Importvalidierung, Berechnungen, Speicherreihenfolge oder
  Datenformaten. Insbesondere keine Rücknahme bisheriger Teiländerungen bei
  Importfehlern. Exporte und Sicherungen sind gemäß Benutzerentscheidung ausgenommen.
- Protokollfehler dürfen den Fachablauf oder dessen ursprünglichen Fehler nicht
  ersetzen. Bei unlesbarem Ausgangsstand oder fehlerhafter Protokollaktualisierung
  erfolgt eine feste RuntimeWarning; keine Zusage bei unbeschreibbarem Loglaufwerk.
- Exakte Strukturreferenzen prüfen alle 22 Protokollrahmen und danach weiterhin
  die bisherigen Funktionskörper. Fachvergleiche isolieren nur die ergänzende
  Protokollausgabe; ein eigener Test prüft reale lokale Protokolle und Beispieldaten.
- Zusätzliche Filter: ABRECHNUNG, EINSTELLUNGEN, DATENBANK. Bestehende Filterlogik
  und vorhandene Protokollformate unverändert. Version/Anzeige 2.047 unverändert,
  keine neue EXE, kein neuer Versionstag oder Versionsrelease.

## Exportoberfläche nach Version 2.047 – 10.11.2026

<!-- Änderung: Fehleranzeige und Absicherung der Exportstarts dokumentieren. -->

- Gemeinsame Dekoratoren in `anwendung/exportsteuerung.py` reservieren den Export
  vor der Vorbereitung und sperren weitere Starts derselben Ansicht. Der Knopf
  bleibt bis zum tatsächlichen Threadende gesperrt. Ein UI-Timer im ursprünglichen
  Client-Kontext gibt ihn frei und meldet Fehler mit einem festen Text ohne Dateninhalte.
- Vorbereitungsfehler, Threadstartfehler und Hintergrundfehler werden berücksichtigt.
  Die Mitgliederlisten erhalten dieselbe Abschlussbehandlung für Jahresabschluss
  und Generalversammlung. Bestehende Dokumentfunktionen bleiben unverändert.
- Strukturprüfungen validieren die sieben neuen Dekoratoren ausdrücklich und
  vergleichen die ursprünglichen Funktionskörper weiterhin vollständig.
  Neue Tests prüfen Doppelstarts, Fehler und erneute Versuche für alle drei Ansichten,
  zusätzlich Erstellungs-/Speicherfehler beider tatsächlicher Mitgliederfunktionen.
- Optionaler lokaler Oberflächentest mit `--exportfehler`: erster PDF-Versuch
  scheitert gezielt, anschließend wird der Export mit normaler Word-Anbindung wiederholt.
- Version/Anzeige 2.047 unverändert. Keine neue EXE, kein Versionstag oder Release.

## Word-Fehlerbereinigung nach Version 2.047 – 10.11.2026

<!-- Änderung: Ressourcenfreigabe beim Abrechnungs-PDF-Export dokumentieren. -->

- Abrechnung verwendet `DispatchEx` für eine eigene Word-Instanz. Verschachtelte
  `finally`-Blöcke versuchen Dokumentabschluss und Word-Ende und geben COM frei.
  Leere Dateilisten starten Word nicht mehr. Dateifilter, Reihenfolge, PDF-Format,
  Dateinamen und Fortschrittswerte bleiben für vorhandene Dokumente unverändert.
- 20 Fehlersimulationen für beide PDF-Funktionen in die Freigabeprüfung aufgenommen.
  Der Strukturvergleich prüft den unveränderten Adapter; Dokumentaufrufvergleiche
  berücksichtigen ausschließlich neue Freigabe und leere Stapel.
- Version 2.047 und Versionsanzeige bleiben gemäß Benutzerwunsch unverändert.
  Keine neue EXE, kein neuer Versionstag oder Versionsrelease.
- UI-Fehlermeldungen, Parallelexportsperre, Mitgliederlisten und das Überdecken
  ursprünglicher Fehler durch fehlschlagendes Close/Quit sind nicht geändert.

## Bereinigung nach Version 2.047 – 09.11.2026

<!-- Änderung: Autorisierte Absicherung der Dateizugriffe bei unveränderter Fachlogik dokumentieren. -->

- CSV-Datei- und Datenbankspeicherung schreiben eine temporäre Datei im Zielordner,
  leeren den Schreibpuffer, führen `fsync` aus und ersetzen das Ziel mit `os.replace`.
  Aufbereitung, Standardkodierung und Zeilenenden bleiben erhalten. Temporäre Dateien
  werden bei Fehlern entfernt; die Ausnahme wird weitergegeben.
- Sicherungen werden zunächst in einem temporären Ordner vollständig kopiert und
  anschließend umbenannt. Erst danach werden alte Sicherungen bereinigt. Kollisionen
  bei gleicher Sekunde/Aktion erhalten einen nummerierten eigenen Ordner.
- Neue Regressionstests prüfen Teil-Schreibfehler, Synchronisations-/Austauschfehler,
  fehlende Zieldateien sowie Kopier- und Umbenennungsfehler. Referenzvergleiche bleiben
  für CSV-Inhalte erhalten; Strukturprüfungen berücksichtigen die autorisierten Änderungen.
- Dies schützt einzelne Dateizugriffe; mehrere zusammengehörige CSV-Dateien bilden
  weiterhin keine gemeinsame Transaktion. Separate Dialogexporte und INI-Schreiben
  sind nicht Teil dieser Änderung. Kein Nachweis gegen physische Datenträgerdefekte.

<!-- Änderung: Entfernung ungenutzter Altbestände bei unveränderter Version dokumentieren. -->

- Die nicht mehr verwendeten Funktionen `textarea_to_string`, `string_to_textarea`,
  `datum_mit_strich` und `tablefield_to_int` aus dem Hauptmodul entfernt.
- Der Strukturvergleich nimmt genau diese vier Originaldefinitionen aus und prüft
  ihre Entfernung. Alle übrigen Funktionen werden weiterhin verglichen.
- Aktive Text-, Datums- und Tabellenumwandlungen unverändert; insbesondere bleibt
  `tablefields_to_int` erhalten. Version und Versionsanzeige bleiben auf Benutzerwunsch
  unverändert. Keine neue EXE und kein neuer Versionsrelease.

## Version 2.047 – 09.11.2026

<!-- Änderung 2.047: Gemeinsame Mitgliederaktualisierung und Vergleichsprüfungen dokumentieren. -->

- `dbs_mitglieder_aktualisieren` in die bestehende Klasse `DatenbankZugriff`
  verschoben. Aktuelle Anwendungswerte ersetzen globale Zugriffe; der bisherige
  Einstiegspunkt und der Aufruf aus der Mitgliederansicht bleiben erhalten.
- Reihenfolge, verschachtelte ID-Suche, Änderungen an den bestehenden Zeilen,
  Speicherbedingungen sowie einzelne Speicher- und Ladeaufrufe unverändert.
  Unnötig gewordene `global`-Deklarationen entfallen beim Instanzzugriff.
- Strukturvergleich von Methode und Adapter ergänzt. Lokale Vergleichsfälle
  prüfen alle 16 Kombinationen der Dateistatuswerte, CSV-Dateien, Listenidentität,
  doppelte und unterschiedlich typisierte IDs, fehlende Treffer, leere Daten,
  Neuladen und Abbrüche bei Speicher-/Ladefehlern.
- Keine fachlichen Korrekturen und keine neue Windows-EXE.

## Version 2.046 – 09.11.2026

<!-- Änderung 2.046: Gemeinsame Exporthilfe und Vergleichsprüfung dokumentieren. -->

- `komma_datei_speichern` unverändert als asynchrone Methode von `ExportHilfe`
  nach `anwendung/exporthilfe.py` verschoben. CSV- und Dialoghilfen werden
  dynamisch von der Anwendung gelesen; der bisherige asynchrone Einstiegspunkt
  und die Aufrufe aus Abrechnung und Rückvergütung bleiben erhalten.
- Vollständiger Strukturvergleich von Methode, Adapter, Import und Initialisierung.
  Lokaler Beispieldatenvergleich prüft bytegleiche CSV-Dateien, unveränderte
  Eingaben, Dialogargumente, Benachrichtigungen, Abbruch und bisherige Fehler.
- Keine fachlichen Korrekturen und keine neue Windows-EXE.

## Version 2.045 – 08.11.2026

<!-- Änderung 2.045: Datenbankauslagerung und Vergleichsprüfungen dokumentieren. -->
- `db_datei_oeffnen` und `db_datei_speichern` nach `DatenbankZugriff` im vorhandenen
  Modul `anwendung/datenhaltung.py` verschoben. Zwei Adapter erhalten die bisherigen
  Aufrufe. Aktuelle Pfade und Dateihilfen werden über die Anwendung gelesen.
- Strukturvergleich der Funktionskörper, Adapter, Initialisierung und Importe
  erweitert. Buchungsreferenz verwendet den echten ausgelagerten Datenbankleser.
- Neuer lokaler Vergleich prüft Lesen, bytegleiches Schreiben, Eingabemutationen,
  Reihenfolge der sechs Ordneranlagen, Pfadwechsel mit derselben Instanz, fehlende
  und leere Dateien sowie bisherige Fehler bei leerer Tabelle und falschem Zieltyp.
- Alle 20 Freigabeprüfungen und Syntaxprüfung bestanden. Vollständiger regulärer
  Praxislauf mit normaler Word-Anbindung bestanden: 73 neue Word-Dateien und 73
  lesbare PDFs, CSV-Referenz identisch und Original-Beispieldaten unverändert.
  Gegen 2.044: Word-Paketinhalte, PDF-Seitenzahlen und Texte identisch.
  Keine verbliebenen ANA-, Word- oder Testbrowserprozesse. Keine neue EXE und
  keine visuelle Dokumentprüfung.

## Version 2.044 – 08.11.2026

<!-- Änderung 2.044: Auslagerung der Datenaufbereitung getrennt dokumentieren. -->
- Fünf unveränderte Funktionen nach `anwendung/datenaufbereitung.py` verschoben:
  `string_in_dict`, `listcsv_to_dict`, `jahr_in_datum`, `tablefields_to_dotfloat`
  und `tablefields_to_int`. Direkte Importe erhalten bisherige Namen und Aufrufe.
- Strukturvergleich um Funktionskörper und vollständige Importliste erweitert.
  Referenz- und Buchungstests verwenden die tatsächlichen importierten Funktionen.
- Neuer Vergleich mit lokalen Beispieldaten und Sonderfällen prüft Rückgabewerte,
  Eingabemutationen, Rückgabeidentität und bisheriges Fehlerverhalten gegen Original.
- Der separat festgestellte Anzeigefehler mit zwei Nachkommastellen bleibt unverändert.
- Alle 19 Freigabeprüfungen und Syntaxprüfung bestanden. Vollständiger regulärer
  Praxislauf mit normaler Word-Anbindung bestanden: 73 neue Word-Dateien und 73
  lesbare PDFs, CSV-Referenz identisch, Original-Beispieldaten unverändert.
  Gegen 2.043: Word-Paketinhalte, PDF-Seitenzahlen und Texte identisch.
  Testprozesse beendet. Keine visuelle Dokumentprüfung und keine neue EXE.

## Version 2.043 – 08.11.2026

<!-- Änderung 2.043: Gemeinsame Hilfen und unveränderte Einstiegspunkte dokumentieren. -->
- `db_sichern` und `max_anzahl_ordner` nach `anwendung/sicherung.py` verschoben.
- `change_log` und `change_log_info` nach `anwendung/protokollierung.py` verschoben.
  Beide Hilfen verwenden aktuelle Anwendungswerte; vier Adapter erhalten die Aufrufe.
  Sicherungsreihenfolge, Aufbewahrung, Dateimetadaten, Fehler und Protokollformat bleiben unverändert.
- Vollständiger Strukturvergleich aller vier Funktionen einschließlich Adapter und
  Initialisierung. Neuer lokaler Sicherungsvergleich mit Beispieldatenkopien;
  bestehender Protokolltest prüft die echten ausgelagerten Schreibmethoden.
- Alle 18 Freigabeprüfungen und Syntaxprüfung bestanden. Regulärer vollständiger
  Praxislauf mit 73 neuen Word-Dateien und 73 lesbaren PDFs bestanden; CSV-Referenz
  identisch und Originalbestand unverändert. Word-Paketinhalte, PDF-Seitenzahlen und
  PDF-Texte gegen 2.042 identisch. Keine visuelle Dokumentprüfung, keine neue EXE.
- Der erste Sicherungstest verglich künstliche Dateien mit unterschiedlichen
  Erstellungszeiten; feste Änderungszeiten im Test erlauben den Metadatenvergleich.
  Der Anwendungscode musste dafür nicht korrigiert werden.

## Version 2.033 – 06.11.2026

<!-- Änderung 2.033: Technische Auslagerung getrennt von Anwenderhinweisen festhalten. -->
- Zähleroberfläche nach `anwendung/zaehler_ui.py` ausgelagert: Import,
  Sortierung, Prüfung, Korrekturdialoge, Tabellenbearbeitung und Speichern.
- `ZaehlerOberflaeche` verwaltet Tabellen- und Dialogzustand. Gemeinsame
  Datenbanken und Hilfen bleiben auf der Anwendung; Adapter erhalten Aufrufe
  und refresh-Zugriffe. Programmlogik und Dialogtexte bleiben unverändert.
- Strukturvergleich umfasst alle verschobenen Methoden und Adapter.
  Gebundene Methoden werden mit lokalen Beispieldaten gegen das Original
  geprüft, einschließlich Import, Überschreiben, Formatabweisung,
  Fehlwertdialogen und byteidentischer CSV-Speicherung.
- Quellfreigabe gemäß Freigabeprozess; keine Windows-EXE erstellt.
- Vollständiger Praxislauf: Zählerregister, Abrechnung, CSV-Referenz und
  73 Word-/PDF-Paare bestanden. Word-Paketinhalte, PDF-Seitenzahlen und
  Texte gegenüber dem vorherigen Praxislauf identisch; Originalbestand
  unverändert. Testprozesse vollständig beendet; keine visuelle Layoutprüfung.

## Überarbeitung der Dokumentation – 06.11.2026

- Einträge für Version 2.x in den Release Notes auf Anwenderinformationen gekürzt.
- Bisherige technische Einträge unverändert in dieses Protokoll übernommen.
- Einträge für Version 1.x unverändert beibehalten und Dokumentationsverweise ergänzt.
- Reine Dokumentationsänderung ohne neue Programmversion oder Windows-EXE.

Version 2.032 – 06.11.2026
-------------------------

- Oberflächentests schließen App, Fenster und Browser einschließlich aller Unterprozesse.
- Windows-Prozessgruppe räumt nach Erfolg, Fehler und Abbruch auf.
- Eine Betriebssystem-Sperre verhindert parallele Oberflächentests.
- Vor dem Start werden vorhandene ANA-Instanzen beendet und der Zustand kontrolliert.
- Verhalten mit echten verwaisten Testprozessen und konkurrierendem Teststart geprüft.
- Keine Änderung der Fachlogik; keine neue EXE.

Version 2.031 – 06.11.2026
-------------------------

- Abschlagsoberfläche in `anwendung/abschlag_ui.py` ausgelagert.
- Tabelle und Speichern-Schaltfläche gehören zur Ansicht; gemeinsam genutzte Daten bleiben in der Anwendung.
- Bestehende Einstiegspunkte und aktualisierbare Tabellen- und Statusanzeigen erhalten.
- Spaltendefinitionen, Bearbeiten, Upload und CSV-Speicherung gegen Original geprüft.
- Versionsschritt um 0.001 gemäß aktueller Projektvorgabe.
- Sieben Freigabeprüfungen sowie Abschlagstabelle und vollständiger Abrechnungslauf bestanden.
- 73 Word-Dateien und 73 lesbare PDFs neu erzeugt; CSV-Referenz identisch, Originaldaten unverändert.
- Quellfreigabe ohne neue EXE.

Version 2.03 – 06.11.2026
------------------------

- Abrechnungsoberfläche in `anwendung/abrechnung_ui.py` ausgelagert.
- Eigener Tabellen- und Bedienzustand einschließlich Speicherdialogen,
  Mindestabnahme-Nachfragen und Plausibilitätsprüfung.
- Gemeinsame Datenbanken und Einstellungen bleiben in der Anwendung verfügbar.
- Berechnungen, Rundungen, Speichern, CSV-Download und Word-/PDF-Ablauf beibehalten.
- Referenzprüfung führt echte Instanzmethoden aus; Strukturprüfung umfasst auch
  verschachtelte Dialogfunktionen und den asynchronen Speicherablauf.

Version 2.02 – 06.11.2026
------------------------

- Rückvergütungsoberfläche und Dialoge in `anwendung/rueckverguetung_ui.py` ausgelagert.
- Eigener Bereichszustand für Tabellen und Bedienelemente statt globaler Variablen.
- Gemeinsame Pfade und Einstellungen werden weiterhin aus der Anwendung gelesen.
- Berechnungen, Speichern, CSV-Download und Word-/PDF-Ablauf bleiben erhalten.
- Referenzprüfung auf echte Instanzmethoden umgestellt; Strukturvergleich erweitert.

Version 2.01 – 06.11.2026
------------------------

- Rückvergütung: Eine eigene Word-Sitzung für den vollständigen PDF-Stapel verwenden.
- Dokument, Word und COM auch bei Konvertierungsfehlern zuverlässig freigeben.
- Berechnungen, CSV-Ausgabe, Word-Felder, Dateinamen und Dateiauswahl bleiben erhalten.
- Dokumenttests für gemeinsame Word-Sitzung und Fehlerbehandlung ergänzt.

Version 2.00 – 05.11.2026
------------------------

- Aktualisierte Freigabe 2.00: Die neue Verzeichnisstruktur ersetzt die bisherige Bereitstellung derselben Version.
- Projektstruktur: Anwendungsmodule, Tests, Skripte, Ressourcen, Beispielkonfiguration und Dokumentation in eigene Verzeichnisse eingeordnet.
- Der Start mit `python ana.py` bleibt erhalten; Test- und Buildaufrufe verwenden Python-Pakete.
- Ressourcenpfade für Python und Windows-Paket angepasst; Berechnungen und Datenformate unverändert.
- Architektur: CSV-Dateizugriffe, INI-Zugriffe und Pfadbildung in eigene Module ausgelagert.
- Architektur: Abrechnungs- und Rückvergütungsberechnung von der Oberfläche getrennt.
- Architektur: Word-/PDF-Verarbeitung, Feldformatierung und CSV-Buchungsvorlagen ausgelagert.
- Bestehende Formeln, Rundungen und Datenformate durch lokale Referenzvergleiche abgesichert.
- Bugfix: Rückvergütungs-Nettoexport wandelt CSV-Text vor der Multiplikation in Decimal um.
- Bugfix: Rückvergütungs-Bruttoexport verwendet bei Zwischenablesung „Rückvergütung gesamt“.
- Bereitstellung: Python-Start und Windows-Build mit neutraler Startkonfiguration dokumentiert.
- Datenschutz: Beispieldaten, lokale Konfiguration und Referenzausgaben werden nicht veröffentlicht.
- Prüfung: Lokale Berechnungs-, CSV-, Struktur- und Dokumenttests; erfolgreiche Oberflächen-Praxistests
  einschließlich Speichern und echter Word-/PDF-Erstellung mit ausgewählten Beispieldatensätzen.
- Prüfgrenze: Der vollständige Rückvergütungs-Dokumentlauf überschritt das Testzeitlimit;
  der Praxistest mit einem vorhandenen Datensatz war erfolgreich. Keine visuelle Dokumentprüfung im KI-Kontext.


<!-- Änderung 2.034: Technischen Umbau versionsbezogen dokumentieren. -->
## Version 2.034 – 08.11.2026

- Abnehmeroberfläche in `AbnehmerOberflaeche` in `anwendung/abnehmer_ui.py`
  ausgelagert: Tabelle, CSV-Upload, Bearbeitung und Speichern.
- Tabellen- und Schaltflächenzustand liegt auf der Ansicht. Gemeinsame Daten,
  Speicherhilfen und die verbundene Abschlagsanpassung bleiben unverändert.
- Acht Adapter erhalten bisherige Aufrufe und refresh-Zugriffe. Alle Methoden
  und Adapter werden strukturell gegen das Original geprüft; gebundene Methoden
  zusätzlich mit lokalen Beispieldaten für Spalten, Bearbeitung einschließlich
  Nullwerten, Abschlagsänderung, CSV-Speicherung, Upload und Formatabweisung.
- Keine neue Windows-EXE. Prüfstand und Einschränkungen siehe TESTBERICHT.md.

<!-- Änderung 2.035: Technischen Umbau versionsbezogen dokumentieren. -->
## Version 2.035 – 08.11.2026

- Mitgliederbereich mit 22 Methoden in `MitgliederOberflaeche` in
  `anwendung/mitglieder_ui.py` ausgelagert: Tabellenaufbau und Filter,
  Wartungsdialoge, Anschlusswechsel, Mitgliederbearbeitung, Import,
  Speichern, CSV-/Word-Export und Serienbriefdialog.
- Anzeige- und Dialogzustand liegt auf der Ansicht; gemeinsame Daten und Hilfen
  werden über die Anwendung gelesen. Adapter erhalten bestehende Aufrufe und
  refresh-Zugriffe, einschließlich der beiden asynchronen Einstiegspunkte.
- Alle Methoden samt verschachtelten Funktionen und Adapter strukturell gegen
  Original geprüft. Gebundene Methoden mit lokalen Beispieldaten verglichen;
  vollständiger Register-/Abrechnungspraxislauf bestanden. Details und bestehende
  Einschränkung des Wartungsfilters stehen im Prüfbericht.
- Keine neue Windows-EXE erstellt.

<!-- Änderung 2.036: Technischen Umbau versionsbezogen dokumentieren. -->
## Version 2.036 – 08.11.2026

- Acht Kontodatenmethoden nach `anwendung/kontodaten_ui.py` in die Klasse
  `KontodatenOberflaeche` ausgelagert: Tabellenaufbau, Upload, Laden,
  Bearbeiten einschließlich IBAN-Prüfung, Speichern und Aufbau des Registers.
- Tabelle und Speichern-Schaltfläche gehören zur Ansicht. Gemeinsame Daten und
  die Auswahlfelder für bestehende Buchungsexporte bleiben auf der Anwendung.
  CSV-Berechnungen, Exportfunktionen und Speicherdialoge bleiben unverändert.
- Acht Adapter erhalten bisherige Aufrufe und refresh-Zugriffe. Alle Methoden
  und Adapter strukturell gegen das Original geprüft; gebundene Methoden mit
  lokalen Beispieldaten für Spalten, Bearbeiten, IBAN, Laden, Speichern und Import
  verglichen. Prüfstand und Grenzen siehe TESTBERICHT.md.
- Keine neue Windows-EXE erstellt.

<!-- Änderung 2.037: Technischen Umbau versionsbezogen dokumentieren. -->
## Version 2.037 – 08.11.2026

- Sechs Werkzeugmethoden in `WerkzeugeOberflaeche` in
  `anwendung/werkzeuge_ui.py` ausgelagert: Registeraufbau, drei asynchrone
  Ordnerauswahlen, ID-Ermittlung und PDF-Zusammenfügen.
- Beschriftungen und Hinweisfeld liegen auf der Ansicht; bisherige Ordnerpfade
  bleiben auf der Anwendung. Sechs Adapter erhalten bestehende Aufrufe.
- Alle Methoden und Adapter strukturell gegen Original geprüft. Gebundene
  Methoden mit echten lokalen PDFs für Ordnerwahl/Abbruch, ID-Zuordnung,
  fehlende und mehrfache Zuordnungen, leere Ordner, Fortschritt und bytegleichen
  PDF-Inhalt einschließlich Seitenreihenfolge mit dem Original verglichen.
- Keine neue Windows-EXE; Prüfstand und Grenzen siehe TESTBERICHT.md.

<!-- Änderung 2.038: Technischen Umbau versionsbezogen dokumentieren. -->
## Version 2.038 – 08.11.2026

- Vier Oberflächenmethoden in `EinstellungenOberflaeche` in
  `anwendung/einstellungen_ui.py` ausgelagert: Dialogaufbau, Standard-Rücksetzung,
  asynchrone Arbeitsordnerauswahl und Speichern.
- Eingabefelder und Dialoge gehören zur Ansicht. Gemeinsame Konfiguration,
  Einlesen und Pfadbildung bleiben auf der Anwendung. Vier Adapter erhalten
  bestehende Aufrufe; Speicherreihenfolge und Neustartnachfrage bleiben gleich.
- Alle Methoden und Adapter strukturell gegen Original geprüft; bestehende
  INI-Hilfsaufrufe nur für diesen Vergleich in ihre Originalzugriffe zurückgeführt.
- Lokale Konfigurationskopien für bytegleiche INI-Speicherung, Arbeitsordnerwechsel,
  Standard-Rücksetzung, Ordnerwahl/Abbruch und Dialogaufrufe verglichen.
- Keine neue Windows-EXE; Prüfstand und Grenzen siehe TESTBERICHT.md.

<!-- Änderung 2.039: Technischen Umbau versionsbezogen dokumentieren. -->
## Version 2.039 – 08.11.2026

- Drei Anzeigemethoden in `ChangelogOberflaeche` in `anwendung/changelog_ui.py`
  ausgelagert: Registeraufbau, Markdown-Anzeige und Aktualisierung mit Filter.
- Anzeigeelement und Filter gehören zur Ansicht. Protokollpfad und unveränderte
  Schreibfunktionen bleiben auf der Anwendung. Drei Adapter erhalten bisherige Aufrufe.
- Methoden und Adapter strukturell gegen Original geprüft. Gebundene Methoden
  für alle Filter, fehlende/leere Dateien sowie Aktualisierung nach Schreibzugriffen
  verglichen; Protokolldateien bytegleich. Mangels Beispielprotokoll werden
  Prüfeinträge ausschließlich lokal aus Mitgliederdaten der Beispiele abgeleitet.
- Keine neue Windows-EXE; Prüfstand und Grenzen siehe TESTBERICHT.md.

<!-- Änderung 2.040: Technischen Umbau versionsbezogen dokumentieren. -->
## Version 2.040 – 08.11.2026

- Fünf Statistikmethoden nach `anwendung/statistik_ui.py` in die Klasse
  `StatistikOberflaeche` ausgelagert: Abnehmerauswahl, Vergleichswerte,
  CSV-Laden, Diagrammaufruf und Aufbau der Statistikoberfläche.
- Auswahlfelder und Plot gehören zur Ansicht; Abnehmerdaten und Abrechnungspfad
  bleiben auf der Anwendung. Fünf Adapter erhalten bestehende Aufrufe.
- Statistikregister bleibt deaktiviert. Bestehende Typbehandlung und das bisherige
  Diagrammverhalten bleiben unverändert; keine fachlichen Korrekturen vorgenommen.
- Methoden und Adapter strukturell gegen Original geprüft. Gebundene Methoden mit
  lokalen Beispieldaten sowie ein gefundener-Werte-Zweig mit expliziten Text-Identen
  und Plotly-Figuren gegen Original verglichen. Prüfgrenzen siehe TESTBERICHT.md.
- Keine neue Windows-EXE erstellt.

<!-- Änderung 2.041: Technischen Umbau versionsbezogen dokumentieren. -->
## Version 2.041 – 08.11.2026

- Sieben Bedienmethoden in `BuchungsexportOberflaeche` in
  `anwendung/buchungsexport_ui.py` ausgelagert: Einlesen der Jahreslisten,
  fünf Export-Speicheraufrufe und nativer CSV-Speicherdialog.
- Auswahlfelder, gemeinsame Daten und CSV-Funktionen bleiben auf der Anwendung.
  Die Bedienhilfe wird ohne UI-Start an diese Anwendung angebunden. Sieben Adapter
  erhalten bestehende Aufrufe; Kontodatenansicht bleibt unverändert.
- Alle Methoden samt asynchronen Adaptern strukturell gegen Original geprüft.
  CSV-Referenztest führt die tatsächlichen gebundenen Bedienmethoden aus und
  ersetzt nur native Dialoge und Meldungen. Sämtliche Referenzfälle bytegleich;
  bestehende freigegebene Fehlerkorrekturen weiter bestätigt.
- Jahreslisten, fehlende/vollständige Auswahl, Dateinamensvorgaben, Speichern
  und Abbruch separat gegen Original geprüft. Prüfgrenzen siehe TESTBERICHT.md.
- Keine neue Windows-EXE erstellt.

<!-- Änderung 2.042: Erneute Umsetzung nach Rücknahme von 2.041 dokumentieren. -->
## Version 2.042 – 08.11.2026

- Buchungsexport-Bedienabläufe erneut wie unter 2.041 beschrieben ausgelagert.
  CSV-Funktionen und Berechnungen bleiben unverändert.
- 2.041 wurde wegen nicht vollständig erfolgreicher regulärer PDF-Praxisprüfung
  durch einen Revert zurückgenommen; der GitHub-Release bleibt zurückgezogen.
- Erneute Übernahme und Veröffentlichung erst nach vollständig erfolgreichem
  regulärem Praxislauf und allen gebündelten Freigabeprüfungen. Kein isolierter
  Ersatz der Word-Instanzbeschaffung für diese Freigabe.
- Eigene neue Versionsnummer erhält die unveränderte Historie und den zurückgezogenen
  Tag 2.041. Keine neue Windows-EXE. Tatsächliche Prüfungen siehe TESTBERICHT.md.
