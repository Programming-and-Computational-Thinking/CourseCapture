# CourseCapture

CourseCapture erstellt aus vollständigen UniLU-Kursseiten einen persönlichen Semesterplan.
Die deutschsprachige Streamlit-App verarbeitet Dateien lokal. Die Planung bleibt nur
in der laufenden Sitzung erhalten. Ein Neuladen der Seite kann sie löschen.

## Einrichtung

Installiere [uv](https://docs.astral.sh/uv/) und Tesseract 5 mit deutschen und
englischen Sprachdaten. Python 3.15 und die Python-Pakete verwaltet uv.

- **macOS mit Homebrew** – `brew install uv tesseract tesseract-lang`
- **Windows** – Installiere uv und eine [Windows-Ausgabe von Tesseract](https://tesseract-ocr.github.io/tessdoc/Installation.html).
  Wähle Deutsch und Englisch aus und ergänze den Ordner mit `tesseract.exe`
  im Benutzer-PATH. Öffne danach ein neues Terminal.

Im Stammverzeichnis des Repositorys ausführen. In der Sprachliste müssen
`deu` und `eng` stehen.

```sh
tesseract --list-langs
uv sync --locked
uv run streamlit run src/coursecapture/app.py --server.address 127.0.0.1
```

Mit Make stehen auch `make install` und `make run` zur Verfügung.
Im Browser [127.0.0.1:8501](http://127.0.0.1:8501) öffnen. Mit Strg+C im Terminal beenden.

## Planung

1. Links eine oder mehrere Dateien hochladen. Pro Kurs eine vollständige PNG-
   oder PDF-Aufnahme verwenden. Mehrseitige PDFs sind möglich. Identische Dateien
   werden innerhalb einer Sitzung nur einmal eingelesen.
2. Unter **Angaben & Quellen** den gewählten Kurs mit der Vorschau vergleichen.
   OCR kann Räume verwechseln und Termine übersehen. Zellen per Doppelklick
   bearbeiten. **Berücksichtigen?** schliesst einen Termin in die Planung ein.
   **Prüfung?** kennzeichnet ihn im Semesterplan und in beiden Exporten.
   Stimmen alle ausdrücklich genannten Abschlussoptionen im Credit-Wert überein,
   übernimmt die App diesen Wert. Bei offenen Credits die Abschlussform mit
   der Quelle abgleichen und den passenden Wert eintragen. Vor einem
   Kurswechsel **Änderungen übernehmen** drücken.
3. Links Kurse an- und abwählen. Unter **Semesterplan & Export** die Kurse
   vergleichen und **Überschneidungen prüfen** drücken. Damit werden beide
   Downloads freigegeben und die Konflikte bei Änderungen neu berechnet.
   Ungültige Zeiten oder Daten vorher korrigieren oder den Termin ausschliessen.
   Gültige Überschneidungen sind erlaubt. Ohne eingeschlossene Termine ist
   nur die CSV verfügbar.
4. ICS in einen Kalender importieren. Schweizer Ortszeiten werden für jedes
   Datum nach UTC umgerechnet. CSV bei Bedarf mit UTF-8 und Semikolon als
   Trennzeichen öffnen. Termine stehen zeilenweise in einer Zelle pro Kurs.

## Entwicklung

`make check` führt alle Prüfungen aus. Ohne Make sind dieselben Schritte möglich.

```sh
uv run ruff check .
uv run ruff format --check .
uv run basedpyright
uv run lint-imports
uv run pytest
```

Die Tests verwenden kleine Beispieldaten und ersetzen den externen OCR-Aufruf.
Sie benötigen weder die Originalaufnahmen noch eine Tesseract-Installation.
Die Typdefinitionen in `typings/` beschreiben die verwendeten Aufrufe von
Bibliotheken mit fehlenden oder unvollständigen Typangaben.

Diese Ausgangsversion wurde mit KI-Unterstützung erstellt. Die fachliche
Abnahme einschliesslich Tabellen- und Kalenderimport übernimmt das Projektteam.
