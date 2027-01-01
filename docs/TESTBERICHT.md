# Version 2.11.00 – 01.01.2027

Alle 34 gebündelten Prüfungen, die Syntaxprüfung und der reguläre
Oberflächentest sind bestanden. Nach der manuellen Sicherung erschien
beim Schließen der Abschlussdialog. Die Wochenfrist verhinderte eine
zweite Sicherung. Der [Jahreslauf 2026](TESTSPEZIFIKATION.md) bestand
mit 73 Abrechnungen und 73 Rückvergütungen einschließlich der jeweiligen
Word- und PDF-Ausgaben. Die Vorlage von 2024 kam ausschließlich in der
Testkopie der Rückvergütung zum Einsatz. Die Originaldaten blieben unverändert.

Signaltest mit gezieltem interrupt_main() während der Windows-Aufräumphase
und Gegenprobe vor dem Serverstopp bestanden. Startanzeige, Vollsicherung
und Abrechnungsreferenz mit lokalen Beispieldaten bestanden. Fehlendes Ziel
und deaktivierte Automatik wurden mit simulierter Anzeige geprüft.

Die Signatur und Dateiintegrität wurden vor und nach dem Verpacken
geprüft. Der selbstsignierte Stamm ist auf dem Testsystem nicht als
vertrauenswürdig hinterlegt. Alle neun Dateien im Downloadordner stimmen
mit dem ZIP überein. Beide Word-Handbücher entsprechen den Originalen.
Die Seitenansicht in Word wurde für alle acht und zehn Seiten geprüft.

Die signierte EXE aus dem Freigabepaket wurde dreimal über Fenster-X geschlossen.
Der Abschlussdialog war jeweils sichtbar. Beim ersten Lauf entstand eine
vollständige ZIP einschließlich INI. Zwei Folgeläufe ließen die Sicherung
unverändert. Alle drei Prozesse endeten mit Rückgabewert 0.

# Version 2.10.00 – 01.01.2027

Alle 34 gebündelten Prüfungen sowie die Syntaxprüfung bestanden. Die
isolierte Umgebung wurde um die fehlenden lokalen Beispieldaten und
Referenzen ergänzt. Der Strukturvergleich prüft die zusätzliche Aktivierung
von „Speichern“ im Erfolgszweig des Zählerimports ausdrücklich.

Der reguläre Oberflächentest bestand nach Zeitüberschreitungen bei der OCR
und der Suche im Rechnungsdialog im vollständigen Wiederholungslauf.
Geprüft wurden unter anderem Rechnungszuordnung, Statistik, Abrechnung
gegen Referenz, Word/PDF, manuelle Vollsicherung und die Wochenfrist
beim Schließen. Die Originaldaten blieben unverändert.

Zwei parallele Buildversuche brachen beim Start des Oberflächentests ab.
Der ergänzte Test zur Unterscheidung von PyInstaller und ANA sowie die
Tests der Startsperre und Prozessbereinigung bestanden.

Der anschließende Windows-Build war erfolgreich. Signatur und Integrität
der EXE wurden vor und nach dem Verpacken geprüft. Windows vertraut dem
selbstsignierten Stamm auf dem Prüfgerät nicht automatisch. Die EXE aus dem
ZIP bestand Ordnerwahl, Abbruch, Start mit Datenkopie, Versionsanzeige 2.10,
Fenster-X und vollständige Sicherung einschließlich INI. Der Downloadordner
stimmt mit allen neun Dateien im ZIP überein. Beide Word-Handbücher
entsprechen den Originalen und der geprüften Seitenvorschau (8 und 10 Seiten).

Der [Jahreslauf 2026](TESTSPEZIFIKATION.md) im Python-Stand ist bestanden.
ANA importierte die angepasste Verbrauch_2026_anon.csv ohne Vorverarbeitung.
Alle 73 Jahresendstände, Abrechnungen und Rückvergütungen stimmten mit
den Kontrollwerten überein. Beide Stapel erreichten 100 %. Je Stapel
bestanden 73 DOCX und 73 PDF die technische Prüfung. Keine OLE-Fehler
oder Ausnahme beim Schließen. Die Originaldaten blieben unverändert.
Auch die Referenzprüfung und die Syntaxprüfung der Tests bestanden.

Für die Rückvergütung wurde nur in der Testkopie die Vorlage 2024 verwendet.
Wortlaut und Layout für 2026 sind damit nicht freigegeben.

Weitere PDF-Ausgaben im Python-Stand geprüft. Rückvergütung mit einem
lokalen Beispieldatensatz über die Oberfläche berechnet, gespeichert und
mit Word in PDF konvertiert. Kein OLE- oder atexit-Fehler im Protokoll.
Zwei weitere Stapel mit jeweils fünf fiktiven Dokumenten, relativen Pfaden
und Umlauten bestanden einschließlich PDF-Text und Fortschritt. Die
PDF-Zusammenführung mit pypdf sowie die separaten DOCX-Ausgaben für
Mitgliederlisten und Serienbriefe bestanden die lokalen Vergleichstests.

Regulärer Praxislauf über die Oberfläche mit neutraler Test-INI und lokaler
Beispieldatenkopie bestanden. 73 neue Abrechnungs-PDFs mit lesbaren Seiten,
Programmende ohne OLE- oder atexit-Fehlermeldung. Originale unverändert.
Beide Word-Exporte zusätzlich mit relativen Pfaden und Umlauten geprüft.
Prozesswechsel, Wiederholung, 20 Word-Fehlerfälle, Exportsteuerung, Startanzeige,
Dokumentvergleich, Referenz und Syntax bestanden. Keine neue EXE geprüft.

Nach dem vollständigen Fehlerbild wurde ein spätes interrupt_main() in der
Windows-Konsolenabfrage von Colorama simuliert. Die echte atexit-Funktion
meldete ohne Schutz KeyboardInterrupt in reset_all und lief mit Schutz
fehlerfrei durch. Ein Abbruch im Betrieb und die Abrechnungsreferenz
wurden erneut erfolgreich geprüft. Zwei anschließende Starts mit einer
lokalen Datenkopie endeten über Fenster-X mit Exitcode 0 ohne Traceback.

Vollsicherung mit lokalen Beispieldaten und Abrechnungsreferenz bestanden.
Fehlender Ordner beim Beenden, deaktivierte Automatik und fehlendes Ziel im
Hintergrundthread geprüft. Kein Verzeichnis angelegt. Den Windows-Dialog
simuliert und Pfad, einmaligen Aufruf und OK-Schaltfläche kontrolliert.

# Freigabe 2.09.00 – 31.12.2026

Alle 33 Freigabeprüfungen und Syntaxprüfung bestanden. Vollständiger lokaler
Praxislauf mit Referenzvergleich, Word-/PDF-Erstellung, manueller Sicherung
und Wochenfrist erfolgreich. Originale unverändert, Testprozesse beendet.

Die signierte EXE aus dem ZIP bestand die Ordnerwahl mit Abbruch, den
maximierten Start und drei Schließläufe mit Exitcode 0. Die erste Sicherung
enthielt die erwarteten Dateien und INI, die beiden Folgeläufe ließen sie
unverändert. Alle sieben Dateien des Downloadordners stimmen mit dem ZIP überein.

Zertifikatsfingerabdruck, Gültigkeit, CMS-Signatur und SHA-256 der EXE vor
und nach dem Verpacken bestätigt. Die unsignierte Vorversion und eine um
ein Byte veränderte Testkopie wurden abgelehnt. Windows meldet einen nicht
vertrauenswürdigen Stamm für das selbstsignierte Zertifikat „ANA Software“.
Eine SmartScreen-Warnung bleibt möglich. Keine Vertrauensspeicher geändert.

## Vorprüfungen zum Programmende

Verspätetes Stoppsignal und Unterbrechung im Betrieb simuliert. Startanzeige,
Abrechnungsreferenz und Vollsicherung bestanden. Lokale Test-EXE dreimal über
Fenster-X mit Exitcode 0 beendet, einmal mit neuer Sicherung und zweimal mit
aktueller Sicherung. Der genaue Zeitpunkt des ursprünglichen Fehlers ließ sich
nicht erzwingen. Keine Codesignatur oder neue Veröffentlichung.

# Freigabe 2.08.00 – 31.12.2026

Alle 33 Freigabeprüfungen und Syntaxprüfung bestanden. Im vollständigen
Praxislauf bestanden Druckschaltflächen, Buchungsmanagement, Statistik,
Einstellungen, Abrechnungsreferenz, Word-/PDF-Erstellung und manuelle ZIP
mit anschließender Wochenfrist. Originaldaten unverändert, Testprozesse beendet.
Vorherige Abbrüche betrafen den Strukturvergleich der Startsicherung, den
Reiterwechsel und die alte Beschriftung der Sicherungsoption.

Die EXE aus dem geprüften ZIP bestand Ordnerwahl mit Abbruch, maximierten
Start als 2.08 mit Datenkopie und automatische Sicherung beim Schließen.
Verwaltete Dateien und INI stimmten mit der Kopie überein. Kein physischer Druck.

## Vorprüfungen

31.12.2026 – Druckmanagement und lokale Abrechnungsreferenz bestanden.
50 Kontrollkästchen umgeschaltet, Abbruch während der simulierten Übergabe
und der 60-Sekunden-Pause geprüft. Windows hat im Hilfsprozess eine unbekannte
Aktion erwartungsgemäß mit 1155 abgelehnt. Kein OLE-Fehler im Test.
Originalfehler nicht reproduziert, kein echter DOCX-/PDF-Druck oder EXE-Test.

31.12.2026 – Sicherung mit lokalen Beispieldaten, Startanzeige, Ausfallsicherheit
und Syntax der Oberfläche bestanden. WinError 5 simuliert, nach zwei Sperren
Kopie vollständig, bei Dauersperre bisheriger Bestand erhalten. Kein Live-Test
mit Synology Drive oder Sichttest des neuen Fehlerdialogs.

Am 31.12.2026 bestanden der simulierte Stapeldruck mit Fortschrittswerten,
Dateinamen, Pause und Fehlerfall sowie die lokale Abrechnungsreferenz.
Keine Sichtprüfung und kein physischer Ausdruck.

Nach Ergänzung des Downloads-Startordners bestanden Druckmanagement,
Werkzeuge und Dateihilfen erneut. Der simulierte Ordnerdialog prüft beide
Fälle mit und ohne Downloads-Ordner. Keine visuelle Dialogprüfung.

Alle 33 Prüfungen und die Syntaxprüfung bestanden im Wiederholungslauf.
ZIP mit lokaler Beispieldatenkopie geprüft, einschließlich Ordnerauswahl,
Wiederherstellung und Wochenfrist. Drucktest nach Korrektur des NiceGUI-
Testkontexts bestanden. Windows-Druckerliste real abgefragt, Druckübergaben
und Wartezeit simuliert. Kein Papierdruck, kein separater Word-Praxislauf
und kein EXE-Bau für diesen Stand.

# Freigabe 2.07.00 – 26.12.2026

Für 2.07.00 bestanden alle 32 Freigabeprüfungen, die Syntaxprüfung und der
reguläre Praxislauf mit lokaler Datenkopie. Der Lauf umfasste Buchungsmanagement,
Statistiken, Einstellungen, Referenzabrechnung, Word- und PDF-Erzeugung sowie
manuelle und automatische Vollsicherung. Der Originalbestand blieb unverändert.
Test-App, Fenster und Testbrowser wurden vollständig beendet.

Serienbrief (26.12.): Lokaler Test mit 89 Briefen bestanden. Reihenfolge,
Absatztexte, Fettdruck und Abschnittswechsel ab dem zweiten Brief sowie
Fortschritt bis 100 % geprüft. Mitgliedervergleich und Buttonprüfung bestanden.
Keine visuelle Kontrolle in Word oder im laufenden Dialog für diese Änderung.

Windows-Paket 2.07.00 bestanden. Mit neutraler INI erschienen Hinweis und
Ordnerwahl. Ein Abbruch ließ die INI unverändert und legte keine Datenordner an.
Mit lokaler Datenkopie startete die EXE maximiert mit Version 2.07. Schließen
über das Fenster-X, Fortschritt, vollständige ZIP-Sicherung einschließlich INI
und Prozessende bestanden. Alle acht Dateien des Downloadordners stimmen
per SHA-256 mit dem geprüften ZIP überein.

## Frühere Prüfungen vor dem Paketbau am 26.12.2026

Nach Umstellung der Pfadwahl auf die erste Position wurde der vollständige Praxislauf
einschließlich Reihenfolge und beider Sicherungsarten erneut bestanden.

Alle 32 gebündelten Prüfungen und die Syntaxprüfung bestanden. Der vollständige
Praxislauf mit einer lokalen Kopie bestand einschließlich Doppelklick im Mitgliederraster,
Symbol und Beschriftung der Buchungsvorlagen, Einstellungsdialog, Abrechnungsreferenz,
Word/PDF, relativem Sicherungsziel und gespeicherter Mindestanzahl 3. Manuelle und
automatische ZIP-Sicherung beim Schließen vollständig. Originalbestand unverändert.

Der Ordnerdialog wurde mit simulierter Auswahl und Abbruch geprüft. Die Aufbewahrung
wurde mit eigenen und fremden Archiven beiderseits der Wochenfrist geprüft.
Keine neue EXE erstellt oder getestet. Die erste parallele Prozessprüfung wurde durch
die Startsperre blockiert. Im ersten Praxislauf erwartete der Test alle Kontrollkästchen
aktiv. Nach expliziter Auswahl der neuen Option liefen beide Prüfungen nacheinander durch.

# Quellbuild 2.06.02 – 17.11.2026

Alle 32 gebündelten Prüfungen und die Syntaxprüfung waren erfolgreich. Die Buildnummer ist die einzige Codeänderung seit dem unten dokumentierten regulären Praxislauf. Der Praxislauf nutzte die reguläre Word-Anbindung und ausschließlich lokale Beispieldaten.

## Gebündelte Prüfungen

<!-- Änderung für v2: Nur Prüfstatus veröffentlichen, keine Beispieldaten. -->

Stand: 17.11.2026

Umgebung: Windows, Python 3.13.5.

- Buchungsmanagement aus PDF-Kontoauszügen: bestanden.
- Vollsicherung als ZIP: bestanden.
- Verbrauchsstatistik aus Jahresabrechnungen: bestanden.
- Serienbrief-Fettformatierung: bestanden.
- PDF-Fortschritt im Button: bestanden.
- Startanzeige und Ladefolge: bestanden.
- Änderungsprotokoll für Daten und Einstellungen: bestanden.
- Exportoberfläche bei Fehlern: bestanden.
- Word-Fehlerbereinigung: bestanden.
- Ausfallsicherheit von CSV und Sicherungen: bestanden.
- Mitgliederaktualisierung gegen Original: bestanden.
- CSV-Speicherhilfe gegen Original: bestanden.
- Datenbankzugriffe gegen Original: bestanden.
- Datenaufbereitung gegen Original: bestanden.
- Sicherung gegen Original: bestanden.
- Buchungsexport-Bedienung gegen Original: bestanden.
- Statistik gegen Original: bestanden.
- Changelog-Anzeige gegen Original: bestanden.
- Einstellungsansicht gegen Original: bestanden.
- Werkzeuge gegen Original: bestanden.
- Kontodatenansicht gegen Original: bestanden.
- Mitgliederansicht gegen Original: bestanden.
- Abnehmeransicht gegen Original: bestanden.
- Zähleransicht gegen Original: bestanden.
- Testprozesse und Startsperre: bestanden.
- Abschlagsansicht gegen Original: bestanden.
- Jahresabrechnung gegen Referenz: bestanden.
- Berechnung und Abbruchbedingungen: bestanden.
- Rückvergütung gegen Referenz: bestanden.
- Buchungs-CSV und freigegebene Fehlerkorrekturen: bestanden.
- Dateien, INI, Pfade und Strukturvergleich: bestanden.
- Dokumentfelder und simulierte Dokumentaufrufe: bestanden.
- Syntax aller Python-Dateien: bestanden.

## Praxisprüfungen

<!-- Änderung für v2: Nur Prüfstatus veröffentlichen, keine Beispieldaten. -->

Stand: 17.11.2026

<!-- Änderung: Statistiknavigation im lokalen Praxislauf geprüft. -->
Die Statistik startet mit zwei Symbolreitern direkt über dem Inhalt. Beide
Ansichten und der Verbraucherwechsel wurden mit lokalen Beispieldaten geprüft.
Die separate Verbrauchsstatistik-Referenzprüfung und der vollständige reguläre
Praxislauf einschließlich Word/PDF, ZIP-Sicherung und Fenster-X bestanden. Im
ersten Lauf war der Einstellungsdialog nach dem Zurücksetzen der Browsergröße
nicht mehr auffindbar. Der Test klickt nun vor dem Zurücksetzen auf „Abbrechen“.
Die Original-Beispieldaten blieben unverändert. Testprozesse wurden beendet.

<!-- Änderung: Datum ohne Umbruch, Aktivhaken und TAN-Bereinigung mit lokalen Beispielen geprüft. -->
Arbeitsstand nach 2.06.01: Alle 32 Gesamtprüfungen und Syntaxprüfung erfolgreich.
Erweiterte Zweckanzeige für Secure, SecureGo/Plus, VR-SecureGo sowie TAN,
chipTAN, photoTAN, push-TAN, mobile TAN und Sm@rt-TAN plus geprüft. Andere Wörter
wie Tankstelle und Standard bleiben unverändert.
Vollständiger regulärer Praxislauf erfolgreich: Aktiv-Symbol tatsächlich check,
Datumszellen bei 1440/800/400 Pixeln einzeilig und ohne Textkürzung gemessen.
Sortierung, Filter, Aktivieren/Ausblenden, Einstellungen und alle bisherigen
Word-/PDF- und Sicherungsabläufe einschließlich Fenster-X ebenfalls erfolgreich.
73 neue Word-Paketinhalte und 73 PDF-Texte/Seitenzahlen identisch zum vorherigen
erfolgreichen Praxislauf. Originaldaten unverändert. Test-App/Fenster/Browser beendet.
Keine visuelle Dokumentprüfung, kein neuer Build, keine EXE und keine Veröffentlichung.

Umgebung: Windows, Python 3.13.5.

- Buchungsmanagement aus PDF-Kontoauszügen: bestanden.
- Vollsicherung als ZIP: bestanden.
- Verbrauchsstatistik aus Jahresabrechnungen: bestanden.
- Serienbrief-Fettformatierung: bestanden.
- PDF-Fortschritt im Button: bestanden.
- Startanzeige und Ladefolge: bestanden.
- Änderungsprotokoll für Daten und Einstellungen: bestanden.
- Exportoberfläche bei Fehlern: bestanden.
- Word-Fehlerbereinigung: bestanden.
- Ausfallsicherheit von CSV und Sicherungen: bestanden.
- Mitgliederaktualisierung gegen Original: bestanden.
- CSV-Speicherhilfe gegen Original: bestanden.
- Datenbankzugriffe gegen Original: bestanden.
- Datenaufbereitung gegen Original: bestanden.
- Sicherung gegen Original: bestanden.
- Buchungsexport-Bedienung gegen Original: bestanden.
- Statistik gegen Original: bestanden.
- Changelog-Anzeige gegen Original: bestanden.
- Einstellungsansicht gegen Original: bestanden.
- Werkzeuge gegen Original: bestanden.
- Kontodatenansicht gegen Original: bestanden.
- Mitgliederansicht gegen Original: bestanden.
- Abnehmeransicht gegen Original: bestanden.
- Zähleransicht gegen Original: bestanden.
- Testprozesse und Startsperre: bestanden.
- Abschlagsansicht gegen Original: bestanden.
- Jahresabrechnung gegen Referenz: bestanden.
- Berechnung und Abbruchbedingungen: bestanden.
- Rückvergütung gegen Referenz: bestanden.
- Buchungs-CSV und freigegebene Fehlerkorrekturen: bestanden.
- Dateien, INI, Pfade und Strukturvergleich: bestanden.
- Dokumentfelder und simulierte Dokumentaufrufe: bestanden.
- Syntax aller Python-Dateien: bestanden.

Bereits durchgeführte Praxistests: Jahresabrechnung und Rückvergütung über die
Oberfläche berechnet, gespeichert und als echte Word-/PDF-Dateien erzeugt.
Dafür wurden isolierte lokale Datenkopien verwendet. Am 06.11.2026 wurde
der vollständige Rückvergütungs-Dokumentlauf mit 73 Word-Dateien und 73
lesbaren PDFs bestanden; CSV-Referenz und Originalbestand wurden geprüft.
Eine visuelle Dokumentprüfung fand aus
Datenschutzgründen nicht im KI-Kontext statt.

Am 06.11.2026 wurde auch der vollständige Abrechnungslauf nach der
Auslagerung der Oberfläche bestanden: 73 Word-Dateien und 73 lesbare PDFs.
CSV-Referenz und unveränderter Originalbestand wurden geprüft. Gegenüber
dem unmittelbar vorherigen Lauf sind Word-Paketinhalte, PDF-Seitenzahlen
und extrahierte PDF-Texte identisch. Keine visuelle Layoutprüfung.

Version 2.031: Abschlagsspalten, Bearbeiten, Upload und CSV-Speicherung
wurden mit lokalen Beispieldaten gegen das Original geprüft. Der Strukturvergleich
bestätigt alle verschobenen Methoden und die verbliebenen Einstiegspunkte.
Die echte Abschlagstabelle und der anschließende vollständige Abrechnungslauf
wurden am 06.11.2026 mit einer isolierten Datenkopie geprüft: CSV-Referenz
identisch, 73 neue Word-Dateien und 73 lesbare PDFs, Originalbestand unverändert.
Bearbeiten und Speichern der Abschläge wurden über gebundene Methoden geprüft;
im Browser wurde die Tabellenanzeige geprüft. Keine visuelle Dokumentprüfung.
Für 2.031 wurde keine neue Windows-EXE erstellt oder geprüft.

Version 2.032: Windows-Prozessgruppe und Startsperre mit echten Unterprozessen
geprüft. Auch ein nach dem Elternprozess weiterlaufendes Kind wurde nach Erfolg
und simuliertem Testfehler beendet; ein konkurrierender Teststart wurde blockiert.
Vollständiger Beispieldaten-Praxislauf am 06.11.2026 bestanden: Abschlagstabelle,
Abrechnung, CSV-Referenz, 73 neue Word-Dateien und 73 lesbare PDFs.
Original-Beispieldaten unverändert. Während des Laufs genau ein ANA-Testhauptprozess
und ein Fensterprozess bestätigt; anschließend null ANA-Prozesse und null Testbrowser.
Frühere Angaben zur vollständigen Fensterbereinigung waren unzutreffend und sind
mit diesem Stand korrigiert. Keine neue EXE; keine visuelle Dokumentprüfung.

Version 2.033: Alle ausgelagerten Zählermethoden und Adapter strukturell
gegen das Original geprüft. Gebundene Methoden mit lokalen Beispieldaten
für Import, Sortierung, Bearbeitung, Korrekturdialoge und CSV-Speicherung
verglichen. Visualisierungsimport einschließlich Zählerwechsel und
Formatabweisung geprüft. Echtes Zählerregister und vollständige Abrechnung
am 06.11.2026 mit isolierter Datenkopie bestanden: CSV-Referenz identisch,
73 neue Word-Dateien und 73 lesbare PDFs; Originalbestand per SHA256 unverändert.
Gegenüber dem vorherigen Praxislauf: alle Word-Paketinhalte sowie PDF-Seitenzahlen
und extrahierten Texte identisch.
Test-App, Fenster und Testbrowser vollständig beendet. Keine neue EXE.
Keine visuelle Dokumentprüfung im Modellkontext.

Version 2.034: Alle acht ausgelagerten Abnehmermethoden und Adapter gegen
das Original strukturell geprüft. Gebundene Methoden mit lokalen Beispieldaten
für Spalten, Bearbeiten einschließlich Nullwerten und Abschlagsänderung,
CSV-Speicherung, Upload und Formatabweisung verglichen.
Echtes Abnehmerregister und vollständiger Abrechnungslauf am 08.11.2026
mit isolierter Datenkopie bestanden: CSV-Referenz identisch, 73 neue Word-Dateien
und 73 lesbare PDFs; Originalbestand per SHA256 unverändert.
Gegenüber 2.033: Word-Paketinhalte, PDF-Seitenzahlen und Texte identisch.
Test-App, Fenster und Testbrowser vollständig beendet. Keine neue EXE.
Keine visuelle Dokumentprüfung. Eine vorzeitig neben dem Praxislauf gestartete
Prozessprüfung wurde von der Startsperre blockiert; die abschließende gebündelte
Freigabeprüfung erfolgte nach Ende des Praxislaufs.

Version 2.035: Alle 22 Mitgliedermethoden und Adapter einschließlich
asynchroner Abläufe und verschachtelter Dialogfunktionen strukturell gegen
das Original geprüft. Gebundene Methoden für Filter, Sortierungen, Auswahl,
Upload/Formatabweisung, Speichern, CSV-Export und beide Word-Mitgliederlisten
mit lokalen Beispieldaten verglichen. Bei lückenhaften Wartungsspalten bleibt
der bereits im Original vorhandene KeyError unverändert; dies wurde verglichen.
Die Auslagerung behebt diesen bestehenden Daten-/Filterfehler nicht.
Echtes Mitgliederregister und vollständige Abrechnung am 08.11.2026 mit
isolierter Datenkopie bestanden: CSV-Referenz identisch, 73 neue Word-Dateien
und 73 lesbare PDFs. Originalbestand per SHA256 unverändert.
Gegenüber 2.034: Word-Paketinhalte, PDF-Seitenzahlen und Texte identisch.
Test-App, Fenster und Testbrowser vollständig beendet. Keine neue EXE.
Keine visuelle Dokumentprüfung im Modellkontext. Bearbeitungs-, Wartungs-
und Serienbriefdialoge strukturell geprüft; kein vollständiger interaktiver
Durchlauf aller Dialogkombinationen. Erster App-Start wegen fehlender
Hilfsimporte fehlgeschlagen; nach Korrektur vollständiger Praxislauf bestanden.

Version 2.036: Alle acht ausgelagerten Kontodatenmethoden und Adapter
strukturell gegen das Original geprüft. Gebundene Methoden mit lokalen
Beispieldaten für Spalten, Freitext-/Datumsänderung, leere Eingabe, gültige
und ungültige IBAN, Laden, byteidentische CSV-Speicherung und Upload verglichen.
Ungeeignete Uploadformate lösen weiterhin denselben Fehler wie im Original aus.
Buchungs-CSV-Referenzprüfung verwendet die echte gebundene Kontolademethode.
Register Buchungsvorlagen mit echter Kontodatentabelle und vollständiger
Abrechnung am 08.11.2026 mit isolierter Datenkopie bestanden: CSV-Referenz
identisch, 73 neue Word-Dateien und 73 lesbare PDFs. Originalbestand per
SHA256 unverändert. Gegenüber 2.035: Word-Paketinhalte, PDF-Seitenzahlen
und Texte identisch. Test-App, Fenster und Browser vollständig beendet.
Erster Praxisversuch wegen falscher Registerbezeichnung im Test gescheitert;
korrigierter vollständiger Lauf bestanden. Keine neue Windows-EXE.
Keine visuelle Dokumentprüfung im Modellkontext. Bearbeitung und Import
über gebundene Methoden geprüft; im Browser wurde die Tabellenanzeige geprüft.

Version 2.037: Alle sechs Werkzeugmethoden samt drei asynchronen
Ordnerauswahlen und Adaptern strukturell gegen das Original geprüft.
Gebundene Methoden mit lokalen PDF-Beispieldateien verglichen: Ordnerwahl
und Abbruch, fehlende Ordner, leere Eingabeordner, ID-Ermittlung, fehlende
und mehrfache Zuordnungen, Hinweise und Fortschritt. Zusammengefügte PDFs
bytegleich zum Original; Seitenzahl, Seitenreihenfolge und Texte bestätigt.
Native Ordnerdialoge wurden durch lokale Testantworten ersetzt.
Echtes Tools-Register und vollständige Abrechnung am 08.11.2026 mit isolierter
Datenkopie bestanden: CSV-Referenz identisch, 73 neue Word-Dateien und 73
lesbare PDFs. Originalbestand per SHA256 unverändert. Gegenüber 2.036:
Word-Paketinhalte, PDF-Seitenzahlen und Texte identisch. Test-App, Fenster
und Browser vollständig beendet. Keine neue Windows-EXE.
Keine visuelle Dokumentprüfung im Modellkontext. PDF-Zusammenfügen über
gebundene Methoden geprüft; im Browser die Werkzeugeanzeige geprüft.

Version 2.038: Alle vier Einstellungsmethoden und Adapter einschließlich
asynchroner Ordnerwahl strukturell gegen Original geprüft. Gebundene Methoden
mit lokalen Konfigurationskopien verglichen: bytegleiche Anwendungs- und
Betreiber-INI, unveränderter/geänderter/leerer Arbeitsordner, Neustartnachfrage,
Dialogabschluss, erneuter Ladeaufruf, Standard-Rücksetzung, Ordnerwahl und Abbruch.
Originalkonfigurationen unverändert. Native Ordnerdialoge durch Testantworten
ersetzt; tatsächliches Herunterfahren nach Arbeitsordnerwechsel nicht ausgeführt.
Echter Einstellungsdialog geöffnet und abgebrochen; vollständige Abrechnung
am 08.11.2026 mit isolierter Datenkopie bestanden: CSV-Referenz identisch,
73 neue Word-Dateien und 73 lesbare PDFs. Originalbestand per SHA256 unverändert.
Gegenüber 2.037: Word-Paketinhalte, PDF-Seitenzahlen und Texte identisch.
Test-App, Fenster und Browser vollständig beendet. Erster Dialogtest startete
zu früh; nach Warten auf den Button vollständiger Praxislauf bestanden.
Keine neue Windows-EXE; keine visuelle Dokumentprüfung im Modellkontext.

Version 2.039: Alle drei Changelog-Anzeigemethoden und Adapter strukturell
gegen Original geprüft. Schreibfunktionen unverändert. Gebundene Methoden für
alle acht Filter sowie Filter ohne Treffer, fehlende/leere Protokolldateien
und Markdown-Zeilenumbrüche gegen Original verglichen. Aktualisierung nach
beiden Schreibfunktionen geprüft; Protokolldateien bei festen Zeitstempeln
bytegleich. Die Beispieldaten enthalten kein Changelog; Prüfeinträge wurden
ausschließlich lokal aus Beispielmitgliederdaten abgeleitet.
Echtes Changelog-Register mit Filteranzeige und vollständige Abrechnung am
08.11.2026 mit isolierter Datenkopie bestanden: CSV-Referenz identisch,
73 neue Word-Dateien und 73 lesbare PDFs. Originalbestand per SHA256 unverändert.
Gegenüber 2.038: Word-Paketinhalte, PDF-Seitenzahlen und Texte identisch.
Test-App, Fenster und Browser vollständig beendet. Filterinhalte über gebundene
Methoden geprüft; im Browser die Register- und Filteranzeige geprüft.
Keine neue Windows-EXE; keine visuelle Dokumentprüfung im Modellkontext.

Version 2.040: Alle fünf Statistikmethoden und Adapter strukturell gegen
Original geprüft. Gebundene Methoden mit lokalen Beispielabrechnungen für
Abnehmerauswahl, Vergleichswerte, fehlende Auswahl/Spalten und CSV-Laden
verglichen. Zusätzlich gefundene Werte mit expliziten Text-Identen aus denselben
lokalen Daten geprüft; dies ändert nicht die bisherige Pandas-Typbehandlung.
Erzeugte Plotly-Figuren und Update-Aufrufe gegen Original verglichen.
Bestehende Einschränkung unverändert: Die neu erzeugte Figur wird vom bisherigen
Code nicht dem Plot zugewiesen; numerisch gelesene Identen können am Textvergleich
vorbeigehen. Keine Korrektur oder Aktivierung des Statistikregisters.
Normaler vollständiger Praxislauf am 08.11.2026 ohne Statistikaktivierung
bestanden: CSV-Referenz identisch, 73 neue Word-Dateien und 73 lesbare PDFs.
Originalbestand per SHA256 unverändert. Gegenüber 2.039: Word-Paketinhalte,
PDF-Seitenzahlen und Texte identisch. Test-App, Fenster und Browser beendet.
Keine interaktive Statistikprüfung und keine visuelle Diagramm-/Dokumentprüfung.
Keine neue Windows-EXE erstellt.

Zurückgezogene Version 2.041 (historischer Prüfstand): Alle sieben Buchungsexport-Bedienmethoden und Adapter einschließlich
asynchroner Speicherdialoge strukturell gegen Original geprüft. Alle 17 gebündelten
Prüfungen und Syntaxprüfung bestanden. Sämtliche lokalen CSV-Referenzfälle über
echte gebundene Bedienmethoden bytegleich; freigegebene Fehlerkorrekturen bestätigt.
Jahreslisten, fehlende/vollständige Auswahl, Dateinamensvorgaben, Speichern und
Abbruch gegen Original verglichen. Native Dateidialoge durch Testantworten ersetzt.
Echtes Buchungsvorlagenregister, Berechnung und CSV-Referenz bestanden. Vollständiger
Praxislauf mit isolierter Word-Testinstanz bestanden: 73 neue Word-Dateien und 73
lesbare PDFs. Originalbestand per SHA256 unverändert. Gegenüber 2.040 sind sämtliche
Word-Paketinhalte, PDF-Seitenzahlen und Texte identisch. App, Fenster und Browser beendet.
Prüfgrenze: Die vorhandene, vor Testbeginn gestartete Word-Sitzung wies COM-Aufrufe
als beschäftigt zurück (RPC_E_CALL_REJECTED); zwei normale Praxisversuche scheiterten
mit AttributeError: Open.SaveAs und wurden abgebrochen. Die Benutzersitzung wurde
nicht beendet. Nur im lokalen Praxisstarteinstieg wurde die Word-Beschaffung durch
DispatchEx ersetzt, um eine eigene Prozess-ID zu erhalten. Der Programmcode und der
Konvertierungsablauf bleiben unverändert. Ein erster isolierter Versuch scheiterte
am Hwnd-Zugriff der Testhilfe; nach Prozess-ID-Erfassung ohne Hwnd erfolgreich.
Die reguläre Word-Anbindung wurde in dieser Sitzung nicht vollständig erfolgreich
geprüft; der erfolgreiche Dokumentlauf gilt für die isolierte Testinstanz.
Keine neue Windows-EXE; keine visuelle Dokumentprüfung im Modellkontext.


Version 2.042: Erneute Buchungsexport-Auslagerung nach Rücknahme von 2.041.
Alle sieben Bedienmethoden und Adapter strukturell gegen Original geprüft.
Alle lokalen CSV-Referenzfälle bytegleich; freigegebene Fehlerkorrekturen bestätigt.
Jahreslisten, fehlende/vollständige Auswahl, Dateinamensvorgaben, Speichern und
Abbruch über echte gebundene Methoden mit lokalen Beispieldaten gegen Original verglichen.
Native Dateidialoge wurden im Methodentest durch lokale Testantworten ersetzt.
Vollständiger REGULÄRER Praxislauf am 08.11.2026 erfolgreich: Buchungsvorlagenregister,
Berechnung und CSV-Referenz, 73 neue Word-Dateien und 73 lesbare PDFs. Die normale
Word-Beschaffung über Dispatch wurde unverändert verwendet, ohne DispatchEx-Ersatz
oder isolierten Word-Starteinstieg. Originalbestand per SHA256 unverändert.
Gegenüber 2.040: sämtliche Word-Paketinhalte, PDF-Seitenzahlen und Texte identisch.
Test-App, Fenster und Browser beendet. Die frühere reguläre Word-Blockierung trat
in diesem Lauf nicht auf. Keine dauerhafte Fehlerbehebung der Word-Umgebung behauptet.
Version 2.041 bleibt zurückgezogen; damalige isolierte Tests sind kein Ersatz für
diesen regulären Lauf. Kein neues Windows-EXE-Paket, keine visuelle Dokumentprüfung.


Version 2.043: Alle vier Sicherungs-/Protokollfunktionen, Adapter und frühe
Initialisierung strukturell gegen Original geprüft. Lokale Beispieldatenkopien:
fehlende/leere Datenbank, Dateien mit copy2-Metadaten, Unterordner, neun neueste
Sicherungsordner, abweichende Höchstzahl und fremde Dateien gegen Original geprüft.
Identische Zeitstempel einschließlich bestehendem FileExistsError bei erneutem
Unterordner-Kopieren verglichen. Pfadwechsel mit derselben Hilfsinstanz geprüft.
Erster Testfehler durch unterschiedliche Zeiten künstlicher Testdateien behoben;
keine dafür erforderliche Änderung des Anwendungscodes. Protokollschreiben über
echte ausgelagerte Methoden bytegleich, anschließende Anzeige unverändert.
Regulärer vollständiger Praxislauf am 08.11.2026 bestanden: Buchungsvorlagenregister,
Berechnung, CSV-Referenz, 73 neue Word-Dateien und 73 lesbare PDFs. Normales Dispatch
ohne isolierten Word-Ersatz. Originalbestand unverändert. Gegen 2.042: sämtliche
Word-Paketinhalte, PDF-Seitenzahlen und PDF-Texte identisch. Test-App, Fenster und
Browser beendet; unabhängige Abfrage: keine ANA- und Word-Prozesse vorhanden.
Keine neue EXE und keine visuelle Dokumentprüfung.

Version 2.044: Fünf unveränderte Funktionen zur Datenaufbereitung ausgelagert.
Funktionskörper und vollständige direkte Importliste strukturell gegen Original
geprüft. Referenz- und Buchungsläufe verwenden echte importierte Funktionen.
Neuer Vergleich mit lokalen Beispieldaten und Sonderfällen für Rückgabewerte,
Eingabemutationen, Rückgabeidentität und bisherige Fehler bestanden.
Alle 19 Freigabeprüfungen und Syntaxprüfung bestanden. Regulärer vollständiger
Praxislauf am 08.11.2026: Buchungsvorlagenregister, Berechnung, CSV-Referenz,
73 neue Word-Dateien und 73 lesbare PDFs. Normales Dispatch ohne isolierten
Word-Ersatz. Original-Beispieldaten unverändert. Gegen 2.043: Word-Paketinhalte,
PDF-Seitenzahlen und PDF-Texte identisch. Test-App, Fenster und Browser beendet.
Unabhängige Prozessabfrage bestätigt null ANA-, Word- und Testbrowserprozesse.
Keine neue EXE, keine visuelle Dokumentprüfung. Versionsanzeige mit zwei
Nachkommastellen bleibt unverändert; dies ist keine Korrektur dieses Anzeigefehlers.

Version 2.045: Zwei Datenbankzugriffe unverändert in DatenbankZugriff
im bestehenden Datenhaltungsmodul ausgelagert. Körper, Adapter, Initialisierung
und Importe strukturell gegen Original geprüft. Buchungsreferenz verwendet
den echten ausgelagerten Datenbankleser. Lokale Beispielkopien für Lesen,
bytegleiches Schreiben, Eingabemutationen, Reihenfolge der sechs Ordneranlagen,
Pfadwechsel mit derselben Instanz, fehlende/leere Dateien und bestehende Fehler
bei leerer Tabelle und falschem Zieltyp gegen Original geprüft.
Alle 20 Freigabeprüfungen und Syntaxprüfung bestanden. Regulärer vollständiger
Praxislauf am 08.11.2026: Buchungsvorlagenregister, Berechnung, CSV-Referenz,
73 neue Word-Dateien und 73 lesbare PDFs. Normale Word-Anbindung ohne isolierten
Ersatz. Originalbestand unverändert. Gegen 2.044: Word-Paketinhalte, PDF-Seitenzahlen
und PDF-Texte identisch. App, Fenster und Browser beendet. Unabhängige Abfrage:
null ANA-, Word- und Testbrowserprozesse. Keine neue EXE, keine visuelle
Dokumentprüfung. Versionsanzeige mit zwei Nachkommastellen bleibt unverändert.

Version 2.046: Gemeinsame asynchrone CSV-Speicherung unverändert in ExportHilfe
ausgelagert. Vollständiger Strukturvergleich von Methode, Adapter, Import und
Initialisierung bestanden. Lokale Beispieldaten und Sonderfälle: bytegleiche
CSV-Dateien, unveränderte Eingaben, gleiche Dialogargumente und Benachrichtigungen,
Abbruch sowie bisherige Fehler bei leerer Tabelle, falschem Zieltyp und Dialogfehler.
Native Dateidialoge im Vergleich durch lokale Testantworten ersetzt.
Alle 21 Freigabeprüfungen und Syntaxprüfung bestanden. Regulärer vollständiger
Praxislauf am 09.11.2026 mit normaler Word-Anbindung bestanden: Buchungsvorlagenregister,
Berechnung, CSV-Referenz, 73 neue Word-Dateien und 73 lesbare PDFs.
Original-Beispieldaten unverändert. Gegen 2.045: Word-Paketinhalte, PDF-Seitenzahlen
und PDF-Texte identisch. Test-App, Fenster und Browser vollständig beendet;
unabhängige Prozessabfrage bestätigt null ANA-, Word- und Testbrowserprozesse.
Keine neue Windows-EXE und keine visuelle Dokumentprüfung. Der bekannte
Versionsanzeigefehler mit zwei Nachkommastellen bleibt unverändert.

Version 2.047: Gemeinsame Mitgliederaktualisierung in DatenbankZugriff
ausgelagert. Strukturvergleich prüft vollständige Methode und Adapter;
nur globale Deklarationen entfallen bei den Anwendungszugriffen.
Lokale Beispieldaten und Sonderfälle für alle 16 Dateistatuskombinationen,
bytegleiche CSV-Dateien, Zeilenänderungen, Listenidentität, doppelte und
unterschiedlich typisierte IDs, fehlende Treffer und leere Daten bestanden.
Speicher-/Ladereihenfolge, erneutes Lesen aktueller Mitgliederwerte und
Abbruchverhalten bei Speicher-/Ladefehlern sowie fehlender Ident geprüft.
Alle 22 Freigabeprüfungen und Syntaxprüfung bestanden. Regulärer vollständiger
Praxislauf am 09.11.2026 mit normaler Word-Anbindung bestanden: Mitgliederregister
mit echter Tabellenanzeige, Berechnung, CSV-Referenz, 73 neue Word-Dateien
und 73 lesbare PDFs. Die Aktualisierung selbst wurde über den echten Adapter
und gebundene Methode mit lokalen Daten geprüft; im Browser die Mitgliederanzeige.
Original-Beispieldaten unverändert. Gegen 2.046: Word-Paketinhalte, PDF-Seitenzahlen
und PDF-Texte identisch. App, Fenster und Browser vollständig beendet;
unabhängige Prozessabfrage bestätigt null ANA-, Word- und Testbrowserprozesse.
Keine neue EXE, keine visuelle Dokumentprüfung. Bekannter Versionsanzeigefehler
mit zwei Nachkommastellen bleibt unverändert.

Version 2.048 bündelt die Startanzeige, erweiterte Änderungsprotokolle,
Exportfehlerbehandlung und sichere CSV-/Datenbankspeicherung und Sicherungen.
Am 10.11.2026 alle 27 Freigabeprüfungen und Syntaxprüfung bestanden.
Regulärer vollständiger Praxislauf mit normaler Word-Anbindung und echter
Startanzeige erfolgreich: 73 neue Word-/PDF-Paare, CSV-Referenz und
Originalbestand unverändert. Die Startanzeige schließt selbständig.
Keine neue EXE kompiliert oder geprüft. Bekannte zweistellige Formatierung
der Versionsanzeige bleibt erhalten; die Versionskonstante lautet 2.048.

Vorhandene Release-Archive werden nicht als Nachweis für nachträgliche Quelländerungen verwendet.
Separate Prüfungen der Verzeichnisumstellung sind in docs/STRUKTUR.md dokumentiert.
