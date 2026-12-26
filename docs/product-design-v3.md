# CourseCapture – Projektspezifikation V3 – Arbeitsentwurf

**Team** · Ferdinand Eibach, Lea Estermann, Justin Küchler


Die Projektspezifikation V3 baut auf der bisherigen Spezifikation und den durchgeführten Experimenten auf. Sie berücksichtigt die Rückmeldungen des Dozenten und ergänzt die funktionalen Anforderungen um den Architekturentwurf, die Schnittstellen und das geplante Vorgehen bei der Umsetzung und beim Testing.

V3 bildet die massgebende Grundlage für die Erstellung der KI-Ausgangsversion.

## Ausgangslage und Ziel

Wer an der Universität Luzern sein Semester plant, muss die einzelnen Kursbeschreibungen im Vorlesungsverzeichnis aufrufen und Termine, Uhrzeiten, Räume und Angaben zu Leistungsnachweisen in eigene Tools übertragen oder wiederholt nachschlagen. Bei der Auswahl mehrerer Kurse ist es besonders aufwendig, unregelmässige Termine und mögliche Überschneidungen zu überblicken.

CourseCapture soll diesen Aufwand reduzieren. Unser Ziel ist, dass alle drei Teammitglieder mit den Aufnahmen ihrer Kurse verschiedene Kombinationen durchspielen und die gewünschten Termine in ihren Kalender übernehmen können.

## Projektumfang

### Geplante Funktionen

1. **Aufnahmen hochladen.** Mehrere vollständige UniLU-Kursaufnahmen als PNG oder PDF einlesen, mit einem Kurs pro Datei. PDFs dürfen mehrere Seiten umfassen. Weitere Aufnahmen lassen sich während der laufenden Sitzung hinzufügen.

2. **Kursangaben und Termine erfassen.** Kurstitel, Semester, Dozierende, die unter «Kontakt» aufgeführten E-Mail-Adressen sowie die Angaben aus «Abschlussform / Credits» übernehmen. Für jeden unter «Termin/e» ausdrücklich aufgeführten Termin Datum, Beginn, Ende und Ort erfassen. Dazu gehören unregelmässige Termine, Raumwechsel, Online-Veranstaltungen und ausdrücklich bezeichnete Prüfungen. Aus dem «Turnus» werden keine zusätzlichen Termine abgeleitet.

3. **Übersicht und Quellenansicht anzeigen.** Kursangaben und Termine im Browser darstellen. Zu jedem Kurs lässt sich die zugehörige Aufnahme als Vorschau öffnen und mit den erfassten Angaben vergleichen.

4. **Angaben bearbeiten.** Kursangaben und Termine korrigieren oder für die eigene Planung anpassen. Eine Schaltfläche übernimmt die Änderungen für die Übersicht, die Datenvalidierung, die Konflikterkennung, die Credit-Berechnung und beide Exporte. Beim Wechsel zwischen Kursen bleiben übernommene Änderungen erhalten.

5. **Kurskombination zusammenstellen und Credits summieren.** Kurse für die Planung auswählen, abwählen und wieder auswählen sowie einzelne Termine ausschliessen. Jeder ausgewählte Kurs trägt einmal zur Credit-Summe bei. Einen eindeutigen Wert übernimmt die Anwendung automatisch, auch bei Dezimalwerten wie 4.5 Credits. Bei mehreren Optionen oder einem unklaren Wert können Studierende die Abschlussform mit der Quelle vergleichen und den zutreffenden Wert eintragen. 0 Credits sind ein gültiger Wert. Die Gesamtsumme erscheint, sobald für jeden ausgewählten Kurs ein eindeutiger Wert vorliegt.

6. **Angaben und Überschneidungen prüfen.** Auf unterschiedliche Semester der ausgewählten Kurse, fehlende Räume, fehlende Termine und ungültige Datums- oder Zeitangaben hinweisen. Für die Konflikterkennung und den Export braucht ein Termin ein gültiges Datum sowie einen Beginn und ein späteres Ende. Ungültige Termine bleiben sichtbar und werden bei der Konflikterkennung ausgelassen. Vor dem CSV- oder ICS-Export müssen Studierende solche Termine in ihrer Auswahl korrigieren oder ausschliessen. Fehlende Räume und unterschiedliche Semester verhindern den Export nicht.

   Per Schaltfläche werden Überschneidungen zwischen verschiedenen Kursen mit Kursnamen, Datum und überlappendem Zeitraum angezeigt. Bei Überschneidungen innerhalb eines Kurses nennt ein Hinweis die beiden betroffenen Termine anhand ihrer Nummern. So lassen sich etwa eine Vorlesung und eine gleichzeitig aufgeführte Prüfung gezielt mit der Quelle abgleichen. Beide Arten von Konflikten werden auch vor dem Kalenderexport für die aktuelle Auswahl angezeigt. Studierende können Überschneidungen bewusst in Kauf nehmen und beide gültigen Termine exportieren.

7. **Kursübersicht und Kalender exportieren.** Die ICS-Datei übernimmt die eingeschlossenen Termine der ausgewählten Kurse mit Kursname und Ort in Schweizer Ortszeit. Als Prüfung erkannte oder manuell gekennzeichnete Termine tragen im Kalender den Zusatz «Prüfung». Die optionale CSV enthält eine Zeile pro ausgewähltem Kurs mit den übernommenen Kursangaben und den eingeschlossenen Terminen. Datum, Beginn, Ende und Ort stehen pro Termin auf einer eigenen Zeile innerhalb derselben Zelle. Als Prüfung erkannte oder manuell gekennzeichnete Termine erhalten auch in der CSV den Zusatz «Prüfung».

### Abgrenzungen

Wir haben zunächst 19 UniLU-Kursaufnahmen als PDF gesichtet und anhand von vier unterschiedlichen Beispielen das typische Seitenlayout, relevante Felder und auffällige Varianten untersucht. Dazu gehören unregelmässige Termine, wechselnde Räume, überlappende Kurs- und Prüfungstermine sowie mehrere Credit-Optionen. Später haben wir die Sammlung um eine PNG-Aufnahme aus einem anderen Semester ergänzt. Damit können wir sowohl die Verarbeitung einer PNG-Datei als auch den Hinweis auf unterschiedliche Semester anhand einer echten Kursaufnahme testen. Die Auswahl hatte nicht zum Ziel, alle möglichen Edge Cases einer Vorlesungsverzeichnisseite zu erfassen. In der beiliegenden Capture Field Map sind Beobachtungen enthalten, die wir für die zentralen Funktionen unseres Projekts als relevant erachten. Einige davon wurden durch die 19 Kursaufnahmen identifiziert und einige davon waren uns auch bereits bekannt, unsere Erfahrungen sind also auch in diese Beobachtungen eingeflossen. Weitere Beobachtungen können sich während der Umsetzung, beim Testing und bei der Auseinandersetzung mit dem Code ergeben. Je nach Relevanz und Aufwand entscheiden wir, ob wir sie in der Anwendung berücksichtigen oder als Limitationen festhalten.

Wir verwenden somit vollständige, gut lesbare Aufnahmen des untersuchten Layouts
mit deutschen und englischen Inhalten. Entscheidend ist das Seitenlayout.
Die Fakultät allein ist kein Ausschlusskriterium. Die veröffentlichten Angaben
sind eine verlässliche Grundlage für die Planung, können zum Zeitpunkt der
Aufnahme aber noch unvollständig sein oder sich später ändern. Wir arbeiten also mit der pragmatischen Annahme, dass die Qualität der Informationen im Vorlesungsverzeichnis grundsätzlich gut ist und den aktuellen Informationsstand widerspiegelt. Die Aufnahme
bleibt eine Momentaufnahme. Das gilt insbesondere auch für Anmeldezahlen, welche wir nicht weiter berücksichtigen.
Kursbezogene Anmeldedaten bleiben in der Quelle, da das Vorlesungsverzeichnis selbst nicht der verlässlichste Ort ist, um diese Informationen zu erhalten.

Die Bearbeitung erfolgt in der laufenden Sitzung. Das Speichern und Wiederöffnen des Bearbeitungsstands und weitere [mögliche Ergänzungen](capture-field-map.md#potential-additions) liegen ausserhalb der geplanten Ausgangsversion.

Die Konfliktprüfung erfasst tatsächliche zeitliche Überschneidungen. Endet ein Termin genau zum Beginn eines anderen, besteht kein Konflikt. Anhand des angezeigten Orts können Studierende ihre Wegzeiten selbst einschätzen.

Für die Übersicht reicht die Abschlussform aus «Abschlussform / Credits».
Verbindliche Prüfungsdetails entnehmen Studierende üblicherweise den aktuellen
Kursinformationen. CourseCapture übernimmt ausdrückliche Prüfungskennzeichnungen
und erlaubt die manuelle Einordnung. Während der Prüfungsperiode
können parallel Vorlesungen anderer Kurse stattfinden. Eine pauschale Markierung
würde deshalb zusätzliche Prüfungsschritte verursachen und könnte reguläre
Termine fälschlich als Prüfungen erscheinen lassen.

Automatisch erkennbar sind beispielsweise ein fehlender Raum oder ein Ende
vor dem Beginn. Ein plausibel aussehender, aber falsch erkannter Raum oder ein
überlesener Einzeltermin könnte der Anwendung entgehen. Dafür ist der manuelle
Abgleich mit der Quelle vorgesehen.

## Systemkontext – System Context View

Studierende informieren sich im Vorlesungsverzeichnis der Universität Luzern über das Kursangebot und erstellen ganzseitige Aufnahmen der für sie interessanten Kursdetailseiten. Diese laden sie in CourseCapture hoch.

CourseCapture erfasst die relevanten Kursangaben und die zugehörigen Termine und stellt sie in einer gemeinsamen Übersicht dar. Studierende können die Angaben mit den ursprünglichen Aufnahmen vergleichen und bei Bedarf korrigieren oder für die eigene Planung anpassen.

Anschliessend können sie verschiedene Kurskombinationen ausprobieren, die daraus resultierenden Überschneidungen überprüfen und ihre Auswahl entsprechend überarbeiten. Während der Planung lassen sich jederzeit weitere Kurse hinzufügen.

Ziel ist es, einen persönlichen Semesterstundenplan zusammenzustellen, dessen Termine direkt in einen bestehenden Kalender importiert werden können. Wer zusätzlich die zusammengestellten Kursinformationen einschliesslich der vorgenommenen Anpassungen aufbewahren möchte, kann die Kursübersicht als CSV-Datei herunterladen und beispielsweise in Excel öffnen.

```mermaid
flowchart TB
    U["UniLU-Vorlesungsverzeichnis"]
    S(["Studierende"])
    C["CourseCapture<br/>Persönliche Semesterplanung"]
    K["Persönlicher Kalender"]
    E["Gespeicherte Kursübersicht"]

    U -->|"Kursinformationen"| S

    S -->|"Kursaufnahmen hochladen"| C
    C -->|"Kursübersicht, Quellenansicht,<br/>Überschneidungen und Hinweise"| S
    S -->|"Angaben bei Bedarf anpassen<br/>und Kursauswahl überarbeiten"| C

    C -->|"ICS-Datei zum Kalenderimport"| K
    C -.->|"Optionaler CSV-Download"| E

    style C stroke:#3989c9,stroke-width:3px
    style S stroke:#3989c9,stroke-width:2px
```

*Die Kursauswahl lässt sich anhand der jeweils aktualisierten Übersicht wiederholt überarbeiten. Beide Dateien werden von den Studierenden heruntergeladen und anschliessend selbst importiert beziehungsweise geöffnet.*

## Anwendungsstruktur – Container View auf Modulebene

CourseCapture wird als zusammenhängende Python-Anwendung entwickelt. Entsprechend der Empfehlung des Dozenten stellen wir die interne Struktur anhand eines Container Views auf Modulebene dar. Dabei unterscheiden wir fünf funktionale Bereiche.

```mermaid
flowchart TD
    OCR["Dateiverarbeitung und<br/>Texterkennung"]
    INT["Zuordnung und<br/>Interpretation"]

    UI["Benutzeroberfläche und<br/>Sitzungsverwaltung"]

    VAL["Datenvalidierung,<br/>Konflikterkennung und<br/>Credit-Berechnung"]

    EXP["Export"]

    OCR -->|"Wörter und Positionsangaben"| INT

    INT -->|"Kursangaben und Termine"| UI

    UI -->|"Neue PDF- und PNG-Dateien"| OCR
    OCR -->|"Quellenvorschau"| UI

    UI -->|"Aktuelle Kursangaben,<br/>Termine und Auswahl"| VAL
    VAL -->|"Hinweise, Konflikte<br/>und Credit-Summe"| UI

    UI -->|"Ausgewählte Kursangaben<br/>und Termine"| EXP
    EXP -->|"ICS- und CSV-Dateien"| UI

    style UI stroke:#3989c9,stroke-width:3px
```

*Die Pfeile zeigen den Informationsaustausch zwischen den fünf Bereichen der Anwendung. Die Interaktion mit den Studierenden erfolgt über die Benutzeroberfläche.*

### Aufgaben der einzelnen Bereiche

| Bereich | Aufgabe |
|---|---|
| **Dateiverarbeitung und Texterkennung** | Liest PDF- und PNG-Dateien ein, bereitet die Seiten für die Texterkennung auf und stellt die Aufnahmen für die Vorschau bereit. Liefert die erkannten Wörter mit ihren Positions- und Seitenangaben. |
| **Zuordnung und Interpretation** | Ordnet die erkannten Wörter anhand des Seitenaufbaus den jeweiligen Feldern zu, interpretiert deren Inhalte und stellt für jeden Kurs die Kursangaben und die zugehörigen Termine zusammen. |
| **Datenvalidierung, Konflikterkennung und Credit-Berechnung** | Überprüft die Angaben nach den festgelegten Regeln, ermittelt zeitliche Überschneidungen und berechnet die Credit-Summe der ausgewählten Kurse. |
| **Benutzeroberfläche und Sitzungsverwaltung** | Ermöglicht das Hochladen, Überprüfen und Bearbeiten der Angaben sowie das Zusammenstellen der Kursauswahl. Verwaltet die aktuellen Daten während der Sitzung und zeigt die Ergebnisse der übrigen Bereiche an. |
| **Export** | Erstellt aus der aktuellen Auswahl die Kalenderdatei und die CSV-Kursübersicht entsprechend den festgelegten Exportregeln. |

### Zusammenspiel der Bereiche

Beim Hochladen neuer Kursaufnahmen werden die darin enthaltenen Informationen mittels Texterkennung erfasst und anschliessend den jeweiligen Kursfeldern zugeordnet. Für jeden Kurs werden die erfassten Kursangaben und die zugehörigen Termine strukturiert zusammengeführt. Die ursprüngliche Aufnahme bleibt dem jeweiligen Kurs zugeordnet, sodass die Studierenden die erfassten Angaben jederzeit mit der Quelle vergleichen können.

Die erfassten Kursangaben und Termine werden während der laufenden Sitzung gemeinsam mit der aktuellen Auswahl verwaltet. Neu erfasste und nachträglich bearbeitete Angaben werden nach denselben Regeln auf ihre Plausibilität und Vollständigkeit überprüft. Die jeweils aktuellen Angaben und die Auswahl der Studierenden bilden die gemeinsame Grundlage für die Übersicht, die Datenvalidierung, die Konflikterkennung, die Credit-Berechnung und den Export.

Während derselben Sitzung können Studierende weitere Kursaufnahmen hinzufügen und unterschiedliche Kurskombinationen ausprobieren, ohne bereits vorgenommene Anpassungen zu verlieren. Die Texterkennung wird für neu hinzugefügte Aufnahmen durchgeführt. Bereits erfasste Kurse müssen beim Bearbeiten, Abwählen oder erneuten Auswählen nicht nochmals eingelesen werden.

### Begründung der Aufteilung

Die Aufteilung orientiert sich am Architekturvorschlag des Dozenten. Die Texterkennung und die anschliessende Zuordnung und Interpretation der erkannten Informationen betrachten wir getrennt. Unsere OCR-Experimente haben gezeigt, dass zusammengehörige Feldbezeichnungen und Inhalte in der erkannten Textausgabe weit auseinanderliegen können, obwohl sie auf der Kursseite nebeneinanderstehen. Die korrekte Erkennung der einzelnen Wörter allein reicht deshalb für die Erstellung strukturierter Kurseinträge noch nicht aus.

Die Aufteilung ermöglicht es zudem, einzelne Verarbeitungsschritte unabhängig voneinander zu entwickeln und zu testen. Beispielsweise können wir die Interpretation anhand bereits gespeicherter OCR-Ergebnisse überprüfen. Für die Konflikterkennung und den Export können wir vorbereitete Beispiele mit Kursangaben und zugehörigen Terminen verwenden, ohne dafür die Texterkennung oder die Benutzeroberfläche ausführen zu müssen.

Die Architektur beschreibt die funktionalen Verantwortlichkeiten der Anwendung. Die konkrete Aufteilung in Python-Dateien und Funktionen richtet sich nach dem tatsächlichen Umfang und Zusammenhang der Aufgaben. Eine weitere Unterteilung ist sinnvoll, wenn sie die Verständlichkeit, unabhängige Überprüfung oder Weiterentwicklung erleichtert.

## Schnittstellen und Datenhaltung

Die Schnittstellen legen fest, welche Informationen die im Container View dargestellten Bereiche austauschen und welche Annahmen sie über die erhaltenen Daten treffen können. Dadurch können wir einzelne Bereiche unabhängig voneinander entwickeln und überprüfen. Wer beispielsweise die Konflikterkennung entwickelt, muss wissen, wie Termine dargestellt werden und welche Angaben fehlen können. Die Funktionsweise der vorgelagerten Texterkennung muss dafür nicht bekannt sein.

Wir orientieren uns dabei an den in der Vorlesung behandelten Konzepten der Decomposition und Abstraction. Anhand unserer Kursaufnahmen und OCR-Ergebnisse veranschaulichen wir ausgewählte Übergaben in JSON. Die konkreten Python-Datenstrukturen, Datentypen und Funktionssignaturen legen wir bei der Implementierung fest. Eine Umwandlung der Daten in JSON ist innerhalb der Anwendung nicht erforderlich.

### Informationsaustausch zwischen den Bereichen

| Übergabe | Ausgetauschte Informationen |
|---|---|
| Benutzeroberfläche → Dateiverarbeitung und Texterkennung | Neu hochgeladene PDF- und PNG-Dateien mit jeweils einer vollständigen Kursaufnahme. |
| Dateiverarbeitung und Texterkennung → Benutzeroberfläche | Die zu den jeweiligen Aufnahmen gehörenden Quellenvorschauen, bei mehrseitigen PDFs einschliesslich der weiteren Seiten. |
| Dateiverarbeitung und Texterkennung → Zuordnung und Interpretation | Erkannte Wörter mit ihren Positionen und Abmessungen sowie Angaben zur jeweiligen Aufnahme, zur Seite und zu deren Bildabmessungen. |
| Zuordnung und Interpretation → Benutzeroberfläche und Sitzungsverwaltung | Für jede Aufnahme ein Kurs mit den erfassten Kursangaben und den zugehörigen Terminen. Die Darstellung muss auch unvollständige Angaben zulassen. |
| Sitzungsverwaltung → Datenvalidierung, Konflikterkennung und Credit-Berechnung | Die aktuellen Kursangaben und Termine sowie die Information, welche Kurse ausgewählt und welche einzelnen Termine eingeschlossen sind. |
| Datenvalidierung, Konflikterkennung und Credit-Berechnung → Benutzeroberfläche | Hinweise zu den betroffenen Kursen und Terminen, festgestellte Überschneidungen und die Credit-Summe, sofern diese eindeutig berechnet werden kann. |
| Sitzungsverwaltung → Export | Die übernommenen Kursangaben der ausgewählten Kurse und deren eingeschlossene Termine unter Berücksichtigung der Exportvoraussetzungen. |
| Export → Benutzeroberfläche | Die erstellte ICS- oder CSV-Datei zum Download. |

### Erkannte Wörter und Positionsangaben

Auf den untersuchten Kursseiten stehen die Feldbezeichnungen typischerweise in der linken Spalte einer Tabelle und die dazugehörigen Inhalte rechts daneben. Einzelne Felder können sich über mehrere Zeilen erstrecken.

Unsere [OCR-Experimente](ocr-experiments.md) haben gezeigt, dass diese Zusammenhänge bei der Ausgabe als fortlaufender Text verloren gehen können. Bei der Aufnahme von Programming and Computational Thinking steht die Feldbezeichnung «Abschlussform / Credits» in der erkannten Textausgabe auf Zeile 49, der zugehörige Inhalt «Exercises, presentations and project report / 6 Credits» erst auf Zeile 116. Auf der Kursseite stehen beide nebeneinander.

Tesseract liefert zusätzlich zum erkannten Text die Position und die Abmessungen der einzelnen Wörter. Damit können wir die räumlichen Beziehungen zwischen den erkannten Wörtern für ihre Zuordnung nutzen.

#### Beispiel aus Programming and Computational Thinking

Die erste Seite der PDF-Aufnahme hat bei einer Auflösung von 450 DPI eine Breite von 3825 und eine Höhe von 4950 Pixeln. Der folgende Auszug veranschaulicht die vorgesehene Übergabe anhand zweier tatsächlich erkannter Wörter aus den gespeicherten OCR-Ergebnissen.

```json
{
  "source_id": 1,
  "page_number": 1,
  "width": 3825,
  "height": 4950,
  "words": [
    {
      "text": "Abschlussform",
      "left": 684,
      "top": 3660,
      "width": 215,
      "height": 25
    },
    {
      "text": "Exercises,",
      "left": 1114,
      "top": 3661,
      "width": 139,
      "height": 28
    }
  ]
}
```

Die Positionsangaben beziehen sich auf die obere linke Ecke des jeweiligen Seitenbildes. `left` bezeichnet den horizontalen Abstand zum linken Bildrand, `top` den vertikalen Abstand zum oberen Bildrand. `width` und `height` beschreiben die Breite und Höhe des Bereichs, den das erkannte Wort einnimmt. Alle vier Angaben erfolgen in Pixeln.

Die Wörter «Abschlussform» und «Exercises,» beginnen 3660 beziehungsweise 3661 Pixel unterhalb des oberen Bildrandes. Bei einer Worthöhe von 25 beziehungsweise 28 Pixeln liegen sie damit praktisch auf derselben Höhe. Ihre unterschiedlichen horizontalen Positionen entsprechen der Anordnung von Feldbezeichnung und Inhalt in den beiden Tabellenspalten.

#### Zuordnung mehrzeiliger Inhalte

Beim Feld «Termin/e» genügt es nicht, ausschliesslich die Wörter auf derselben Höhe wie die Feldbezeichnung zu berücksichtigen. Die Aufnahme von Programming and Computational Thinking enthält sieben Termine, die untereinander aufgeführt sind. Die Feldbezeichnung erscheint nur einmal.

| Erkannter Inhalt | Vertikale Position (`top`) in Pixeln |
|---|---:|
| Studienstufe | 1496 |
| **Termin/e** | **1562** |
| 15.09.2026 | 1562 |
| 29.09.2026 | 1606 |
| 13.10.2026 | 1650 |
| 20.10.2026 | 1694 |
| 10.11.2026 | 1738 |
| 24.11.2026 | 1781 |
| 19.01.2027 | 1825 |
| **Umfang** | **1889** |

Die nächste Feldbezeichnung «Umfang» beginnt erst bei einer vertikalen Position von 1889 Pixeln. Die Inhalte der rechten Spalte im Bereich zwischen den beiden Feldbezeichnungen lassen sich somit dem Feld «Termin/e» zuordnen. Innerhalb dieses Bereichs können die einzelnen Terminzeilen anhand der Positionen ihrer Wörter rekonstruiert und anschliessend interpretiert werden.

Dieses Beispiel zeigt auch, weshalb Feldbezeichnungen wie «Umfang» für die Zuordnung relevant sein können, obwohl wir ihren Inhalt für unsere Kursübersicht nicht benötigen.

Die räumliche Zuordnung hilft zudem, gleichartige Informationen an unterschiedlichen Stellen der Kursaufnahme auseinanderzuhalten. Bei Unsupervised Machine Learning können wir beispielsweise die E-Mail-Adressen unter «Kontakt» von einer weiteren Adresse unter «Begrenzung» unterscheiden.

Die genannten Pixelpositionen stammen aus einer konkreten Aufnahme und dienen der Veranschaulichung. Die Zuordnung muss unterschiedliche Bildabmessungen, optionale Tabellenfelder und unterschiedlich lange Inhalte berücksichtigen. Bei mehrseitigen PDF-Aufnahmen muss zudem erkennbar bleiben, zu welcher Seite der ursprünglichen Aufnahme ein Wort gehört. Ein Seitenumbruch bedeutet nicht zwingend, dass ein neues Feld beginnt.

Wie die Zuordnung im Einzelnen erfolgt, entscheiden wir bei der Implementierung und beurteilen sie anhand unserer Kursaufnahmen.

### Gemeinsame Darstellung eines Kurses

Ein Kurs besteht für unsere Anwendung aus den in Anforderung 2 beschriebenen **Kursangaben und den zugehörigen Terminen**. Datum, Beginn, Ende, Ort und Prüfungskennzeichnung gehören zum jeweiligen Termin, da sich diese Angaben innerhalb desselben Kurses unterscheiden können. Für Dozierende und Kontaktadressen müssen jeweils mehrere Einträge möglich sein.

Das folgende Beispiel zeigt anhand der Aufnahme von Data Handling, welches Ergebnis wir nach der Zuordnung und Interpretation erwarten.

```json
{
  "source_id": 2,
  "course_details": {
    "title": "Data Handling",
    "semester": "Herbstsemester 2026",
    "lecturers": ["Dr. oec. Valentina Sontheim"],
    "contact_emails": ["valentina.sontheim@unilu.ch"],
    "assessment": "take home exam (90%) / active participation (10%)",
    "credits": 3.0
  },
  "appointments": [
    {
      "number": 1, "date": "2026-09-22",
      "start": "14:15", "end": "16:00",
      "location": "Online", "is_exam": false
    },
    {
      "number": 2, "date": "2026-10-06",
      "start": "14:15", "end": "18:00",
      "location": "4.B55", "is_exam": false
    },
    {
      "number": 3, "date": "2026-10-27",
      "start": "14:15", "end": "18:00",
      "location": "4.B55", "is_exam": false
    },
    {
      "number": 4, "date": "2026-11-03",
      "start": "14:15", "end": "18:00",
      "location": "4.B55", "is_exam": false
    },
    {
      "number": 5, "date": "2026-11-17",
      "start": "14:15", "end": "18:00",
      "location": "4.B55", "is_exam": false
    }
  ]
}
```

Der erste Termin findet online statt und endet um 16:00 Uhr. Die übrigen vier Termine finden im Raum 4.B55 statt und enden um 18:00 Uhr. Auch die Abstände zwischen den Terminen unterscheiden sich.

Für die Beispieldarstellung verwenden wir das Datumsformat `YYYY-MM-DD` und das Zeitformat `HH:MM`. Die Werte `true` und `false` kennzeichnen bei `is_exam`, ob ein Termin als Prüfung eingestuft ist. Mit `null` stellen wir fehlende oder noch nicht bestimmte Werte dar.

Die beispielhafte `source_id` dient der eindeutigen Zuordnung zur Aufnahme innerhalb der Sitzung. Die Terminnummern ermöglichen es, einzelne Termine innerhalb eines Kurses unabhängig von ihren bearbeitbaren Angaben zu identifizieren.

#### Abschlussform und Credits

Die UniLU-Kursseiten führen die Abschlussform und die Credits in einem gemeinsamen Feld auf. Für unsere Anwendung haben diese Informationen unterschiedliche Verwendungszwecke. Die Abschlussform informiert über die Art des Leistungsnachweises. Den Credit-Wert benötigen wir zusätzlich für die Berechnung der Credit-Summe.

Bei Data Handling enthält die Aufnahme folgenden Eintrag.

> take home exam (90%) / active participation (10%) / 3 Credits

Da sich der Credit-Wert eindeutig bestimmen und von der Beschreibung der Abschlussform trennen lässt, übernehmen wir die Angaben wie folgt.

```json
{
  "assessment": "take home exam (90%) / active participation (10%)",
  "credits": 3.0
}
```

Damit lässt sich der Credit-Wert unabhängig von der Beschreibung verwenden und korrigieren. Eine doppelte Angabe desselben Werts könnte dazu führen, dass nach einer Korrektur in der Beschreibung weiterhin ein abweichender Credit-Wert steht.

Die einzelnen Bestandteile und Gewichtungen des Leistungsnachweises belassen wir in der Beschreibung, da wir diese Informationen für unsere Semesterplanung lediglich anzeigen und keine weiteren Berechnungen damit durchführen.

Bei Ethics of AI and Digital Transformation enthält das gleiche Feld mehrere Möglichkeiten.

```text
Unbenoteter Leistungsnachweis / 2 Credits
Benotete Prüfung / 3 Credits
kein Abschluss / 0 Credits
Entscheidung im November / 0 Credits
Aktive Teilnahme (Promotion) / 0 Credits
```

Würden wir sämtliche Credit-Angaben aus der Beschreibung entfernen, wäre in der Übersicht nicht mehr ersichtlich, welche Abschlussform mit welchem Credit-Wert verbunden ist. Wir behalten deshalb in solchen Fällen die entsprechenden Angaben gemeinsam in der Beschreibung bei. Der für die persönliche Planung berücksichtigte Credit-Wert bleibt zunächst unbestimmt.

| Beispiel | `credits` | Bedeutung |
|---|---:|---|
| Data Handling | `3.0` | Eindeutig ermittelter Wert |
| Ethics vor der Wahl | `null` | Noch nicht bestimmter Wert |
| Ethics mit unbenotetem Leistungsnachweis | `2.0` | Durch die Studierenden festgelegter Wert |
| Ethics mit einer 0-Credit-Option | `0.0` | Gültiger Wert von 0 Credits |
| Unsupervised Machine Learning | `4.5` | Dezimalwert |

Für die Credit-Berechnung gemäss Anforderung 5 ist jeweils der numerische Wert in `credits` massgebend. Ein noch nicht bestimmter Credit-Wert verhindert die Anzeige einer definitiven Gesamtsumme, hat jedoch keinen Einfluss auf die Konflikterkennung oder die Möglichkeit, die aktuelle Auswahl zu exportieren. Die separate strukturierte Erfassung jeder einzelnen Abschlussoption mit einer automatischen Zuordnung zur entsprechenden Credit-Wahl ist für die vorgesehene Funktionalität nicht erforderlich.

#### Fehlende und ungültige Angaben

Die Darstellung eines Kurses muss auch unvollständige Angaben zulassen. Bei Advanced Marketing Management enthalten beispielsweise mehrere Veranstaltungstermine bereits in der Aufnahme keine Raumangabe. Ein fehlender Wert bedeutet somit nicht zwingend, dass bei der Verarbeitung ein Fehler aufgetreten ist.

Fehlende oder nicht als gültiges Datum oder gültige Uhrzeit interpretierbare Angaben können durch `null` dargestellt werden. Wird beispielsweise als Beginn «16:75» erkannt, kann der Termin mit einem fehlenden Beginn und den übrigen erfassten Angaben übernommen werden. Die Studierenden können die betroffene Angabe anhand der Quellenvorschau überprüfen und korrigieren.

Sind Beginn und Ende jeweils gültige Uhrzeiten, ergeben gemeinsam aber kein gültiges Zeitintervall, bleiben beide Angaben erhalten. Bei einem Beginn um 16:15 Uhr und einem Ende um 14:00 Uhr lässt sich zwar feststellen, dass das Zeitintervall ungültig ist, jedoch nicht, welche der beiden Angaben korrigiert werden muss.

Identifizierte Termine bleiben auch bei unvollständigen oder ungültigen Angaben sichtbar und bearbeitbar. Für ihre Berücksichtigung bei der Konflikterkennung und beim Export gelten die Regeln aus Anforderung 6.

### Bearbeitungsstand und Auswahl

Die während der Sitzung übernommenen Kursangaben und Termine bilden gemeinsam mit der aktuellen Auswahl die Grundlage für die weitere Verarbeitung. Änderungen betreffen diesen gemeinsamen Bearbeitungsstand. Jedem Kurs bleibt die zugehörige Quellenvorschau unabhängig von Änderungen an seinen Angaben zugeordnet. Eine zusätzliche Kopie der ursprünglich interpretierten Kursangaben und Termine ist für die vorgesehenen Funktionen nicht erforderlich.

Wird der Raum des Programming-Termins vom 19. Januar 2027 für einen Test von 2.A07 auf HS 5 geändert, muss nach dem Übernehmen in der Übersicht, in der CSV und im Kalender HS 5 stehen. In der Quellenvorschau bleibt 2.A07 sichtbar. Auch nach dem Abwählen und erneuten Auswählen des Kurses bleibt HS 5 erhalten.

#### Auswahl und Identifikation einzelner Termine

Für die Semesterplanung unterscheiden wir zwischen der Auswahl eines Kurses und dem Einschluss seiner einzelnen Termine.

Die Aufnahme von International Macroeconomics enthält am 14. Dezember 2026 sowohl eine Vorlesung als auch eine ausdrücklich bezeichnete Prüfung. Beide Termine gehören zum selben Kurs und besitzen dasselbe Datum und dieselbe Anfangszeit. Anhand dieser Angaben allein könnten wir nicht eindeutig festlegen, welchen Termin die Studierenden ausschliessen möchten.

Der folgende Ausschnitt veranschaulicht den Bearbeitungsstand mit beiden eingeschlossenen Terminen.

```json
{
  "source_id": 3,
  "selected": true,
  "appointments": [
    {
      "number": 14,
      "date": "2026-12-14",
      "start": "14:15",
      "end": "16:00",
      "location": "HS 5",
      "is_exam": false,
      "included": true
    },
    {
      "number": 15,
      "date": "2026-12-14",
      "start": "14:15",
      "end": "15:15",
      "location": "HS 1",
      "is_exam": true,
      "included": true
    }
  ]
}
```

`selected` gibt an, ob der Kurs für die aktuelle Planung ausgewählt ist. Über `included` lässt sich für jeden zugehörigen Termin festlegen, ob dieser berücksichtigt werden soll.

Für die beiden eingeschlossenen Termine ergibt sich bei der Konflikterkennung beispielsweise folgendes Ergebnis.

```json
{
  "source_id": 3,
  "course": "International Macroeconomics",
  "appointments": [14, 15],
  "date": "2026-12-14",
  "overlap_start": "14:15",
  "overlap_end": "15:15"
}
```

Wird für Termin 14 `included` auf `false` gesetzt, entfällt die Überschneidung. Termin 15 bleibt für die Planung und den Export eingeschlossen. Wird der gesamte Kurs über `selected` abgewählt und anschliessend erneut ausgewählt, bleibt die zuvor vorgenommene Auswahl der einzelnen Termine erhalten.

Auch nach Änderungen an Datum oder Uhrzeit müssen sich die Termine weiterhin eindeutig identifizieren lassen. Die Kombination aus einer eindeutigen Zuordnung zum Kurs und einer innerhalb des Kurses stabilen Terminnummer wäre dafür ausreichend.

#### Datenvalidierung, Konflikterkennung und Credit-Berechnung

Die Datenvalidierung, Konflikterkennung und Credit-Berechnung verwenden die aktuellen Kursangaben und Termine sowie die Auswahl gemäss den Anforderungen 5 und 6. Ursprünglich erfasste und nachträglich bearbeitete Angaben werden nach denselben Regeln ausgewertet.

Hinweise müssen den betroffenen Kursen und gegebenenfalls einzelnen Terminen zugeordnet werden können. Bei Überschneidungen benötigen wir zusätzlich das Datum und den überlappenden Zeitraum. Bei noch offenen Credit-Angaben muss erkennbar sein, für welche ausgewählten Kurse ein Wert fehlt.

Ändern sich für die Auswertung relevante Angaben oder die Auswahl, dürfen bisherige Ergebnisse nicht weiterhin als aktuell angezeigt werden.

### Export

Für den Export werden die übernommenen Kursangaben der ausgewählten Kurse und deren eingeschlossene Termine benötigt. Auf die ursprünglichen Kursaufnahmen und die OCR-Ergebnisse muss die Exportfunktion dafür nicht mehr zugreifen.

Für beide Exporte müssen die eingeschlossenen Termine die in Anforderung 6 festgelegten Voraussetzungen an Datum und Uhrzeiten erfüllen. Vor dem Kalenderexport werden zusätzlich die aktuellen Überschneidungen angezeigt, damit die Studierenden diese bei ihrer Entscheidung berücksichtigen können. Überschneidungen zwischen gültigen Terminen verhindern den Export nicht.

Aus dem gemeinsamen Bearbeitungsstand werden die in Anforderung 7 beschriebenen Dateien erstellt und der Benutzeroberfläche zum Download bereitgestellt.

### Unabhängige Entwicklung und Überprüfung

Die beschriebenen Schnittstellen ermöglichen es uns, einzelne Bereiche mit gespeicherten OCR-Ergebnissen sowie selbst zusammengestellten oder generierten Beispieldaten zu entwickeln und zu überprüfen. Beispielsweise können wir die Zuordnung und Interpretation anhand der vorhandenen OCR-Ergebnisse untersuchen und für die Entwicklung der Benutzeroberfläche oder des Exports bereits strukturierte Kursbeispiele wie Data Handling verwenden.

Werden bei Programming and Computational Thinking nur sechs der sieben Termine angezeigt, können wir anhand der Zwischenergebnisse untersuchen, ob der fehlende Termin bei der Texterkennung erfasst, bei der Interpretation dem Kurs korrekt zugeordnet und anschliessend in den aktuellen Bearbeitungsstand übernommen wurde. Dadurch lässt sich die Fehlerursache schrittweise eingrenzen.

## Technologien und Werkzeuge

### Entwicklungsumgebung

Wir verwenden Python 3.15 und Visual Studio Code. Grundlage ist die gemeinsame GitHub-Vorlage des Dozenten mit `uv`, `pyproject.toml`, `uv.lock`, der Paketstruktur unter `src` und dem Makefile. Ruff, BasedPyright und Import Linter dienen der Kontrolle von Formatierung, Code, Typen und Modulabhängigkeiten. In der Vorlage ist Branch Coverage aktiviert. Für die gesamte Test Coverage ist ein Mindestwert von 80 % festgelegt. Wir passen die Platzhalter, Abhängigkeiten, Startanweisung und Importregeln an CourseCapture an und dokumentieren wesentliche Abweichungen.

### Bibliotheken und Entscheidungsgrundlagen

- **Tesseract mit pytesseract.** Im Vergleich von 300 und 450 DPI las Tesseract den Raum 2.A07 erst bei 450 DPI korrekt. EasyOCR erkannte den Raum bereits bei 300 DPI, las «Termin/e» aber auch bei 450 DPI als «Terminle». Auf derselben Seite benötigte Tesseract bei 450 DPI rund 2 Sekunden, EasyOCR rund 18 Sekunden. img2table erfasste in unseren Experimenten nur die ersten vier Tabellenzeilen und verfehlte den Terminabschnitt. Deshalb verwenden wir Tesseract mit deutschen und englischen Sprachdaten, rendern PDFs mit 450 DPI und werten die Wortpositionen selbst aus. Tesseract und die Sprachdaten müssen separat installiert sein.
- **Streamlit.** Im Streamlit-Experiment mit vorbereiteten Kursdaten konnten wir die PDF-Vorschau neben der Bearbeitung anzeigen, eine Korrektur übernehmen, die heruntergeladene CSV mit der Übersicht vergleichen und drei Beispieltermine in Outlook importieren. Deshalb verwenden wir Streamlit für die lokale Bedienung im Browser.
- **pypdfium2 und Pillow.** pypdfium2 wandelt PDF-Seiten für die Vorschau und Texterkennung in Bilder um. Pillow stellt diese Bilder und hochgeladene PNGs in derselben Form bereit. PNGs behalten ihre ursprünglichen Bildabmessungen.
- **csv, icalendar und tzdata.** Das Python-Modul `csv` schreibt die Kursübersicht. `icalendar` erstellt die Kalenderdatei. Für die Umrechnung der Schweizer Ortszeit verwenden wir `zoneinfo` mit `Europe/Zurich`. `tzdata` liefert die Zeitzonendaten, falls sie auf dem Betriebssystem fehlen.

## KI-Ausgangsversion – Vorgehen, Arbeitsgrundsätze und Abnahme

Auf Grundlage der Projektspezifikation V3, der Kursunterlagen, der bestehenden GitHub-Vorlage, unserer Experimente und weiterer Instruktionen lassen wir eine zusammenhängende, funktionsfähige KI-Ausgangsversion erstellen, testen und bei erkennbaren Fehlern korrigieren.

Der Code soll fachlich überzeugend, verständlich und für alle drei Teammitglieder nachvollziehbar sein. Wir orientieren uns an den im Kurs behandelten Konzepten, Lösungswegen und Konventionen. Weiterführende Techniken und externe Bibliotheken setzen wir dort ein, wo sie einen konkreten Vorteil bieten.

Die KI-unterstützten Experimente dienten der Abklärung der Machbarkeit und der Auswahl geeigneter Technologien. Der dabei entstandene Code wurde von uns nicht umfassend überprüft. Bei der Umsetzung ist deshalb unabhängig zu beurteilen, welche Teile des Codes, Datenstrukturen oder Lösungsansätze sich zur Übernahme eignen.

Nach der funktionalen Abnahme halten wir die KI-Ausgangsversion mit einem eigenen Git-Commit fest. Wir dokumentieren die verwendeten Instruktionen und KI-Gespräche sowie wesentliche Entscheidungen, Abweichungen und verbleibende Einschränkungen.

Anschliessend setzen wir uns im Team vertieft mit den einzelnen Teilen der Anwendung auseinander, überprüfen deren Umsetzung, erweitern die Tests und nehmen begründete Verbesserungen vor. Die weiteren Änderungen und individuellen Beiträge bleiben über Git nachvollziehbar.

**Vorläufige Arbeitsteilung.** Wir sehen drei Verantwortungsbereiche vor. Die Zuordnung zu den Teammitgliedern und die tatsächliche Arbeitsbelastung besprechen wir gemeinsam und beurteilen sie nach Vorliegen der Ausgangsversion erneut.

- Dateiverarbeitung und Texterkennung
- Zuordnung und Interpretation, Datenvalidierung, Konflikterkennung und Credit-Berechnung
- Benutzeroberfläche, Sitzungsverwaltung und Export



## Testing

### Vorgehen beim Testing

Wir orientieren uns an den in der Vorlesung behandelten Ansätzen zum Testing und Debugging. Bereits für die KI-Ausgangsversion sollen die zentralen Funktionen der Anwendung und ihr Zusammenspiel anhand geeigneter Testfälle überprüft werden.

- **Unit Testing.** Einzelne Funktionen testen wir unabhängig voneinander anhand geeigneter Eingaben und erwarteter Ergebnisse. Dafür verwenden wir wie im Kurs `pytest` und `assert`. Beispielsweise lässt sich die Konflikterkennung mit vorbereiteten Terminen testen, ohne zuvor eine Kursaufnahme verarbeiten zu müssen.
- **Integration Testing.** Wir überprüfen das Zusammenspiel der einzelnen Bereiche. Beispielsweise muss eine übernommene Änderung einer Terminzeit sowohl in der Übersicht als auch bei der Konflikterkennung und in den exportierten Dateien berücksichtigt werden.

Bei der Auswahl der Testfälle berücksichtigen wir die Anforderungen der Spezifikation und das daraus erwartete Verhalten (Black Box Testing). Dabei achten wir auf unterschiedliche relevante Eingabesituationen und Grenzfälle (Natural Partitions). Ergänzend untersuchen wir anhand des Codes, ob die relevanten Verarbeitungspfade durch unsere Tests abgedeckt werden (Glass Box Testing).

Umfang und Komplexität der Tests sollen in einem sinnvollen Verhältnis zur getesteten Funktionalität stehen. Die Tests sollen verständlich sein, die Fehlersuche unterstützen und uns bei der weiteren Entwicklung helfen.

Im Verlauf der gemeinsamen Weiterentwicklung überprüfen und ergänzen wir die bestehenden Tests. Änderungen am Verhalten der Anwendung sollen, wo sinnvoll, von entsprechenden Tests begleitet werden. Für identifizierte und behobene Fehler ergänzen wir nach Möglichkeit einen Test, der ein erneutes Auftreten des Fehlers erkennen lässt (Regression Testing).

### Funktionale Abnahme der KI-Ausgangsversion

In den [OCR-Experimenten](ocr-experiments.md) stimmten bei allen 41 untersuchten Terminen aus vier unterschiedlichen Kursaufnahmen Datum, Uhrzeit und Ort im erkannten Text mit der Vorlage überein. Anhand dieser Aufnahmen können wir überprüfen, ob die Anwendung die erkannten Informationen auch korrekt zuordnet, interpretiert und weiterverarbeitet.

Die KI erstellt bei der Umsetzung die automatisierten Tests und führt sie aus. Den folgenden durchgängigen Funktionstest führen wir als Team vor dem ersten Git-Commit der KI-Ausgangsversion selbst durch. Insbesondere überprüfen wir beide Exporte manuell. Wir öffnen die heruntergeladene CSV-Datei beispielsweise in Excel und vergleichen sie mit der aktuellen Kursübersicht. Die ICS-Datei importieren wir in einen Kalender und vergleichen die angezeigten Termine mit unserer Auswahl und den übernommenen Änderungen.

| Schritt | Erwartetes Ergebnis |
|---|---|
| Die vier Referenz-PDFs hochladen und mit den Quellen vergleichen | Programming 7, Data Handling 5, International Macroeconomics 15 und Ethics 14 Termine. Alle 41 Termine sind einzeln erfasst. Die Online-Veranstaltung und der Januartermin bleiben erhalten. |
| Für Ethics 2 Credits wählen | Die vier Kurse ergeben 14 Credits. Ein separater Test mit 0 Credits ergibt 12. Ohne eindeutige Wahl erscheint keine definitive Gesamtsumme. Für die weiteren Schritte bleiben 2 Credits gewählt. |
| FinTech & InsurTech hinzufügen und auswählen | Am 12. Oktober 2026 überschneidet sich der Kurs mit Macroeconomics von 14:15 bis 16:00 Uhr, am 13. Oktober mit Programming von 16:15 bis 17:00 Uhr. |
| FinTech abwählen und erneut auswählen | Beide Konflikte verschwinden und erscheinen bei erneuter Auswertung wieder. Die übrigen Angaben bleiben erhalten. |
| In Macroeconomics beide Einträge am 14. Dezember 2026 vergleichen und nur die Vorlesung ausschliessen | Die Überschneidung von 14:15 bis 15:15 Uhr innerhalb des Kurses entfällt. Der Prüfungstermin bleibt erhalten. |
| Die Raumänderung aus dem Schnittstellenbeispiel übernehmen, beide Dateien herunterladen und die ICS-Datei importieren | Bei ansonsten vollständiger Auswahl ergeben sich 5 Kurse, 17 Credits, 5 Kurszeilen in der CSV und 43 Kalendertermine. Beide Dateien enthalten den geänderten Raum und den Prüfungszusatz beim entsprechenden Termin. Im Kalender stimmen die Schweizer Ortszeiten auch über den Wechsel zwischen Sommer- und Winterzeit hinweg. |

Ergänzend überprüfen wir vor der Abnahme die weiteren zentralen Anforderungen der Spezifikation anhand geeigneter Beispiele. Dazu gehören unter anderem die Verarbeitung von PNG-Dateien, der Hinweis auf unterschiedliche Semester, der Umgang mit fehlenden Raumangaben und die Exportsperre bei ungültigen Zeitangaben. Dabei prüfen wir auch, dass gültige Termine trotz Überschneidungen exportiert werden können.

**Entscheid über die Abnahme.** Wir betrachten die KI-Ausgangsversion als geeignete Grundlage für die gemeinsame Weiterentwicklung, wenn die automatisierten Tests und der manuelle Funktionstest einschliesslich beider Exporte die erwarteten Ergebnisse liefern, die übrigen zentralen Anforderungen von V3 erfüllt sind und keine offensichtlichen wesentlichen Probleme bestehen. Treten solche Probleme auf, lassen wir sie vor dem Commit beheben und überprüfen die betroffenen Abläufe erneut.

Die vertiefte Überprüfung des Codes, weitere Tests mit zusätzlichen Kursaufnahmen und die Beurteilung möglicher Verbesserungen erfolgen anschliessend im Team. Dabei überprüfen wir auch die Installation und Nutzung der Anwendung auf den Betriebssystemen der Teammitglieder.

## Quellen und eigener Beitrag

Wir haben die für unsere Planung relevanten Felder und Varianten untersucht, Werkzeuge verglichen und festgelegt, wie Studierende Kurskombinationen überprüfen und bearbeiten können. Die Bibliotheken übernehmen allgemeine Aufgaben wie Texterkennung, Anzeige und Kalenderformatierung. Die Zuordnung der UniLU-Kursinformationen und das Zusammenspiel von Bearbeitung, Auswertung und Export sind Gegenstand unserer Umsetzung.

Grundlagen sind die Kursunterlagen, das Lehrbuch von John V. Guttag und das
Feedback des Dozenten. Für die Werkzeugwahl und
Umsetzung stützen wir uns auf die offiziellen Dokumentationen von
[Tesseract](https://tesseract-ocr.github.io/tessdoc/),
[pytesseract](https://github.com/madmaze/pytesseract),
[EasyOCR](https://www.jaided.ai/easyocr/documentation/),
[pypdfium2](https://pypdfium2.readthedocs.io/en/stable/),
[Pillow](https://pillow.readthedocs.io/en/stable/),
[Streamlit](https://docs.streamlit.io/develop/api-reference),
[icalendar](https://icalendar.readthedocs.io/en/latest/),
[zoneinfo und tzdata](https://docs.python.org/3/library/zoneinfo.html#data-sources),
[pytest](https://docs.pytest.org/en/stable/how-to/assert.html) und
[img2table](https://github.com/xavctn/img2table).

Der Architekturentwurf orientiert sich an den vom Dozenten empfohlenen C4-Darstellungen [System Context](https://c4model.com/diagrams/system-context) und [Container](https://c4model.com/diagrams/container). Für CourseCapture stellen wir die funktionalen Bereiche innerhalb einer Anwendung dar.

Die [Feldübersicht](capture-field-map.md), die [OCR-Experimente](ocr-experiments.md), das [Streamlit-Experiment](streamlit-experiment.md), die [Sichtung verwandter Projekte](reference-review.md) und der [bisherige Arbeitsablauf](workflow.md) dokumentieren die Vorarbeiten.

---

## Anhang – Vorbereitung und Prompt für die KI-Ausgangsversion

Die Vorbereitung richtet sich an unser Team. Für die Umsetzung kopieren wir den [vollständigen Implementierungsprompt](#implementierungsprompt) in eine neue Codex-Unterhaltung. Die Pfade und Angaben zur lokalen Installation beziehen sich auf Justins Mac. Falls ein anderes Teammitglied die Generierung übernimmt, passen wir die beiden Pfade im Prompt an die dortige Ordnerstruktur an.

### Vorbereitung im Team

- [ ] Die konsolidierte Projektspezifikation V3 gemeinsam durchlesen.
- [ ] Den Funktionsumfang, die Architektur und die Schnittstellen besprechen.
- [ ] Die vorläufige Aufteilung der Verantwortungsbereiche besprechen.
- [ ] Die Kriterien für die funktionale Abnahme der KI-Ausgangsversion abstimmen.
- [ ] Den Implementierungsprompt gemeinsam überprüfen.
- [ ] Die vereinbarten Anpassungen vor der Generierung einarbeiten.

Für die Dokumentation halten wir fest, welche Fassung von V3 und welchen Prompt wir bei der Generierung tatsächlich verwendet haben. Weitere allgemeine Machbarkeitsexperimente oder vorbereitender Anwendungscode sind dafür nicht erforderlich.

### Neue Codex-Unterhaltung und Arbeitsverzeichnisse

Wir eröffnen im bestehenden Codex-Projekt eine neue Unterhaltung, beispielsweise «CourseCapture – AI Base Case Implementation». So bleiben Vorbereitung und Umsetzung in der Dokumentation getrennt nachvollziehbar. Wir starten ohne Kopie des bisherigen Gesprächsverlaufs. Optional lässt sich die Nutzung bestehender Codex-Erinnerungen für diese Unterhaltung über `/memories` deaktivieren, sofern die Funktion verfügbar ist.

**Implementierung.** Das folgende Repository dient als primäres Arbeitsverzeichnis. Codex darf darin die erforderlichen Projektdateien direkt erstellen und bearbeiten.

```text
/Users/justinkuchler/Desktop/CourseCapture
```

**Referenzmaterial.** Auf das folgende Verzeichnis benötigt Codex Lesezugriff. Die darin enthaltenen Unterlagen bleiben unverändert.

```text
/Users/justinkuchler/Desktop/UniLU Vorlesungen/HS26/Programming and computational thinking
```

Sind beide Verzeichnisse zugänglich, müssen wir die einzelnen Dateien nicht zusätzlich hochladen.

### Bereitzustellende Unterlagen

Die folgenden Pfade beziehen sich auf das Referenzverzeichnis.

| Unterlagen | Pfad | Verwendung |
|---|---|---|
| Projektspezifikation V3 | `project/docs/product-design-v3.md` | Massgebende Spezifikation einschliesslich beider Architekturdiagramme |
| [Capture Field Map](capture-field-map.md) | `project/docs/capture-field-map.md` | Eigenschaften der Aufnahmen und weitere Beobachtungen |
| [OCR-Experimente](ocr-experiments.md) | `project/docs/ocr-experiments.md` | Technische Erkenntnisse und Werkzeugwahl |
| [Streamlit-Experiment](streamlit-experiment.md) | `project/docs/streamlit-experiment.md` | Machbarkeit von Benutzeroberfläche und Export |
| Experimente und Ergebnisse | `project/experiments/` | Experimenteller Code und gespeicherte Ergebnisse |
| Kursaufnahmen | `project/Screencaptures/` | 19 PDFs und eine PNG-Aufnahme |
| Vorlesungsunterlagen | `course-material/` | Konzepte und Vorgehensweisen aus dem Kurs |
| Python-Beispiele des Dozenten | `code/` | Programmierkonventionen und Syntax |

Als technische Grundlage dient die aktuelle GitHub-Vorlage des Dozenten im Implementierungsverzeichnis.

Wir verzichten auf die zusätzliche Übergabe von V1, V2, dem älteren Word-Entwurf, der früheren Gesprächsübergabe, den bisherigen Projektunterhaltungen, der Entwicklungsgeschichte, früheren Implementierungen, dem Lehrbuch und dem veralteten Python Project Setup Guide. Die für die Umsetzung relevanten Entscheidungen aus der Vorbereitung sind in V3 und im Prompt festgehalten.

### Technische Vorbereitung

Stand auf Justins Mac am 17. Dezember 2026 vor der Generierung.

| Komponente | Stand |
|---|---|
| Git-Repository | Keine lokalen Änderungen |
| Ausgangscommit | `f55acf9` |
| Branch | `main` |
| Python-Version gemäss Repository | 3.15 |
| Python 3.15 von `uv` als installiert erkannt | Nein |
| uv | 0.13.9 installiert |
| Tesseract | 5.5.3 installiert |
| Deutsche und englische Sprachdaten | Beide installiert |
| Make | Installiert |
| Konfiguration der Qualitätskontrollen | In der Vorlage vorhanden |

Unmittelbar vor der Generierung überprüfen wir, ob das Repository weiterhin dem vorgesehenen Ausgangsstand entspricht und niemand gleichzeitig dieselben Dateien bearbeitet.

Codex übernimmt die Einrichtung der Python-Umgebung und die Installation der Projektabhängigkeiten mit `uv`. Wir müssen die Platzhalter der Vorlage vorab weder umbenennen noch eine zusätzliche virtuelle Umgebung einrichten, Streamlit separat installieren oder eine `requirements.txt` erstellen.

### Durchführung

Wir empfehlen für die zusammenhängende Implementierung ein leistungsfähiges Coding-Modell mit hoher Reasoning-Einstellung.

1. Den vollständigen Prompt unten als eine Nachricht in die neue Unterhaltung kopieren.
2. Anhand der ersten Rückmeldung prüfen, wie Codex die Aufgabe verstanden hat und welches Vorgehen vorgesehen ist.
3. Codex die Implementierung, Ausführung, automatisierten Tests und Fehlerbehebung selbstständig durchführen lassen.
4. Bei einem wesentlichen Missverständnis oder einem tatsächlichen Hindernis eingreifen. Weitere Verbesserungsideen für die spätere gemeinsame Überarbeitung sammeln.
5. Die Unterhaltung und die verfügbare Work-Aktivität für die Dokumentation aufbewahren.

Der Auftrag umfasst die Korrekturen, die für eine funktionsfähige Ausgangsversion erforderlich sind. Über den ersten Git-Commit entscheiden wir nach der [funktionalen Abnahme im Team](#funktionale-abnahme-der-ki-ausgangsversion).

### Implementierungsprompt

Den englischen Text ab der Überschrift «CourseCapture – Creation of the AI-generated base case» bis einschliesslich des letzten Absatzes in Abschnitt 7 kopieren.

---

#### CourseCapture – Creation of the AI-generated base case

##### 1. Objective and authorisation

Implement a complete, functioning initial version of CourseCapture, a Python application for personal semester planning using course captures from the University of Lucerne.

We are a team of three students taking the course Programming and Computational Thinking. We have prepared a consolidated project specification, investigated the relevant source material, conducted technology experiments and designed the intended architecture and interfaces.

The lecturer has agreed to our approach of transparently generating an initial AI-supported implementation, which we will subsequently evaluate, understand, test and independently develop further as a team.

Create the best coherent implementation you can reasonably achieve within the agreed project scope.

You are authorised to directly create and modify files within the CourseCapture implementation repository, establish the development environment, install the required project dependencies, execute the application, run automated tests and correct implementation problems.

Before implementation, inspect the designated materials and establish a concise implementation plan. Briefly communicate your understanding of the application, the significant implementation challenges and your proposed approach. Then proceed autonomously with implementation, testing and verification within the same task.

Resolve ordinary implementation decisions independently. Ask us when a consequential unresolved decision or genuine blocker requires our involvement. You may also request targeted manual verification from us as described in Section 6.

Treat this as one connected implementation task. You may internally plan, implement, execute, inspect, test and revise the application as necessary.

Do not commit or push changes to Git. We will manually evaluate the completed base case before authorising its initial commit.

Do not modify our preparation documents, experimental results, original captures, lecture materials or unrelated files.

##### 2. Workspace and authoritative context

The implementation repository is located at:

```text
/Users/justinkuchler/Desktop/CourseCapture
```

The reference workspace is located at:

```text
/Users/justinkuchler/Desktop/UniLU Vorlesungen/HS26/Programming and computational thinking
```

The following paths are relative to the reference workspace.

| Source | Purpose |
|---|---|
| `project/docs/product-design-v3.md` | Authoritative functional specification, architecture, interfaces, testing principles and acceptance criteria |
| `project/docs/capture-field-map.md` | Source characteristics, relevant fields, variations and additional observations |
| `project/docs/ocr-experiments.md` | Empirical basis for OCR and image processing decisions |
| `project/docs/streamlit-experiment.md` | Empirical basis for the proposed interface and export technologies |
| `project/experiments/` | Experimental implementations and saved results |
| `project/Screencaptures/` | Actual PDF and PNG input material |
| `course-material/` | Lecture concepts and programming conventions |
| `code/` | Lecturer's Python examples |

Read the complete V3 specification carefully before starting implementation. Familiarise yourself with the designated supporting materials and inspect the existing repository.

V3 and these implementation instructions establish the current project requirements and intended design.

Historical project development is outside the scope of this implementation task. Do not consult earlier specifications, previous application implementations, historical project discussions, superseded development plans or other historical project context. Do not attempt to reconstruct previous decisions or reconcile V3 with earlier versions.

Do not consult the course textbook for this implementation.

Use the designated supporting documents, experimental evidence and actual course captures for their specified purposes. Where exploratory material contains earlier ideas or alternative approaches, the decisions established in V3 take precedence.

Distinguish established requirements from illustrative examples, experimental findings and potential additions. The potential additions collected in the Capture Field Map are outside the intended base case.

##### 3. Course alignment, implementation quality and technical judgment

Actively inspect the relevant lecture slides and the lecturer's own Python examples before making substantial implementation decisions.

Familiarise yourself with the programming concepts, syntax, naming conventions, function design, data structures, control flow, testing approaches and reasoning taught in the course. Use these as concrete guidance throughout the implementation.

Pay particular attention to decomposition and abstraction, function specifications, lists and dictionaries, mutability, testing, debugging, exception handling, object-oriented programming and computational efficiency.

Follow the lecturer's current project template and established Python best practices. Where individual lecture examples simplify a concept for teaching purposes, apply the corresponding project-level conventions required by the repository.

Prioritise:

- Clear, idiomatic and well-structured Python.
- Meaningful and consistent English names.
- Understandable functions with clearly defined responsibilities.
- Appropriate data structures and readable control flow.
- Useful docstrings and comments explaining significant assumptions and non-obvious reasoning.
- Appropriate exception handling and understandable feedback when something goes wrong.
- Reproducibility, maintainability and practical usability.

Use more advanced Python techniques and external libraries where they provide a meaningful benefit. Exercise judgment about whether their advantages justify their complexity.

Do not deliberately introduce imperfections, inefficient solutions, incomplete functionality or avoidable technical weaknesses to imitate student work or create artificial opportunities for subsequent improvement.

Equally, avoid unnecessary abstraction, elaborate design patterns, excessive architectural layers, speculative functionality and premature optimisation.

###### Judgment and implementation decisions

Our preparation establishes the intended functionality, architectural responsibilities and relevant constraints. Several implementation decisions have deliberately been left open.

Exercise independent technical judgment when resolving these decisions. Consider the actual requirements, available evidence, expected usage, course context, maintainability and practical benefit of each approach.

Avoid introducing additional mechanisms solely to accommodate speculative edge cases, hypothetical future extensions or theoretical improvements in robustness.

Where an implementation choice provides a meaningful improvement in correctness, usability, clarity or maintainability, use it even if it was not explicitly anticipated in the specification.

Distinguish necessary implementation decisions from additional product functionality. Remain within the established core scope and explain consequential decisions you make independently.

##### 4. Project-specific implementation considerations

###### Architecture and functionality

Implement all seven core requirements of V3, including their interaction and the relevant clarifications in the architecture, interface and testing sections.

Develop one integrated Python application following the functional responsibilities established in the Container View.

Choose the actual organisation of Python files, functions and data structures according to their practical purpose. A functional responsibility does not automatically require a separate class, directory or additional architectural layer.

The JSON examples in V3 illustrate the intended information and relationships. Choose appropriate Python representations without unnecessarily serialising information between components.

Keep the processing logic sufficiently independent of Streamlit to support meaningful testing and subsequent development.

###### OCR, interpretation and experimental evidence

Our AI-assisted experiments investigated the suitability of technologies and approaches. The experimental code was not comprehensively reviewed by the team.

Evaluate independently whether experimental implementations, data structures or algorithms are suitable for reuse. Follow the established technology decisions in V3 while retaining responsibility for the quality of the actual implementation.

Repeating the original feasibility investigations is unnecessary unless a concrete implementation problem warrants further investigation.

The OCR experiments demonstrated that all 41 reference appointments were correctly recognised in the investigated text output with respect to their dates, times and locations. The reliable automatic assignment and interpretation of this information into structured course records remains a central implementation challenge.

Use the recognised words, spatial relationships and page information to associate the relevant field labels and contents. Account for the source variations established in the Capture Field Map and V3.

Avoid hardcoding coordinates, course names or values specific to individual reference examples. The application should work with other captures of the investigated UniLU layout.

Use our actual course captures and saved OCR results to guide and evaluate your implementation.

###### Additional observation concerning background colours

During our interface discussions, we identified that the alternating grey and white backgrounds of the UniLU course tables may provide useful information about field boundaries. A preliminary investigation detected these background transitions in our collected material. Further context is available in observation 13 of the Capture Field Map.

Consider this observation when designing the interpretation logic.

Use background information if it genuinely simplifies the overall implementation while reliably fulfilling the functional requirements. Assess simplicity in terms of readability, comprehensibility, maintainability and the number of assumptions and special cases required.

If a straightforward position-based approach satisfactorily fulfils the requirements, prefer that solution. Avoid additional background analysis, redundant interpretation mechanisms or fallback systems solely for hypothetical improvements in robustness.

There is no requirement to implement and experimentally compare both approaches.

###### Application state and consistency

Pay particular attention to the interaction between the individual parts of the application.

The currently applied course information, appointments and selection must consistently determine the overview, data validation, conflict detection, credit calculation and exports.

Ensure that ordinary Streamlit interactions, switching between courses, changing selections and uploading additional captures do not overwrite previously applied changes.

Avoid maintaining several independently editable representations of the same information. Preserve the association with the source preview throughout the session.

Handle uncertain information in accordance with V3. Never silently invent course information, appointments or credit values.

Pay particular attention to the established distinctions between:

- Undetermined credits and valid zero credits.
- Invalid time intervals and valid overlapping appointments.
- Explicit examination appointments and ordinary teaching appointments.
- Course selection and individual appointment inclusion.

Verify that changes affecting several parts of the application are consistently reflected throughout the subsequent processing.

###### User interface and practical usability

Create a clear, coherent and functional Streamlit interface suitable for personal semester planning.

Use the System Context View, functional requirements and actual course captures to guide the interaction design. Exercise independent judgment about the most useful layout.

The primary objective is a usable semester schedule that can be imported into a personal calendar. The CSV provides a supplementary way of retaining the assembled and corrected course information.

Make it convenient to compare information with the original captures, apply corrections, experiment with different course combinations, understand relevant warnings and obtain the intended downloads.

Use German for the student-facing interface and messages, following the terminology of V3. Preserve the original language of the extracted course information.

Prioritise clarity and practical usability. Avoid unnecessary interface complexity.

##### 5. Repository and technical environment

The existing GitHub repository is based on the lecturer's current recommended Python project template. Its development environment, tooling and configuration form part of the course-aligned approach to this project.

Follow the actual repository setup, including:

- Python 3.15.
- `uv`, `pyproject.toml` and `uv.lock`.
- The package structure under `src`.
- The Makefile workflow.
- Ruff.
- BasedPyright.
- Import Linter.
- pytest and the existing coverage configuration.

An older Python Project Setup Guide in the university materials describes a previous workflow using venv, pip and different development tools. Disregard that guide for this implementation. The current repository template takes precedence.

Replace the template placeholders and sample application with the actual CourseCapture implementation. Update package names, dependencies, entry points, tests, coverage targets and import contracts appropriately.

Follow the naming, import, formatting, typing, docstring and testing conventions established by the repository configuration. Retain meaningful module dependency checks consistent with the application architecture.

Respect the existing coverage configuration, including the 80% minimum and enabled Branch Coverage. Investigate issues properly. Do not silently weaken quality controls, exclude relevant code from evaluation or introduce artificial tests merely to satisfy a numerical threshold.

Establish the required local environment using the existing project tooling. Install or provision the required Python version through uv if necessary.

The existing OCR experiments were conducted with Python 3.14. Verify that the selected implementation and dependencies work with the repository's intended Python environment. Investigate any incompatibilities and explain significant necessary deviations from the established setup.

Provide a concise, useful README covering installation, external prerequisites, execution and testing. Account for Tesseract and its German and English language data as external dependencies.

The team should be able to reproduce the application on their own computers using the repository and documented setup. Consider macOS and Windows. Avoid hardcoded local filesystem paths and dependencies on the reference workspace during ordinary application use.

##### 6. Testing and verification

Follow the testing principles and functional acceptance criteria established in V3.

Implement and execute meaningful automated tests using pytest and assert, including appropriate Unit Testing and Integration Testing.

Select test cases based on the specified behaviour, relevant input variations, natural partitions and boundary conditions. Inspect the implementation to identify important processing paths that require additional verification.

Keep the scope and complexity of the tests proportionate to the functionality being tested. Tests should be understandable, useful for debugging and suitable for subsequent development by the team.

Use the actual course captures and existing experimental results during implementation and verification.

In particular:

- Verify the interpretation of the four reference PDFs, including the expected 41 appointments.
- Use additional captures to assess relevant variations beyond the four reference examples.
- Verify PNG processing and the mixed-semester warning.
- Verify the important validation, selection, credit calculation and conflict-handling behaviour specified in V3.
- Verify that applied corrections consistently affect the relevant subsequent processing.
- Verify the programmatically generated CSV and ICS contents where appropriate, including corrected information, examination designations and Swiss local times.

Use prepared examples or suitable test fixtures where they make testing reproducible and efficient. Avoid repeatedly performing expensive OCR operations for tests that only concern subsequent processing.

Ensure that the repository's automated test suite can be executed independently of the original local reference workspace. Use small, purposeful test fixtures where appropriate.

Run the relevant repository quality checks, including `make check`. Verify that the application starts and that its important interactions work as intended in the available environment.

**Manual verification during implementation**

Prefer efficient programmatic verification wherever practical. Avoid spending disproportionate time and computational resources on repetitive browser interactions, screenshot inspection or manual visual comparisons of documents and application outputs.

We are available to assist with targeted manual checks during implementation. Where a visual or interactive check can be performed more efficiently by a team member, ask us to perform it. Provide concise instructions describing what to open, which actions to take and what observations you need from us.

Use the reported observations to investigate and correct implementation problems as necessary. Continue other independent implementation and testing work where possible while awaiting our response.

Targeted visual inspection remains appropriate when it materially helps you understand the source material, diagnose a problem or verify the implementation efficiently. Our availability for manual checks does not replace meaningful automated testing.

Investigate failures and correct significant implementation problems before concluding the task.

Our team will independently perform the manual end-to-end acceptance scenario described in V3, including opening the downloaded CSV in a spreadsheet application and importing the ICS file into a real calendar. You do not need to operate external calendar or spreadsheet applications on our behalf.

A separate regression testing process is outside the immediate generation task. The automated tests created during implementation should provide a useful foundation for our subsequent team development.

##### 7. Completion and transparency

The intended result is a complete, functioning application that fulfils the agreed core requirements and is ready for our manual functional acceptance.

Before concluding, critically review the implementation against V3. Resolve significant inconsistencies, missing core functionality and evident technical problems within the authorised task.

Provide a clear completion report covering:

1. The implemented application and how to install and run it.
2. The organisation of the code and the responsibilities of the main modules.
3. Significant implementation decisions you made independently and the reasoning behind them, particularly concerning OCR interpretation, shared data structures and session management.
4. Any material deviations from V3 or the existing repository template and their justification.
5. The automated tests and quality checks executed, their actual results and the extent of verification using real captures.
6. Known limitations, unresolved problems and anything that could not be verified in the available environment.
7. The remaining manual acceptance steps for our team.

Distinguish clearly between verified behaviour, expected behaviour and functionality that still requires manual verification.

Do not claim successful verification of operating systems or external applications that you have not actually tested.

Avoid creating additional documentation files, development infrastructure or unrelated functionality without a concrete purpose.

Leave the completed implementation and its tests available for our review in the repository. Do not create a Git commit, push changes or modify our reference material.

---

## CourseCapture – Targeted corrections following manual functional acceptance

We have completed our extensive manual functional review of the AI-generated CourseCapture base case.

The implementation has performed successfully across all seven core requirements of V3. We have manually verified the principal end-to-end acceptance scenario, including the processing of the four reference PDFs, additional captures, PNG processing, editing, selection, credit calculation, conflict detection, validation and both exports.

We successfully opened the CSV in Excel and imported the ICS into a separate calendar. The final selection contained five courses, 17 credits and 43 calendar appointments. The corrected room, examination designation, excluded appointment, accepted overlaps and Swiss local times were preserved correctly.

During our review, we identified several targeted opportunities for correction and refinement before accepting and committing the AI-generated base case.

### 1. Scope and working principles

Continue working on the existing implementation in:

```text
/Users/justinkuchler/Desktop/CourseCapture
```

The existing V3 specification, original implementation instructions and established working principles remain applicable. The specific adjustments described below take precedence where they refine the original instructions.

You are authorised to modify the application, its tests and directly affected documentation within the implementation repository, execute the application and automated tests, and correct problems arising from these changes.

Preserve the functioning application, its established architecture and existing behaviour except where specific adjustments are requested below.

The requested refinements vary in importance. Exercise technical judgment when implementing them and consider their practical benefit relative to the additional complexity, implementation effort and maintenance requirements.

Prefer straightforward solutions using the existing application structure and technologies.

If a comparatively minor improvement would require disproportionate complexity, additional dependencies, fragile workarounds or substantial restructuring, retain the simpler implementation and explain the remaining limitation and your reasoning.

In particular, avoid introducing speculative robustness mechanisms, unnecessary abstractions or elaborate interface workarounds merely to fulfil every individual suggestion.

The objective remains a coherent, reliable and maintainable base case that we can understand and independently develop further as a team.

Do not introduce additional product functionality outside the requested scope.

Do not modify our reference material, specification, experimental results or original captures.

Do not commit or push changes to Git.

### 2. Local development environment

During our independent review, we identified a machine-specific issue affecting the virtual environment inside the iCloud-synchronised Desktop repository.

We have established and successfully verified a separate local virtual environment outside the synchronised directory.

Use the following environment setting for project execution, dependency management and verification commands on this Mac:

```bash
export UV_PROJECT_ENVIRONMENT="$HOME/.local/share/uv/envs/coursecapture"
```

Ensure this setting is applied to the relevant shell commands, including commands executed in separate shell sessions.

The external environment has been successfully verified using the existing lockfile, Python 3.15.2, `make check`, all 21 automated tests and `make run`.

Retain the existing repository configuration and portable installation instructions. Do not introduce machine-specific paths into the shared implementation, modify global shell configuration or attempt to repair the original local virtual environment.

### 3. Strengthen the existing automated tests

The existing automated tests and repository quality controls are generally satisfactory. However, our independent investigation demonstrated specific weaknesses in the meaningfulness of some tests despite the achieved 96.16% coverage.

Address the following deficiencies proportionately.

#### 3.1 Spatial reconstruction of OCR information

During an isolated experiment, we temporarily removed the horizontal sorting of recognised words within reconstructed visual lines.

All 21 existing automated tests continued to pass. However, processing the saved first-page OCR results of our four reference courses then produced zero valid appointments out of the expected 41.

The existing prepared interpretation test represents an entire appointment as a single OCR word, which simplifies away an important part of the actual reconstruction problem.

Add or refine a compact automated test using realistic individually positioned OCR words.

The test should meaningfully cover:

- Individual words belonging to appointment lines.
- Small variations in vertical position within the same visual line.
- Input ordering that differs from the actual horizontal reading order.
- At least two separate appointment lines.
- Independently established expected structured appointment information.

You may use a small relevant excerpt of our existing OCR results as orientation or construct an equivalent concise example.

Ensure that the test meaningfully detects incorrect horizontal reconstruction.

Keep the test independent of the external reference workspace and avoid requiring actual Tesseract execution during ordinary automated testing.

#### 3.2 Independent verification of CSV completeness

During another isolated experiment, we removed the contact information from the shared overview output. All existing automated tests continued to pass despite the resulting omission from the CSV.

The current comparison against `overview(course)` is useful for checking consistency, but both the expected and actual results depend on the same implementation.

Extend the existing export verification with independently established expected values for the relevant course information and appointments.

Verify the presence and correct representation of the seven intended fields:

- Kurs
- Semester
- Dozierende
- Kontakt
- Abschlussform
- Credits
- Termine

Use the existing prepared examples where appropriate.

#### 3.3 Meaningful verification of validation notices

Where existing tests only verify the number of generated notices, strengthen them to establish that the intended warnings are actually produced.

This applies particularly to different semesters, missing locations and unresolved credits.

Verify the relevant meaning and affected course or appointment where appropriate. Avoid unnecessarily coupling tests to exact editorial wording that may reasonably change.

Retain the existing testing approach, enabled branch coverage and minimum coverage requirements. Do not introduce a new testing framework or pursue additional coverage solely for numerical reasons.

### 4. Credit interpretation

The actual captures of Causal Analysis and its tutorial contain multiple assessment entries associated with different modules, despite those entries specifying the same numerical credit value.

The current implementation leaves the credit value unresolved whenever multiple credit entries occur.

Investigate a simple extension of the existing interpretation logic that automatically assigns a credit value when all relevant assessment alternatives explicitly establish the same unambiguous numerical value.

Expected behaviour includes:

- A single unambiguous value continues to be assigned automatically.
- Multiple complete alternatives explicitly specifying 6 credits each may result in 6 credits.
- Multiple complete alternatives exclusively specifying 0 credits may result in 0 credits.
- Different numerical alternatives remain unresolved.
- Unclear or incomplete alternatives remain unresolved.

Retain the original assessment information where multiple entries are present so that students can still verify the alternatives.

Avoid inferring a definitive value merely because all successfully extracted numbers happen to agree when other alternatives remain unclear.

Implement this refinement if it can be achieved with straightforward, reliable logic. Otherwise, retain the existing conservative interpretation and explain the limitation.

Add proportionate automated verification for any changed behaviour.

### 5. Course overview and semester schedule

The existing expandable individual course overviews make it inconvenient to compare the selected courses directly.

Replace the individual expandable course overviews with a consolidated course information table.

The intended presentation within **Semesterplan & Export** is:

1. **Kursübersicht**
2. A table containing one row per selected course.
3. The total credits and number of selected courses.
4. **Semesterplan**
5. The chronological appointment table.
6. The number of included valid appointments.
7. The relevant validation information, conflict detection and export functionality.

The consolidated course overview should include:

- Kurs
- Semester
- Dozierende
- Kontakt
- Abschlussform
- Credits

Keep appointment-specific information, including individual rooms, dates and times, in the chronological appointment table.

Preserve the existing distinction between unresolved credits and valid zero credits.

Consider the readability of long course titles, several lecturers, multiple contact addresses and longer assessment descriptions when choosing the table presentation.

Avoid redundant presentation of identical information or unnecessarily elaborate table customisation.

Preserve the existing export contents and underlying shared course representation.

### 6. Source preview and editing layout

Our manual review established that the current source preview is too small for convenient comparison alongside the editable information.

The existing fullscreen functionality works and provides a readable source image, although its control appears partially hidden and occasionally behaves inconsistently when hovering over it.

We also observed that the current editing fields occupy considerably more horizontal space than necessary.

Investigate a more efficient allocation of the available space.

Our preferred starting arrangement is:

- Approximately 35% of the available width for editing the Kursangaben.
- Approximately 65% for the source preview.
- The editable appointment table underneath, using the available full width.

Use reasonable judgment regarding the exact proportions and arrangement.

Preserve adequate visibility of longer course information and ensure the appointment table remains convenient to use.

Investigate whether the existing preview can be displayed at a larger initial scale within a scrollable area while preserving access to the complete source image. The user should be able to adjust their view where practical.

First assess whether the improved layout already provides adequate readability.

Improve the accessibility and placement of the existing fullscreen functionality where reasonably achievable with standard Streamlit functionality.

Avoid automatic cropping, unnecessary image-processing logic, additional OCR execution, new dependencies and complex custom viewers.

Retain the original source preview and support for multipage captures.

If the remaining fullscreen issues are inherent limitations of the existing Streamlit component and cannot be reasonably addressed, explain this instead of introducing fragile workarounds.

### 7. Consistent availability of exports

Currently, the CSV download is available before conflict detection has been activated, while the ICS download requires conflict detection.

Following our manual review, we have decided that both downloads should follow a consistent interaction procedure.

Make both CSV and ICS downloads unavailable until the user has activated **Überschneidungen prüfen** and the relevant conflicts have been evaluated and displayed.

Preserve the existing behaviour of automatically recalculating and displaying current conflicts following subsequent applied changes or selection changes once conflict detection has been activated.

Retain the established distinctions:

- Valid overlapping appointments remain exportable.
- Invalid included appointments prevent both exports until corrected or excluded.
- Different semesters, missing locations and unresolved credits do not independently prevent export.
- At least one selected course is required.
- Calendar export requires at least one valid included appointment.

Update the accompanying explanatory interface text so that it clearly describes the availability of both downloads.

Add or adjust appropriate automated verification of the changed behaviour.

### 8. Interface terminology and explanations

#### 8.1 Assessment field

Rename the editable field currently labelled:

```text
Abschlussform / Credits
```

to:

```text
Abschlussform
```

Retain the separate numerical Credits input and its existing standard Streamlit behaviour.

Preserve assessment descriptions containing multiple credit alternatives where appropriate.

#### 8.2 Appointment table

Change the visible appointment selection column label from:

```text
Dabei
```

to:

```text
Berücksichtigen?
```

Change the visible examination column label from:

```text
Prüfung
```

to:

```text
Prüfung?
```

Ensure that the column headings remain readable.

Below the editable appointment table, include the following concise explanations:

**Berücksichtigen?** Nur ausgewählte Termine werden im Semesterplan, bei der Konflikterkennung und in den Exporten berücksichtigt.

**Prüfung?** Kennzeichnet den Termin als Prüfung. Im Semesterplan wird die Kennzeichnung angezeigt, in beiden Exporten erhält der Termin den Zusatz «Prüfung».

Retain the underlying functionality and update directly affected tests and README references.

### 9. Feedback following applied changes

During manual testing, we observed that the green confirmation banner displaying «Änderungen übernommen.» remains visible while subsequent changes are being entered within the same course.

This can create uncertainty about whether newly entered changes have already been applied.

Replace the persistent confirmation with a suitable temporary confirmation, preferably using native Streamlit functionality such as `st.toast()` if appropriate.

Preserve the explicit application of changes through the existing button.

Avoid introducing continuous tracking of pending input changes or unnecessary additional session-state management.

We also observed that applying changes can return the user to the **Semesterplan & Export** tab, interrupting continued editing.

Investigate whether the active **Angaben & Quellen** tab and currently selected course can be preserved when applying edits.

Implement this where it can be achieved reliably and straightforwardly. Avoid fragile browser manipulation or disproportionate additional complexity.

### 10. Verification and completion

Before concluding:

- Review the adjustments against the existing specification and the requested refinements.
- Verify that previously functioning core behaviour has been preserved.
- Execute the existing repository quality checks, including `make check`, using the designated external virtual environment.
- Verify relevant application interactions and changed behaviour.
- Preserve meaningful automated verification of the newly addressed testing deficiencies.
- Investigate and correct significant problems introduced by the changes.

Continue to prefer efficient programmatic verification. We remain available for targeted manual visual and interactive checks where these are more efficiently performed by a team member.

Our team will independently review the adjusted interface and repeat the relevant functional acceptance checks.

Provide a concise completion report covering:

1. Which requested corrections were implemented.
2. Which files were changed and the significant implementation decisions.
3. Which requested refinements were deliberately deferred or handled differently, including the reasons.
4. The automated tests and quality checks executed and their actual results.
5. Any remaining limitations or relevant manual verification steps.

Keep the existing implementation recognisable and avoid unrelated refactoring, additional functionality or unnecessary documentation.

Leave the completed implementation and tests available for our review in the repository.

**Do not create a Git commit, push changes or modify the reference material.**
