# OCR experiments and visible findings

We check whether OCR supplies readable text and positions for our UniLU
captures, and whether automatic table detection would simplify interpretation.
The trials are AI-assisted and use the real August course PDFs. They examine
recognition, reading order and table detection.

## OCR experiments and file processing

The saved results were produced on macOS with Python 3.14, Tesseract 5.5.3,
German and English language data, pytesseract 0.3.13, pypdfium2 5.14.0 and
Pillow 13.0.0. The two optional comparisons each have their own Python
environment. Their script headers give setup and run commands, including for
Windows. We verified the runs on macOS.

| Question | Run instructions | Saved evidence |
| --- | --- | --- |
| What does Tesseract read, and do resolution and word positions matter? | ocr_trial.py | Plain text and TSV |
| How do Tesseract and EasyOCR read the same full page? | easyocr_comparison.py | Comparison summary and text and boxes |
| Can img2table recover the appointment section? | img2table_trial.py | Table summary and cells and detected outlines |

## Real trial and resulting adjustment

Tesseract's quality guide suggests at least 300 DPI and notes that rescaling can
help. We rendered page 1 of the same Programming PDF at 300 and 450 DPI and
compared the results with the source. 450 DPI is the higher setting we tried.
[Tesseract quality guide](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html#rescaling) ·
Programming PDF

Search for `19.01.2027`. The room is `2.A07` in the PDF. Tesseract read
`2.407` at 300 DPI and `2.A07` at 450 DPI.
300-DPI text ·
450-DPI text

On page one of the PDF, place a ruler under `Abschlussform / Credits` and
follow the row to the right. It leads to `Exercises, presentations and project
report / 6 Credits`. In the plain 450-DPI text, the label is on line 49 and the
value is on line 116. The text file preserves Tesseract's reading order, which
in this case lists the labels together and the values later.

Open the 450-DPI TSV and compare lines 124 and 540. The first word of the label,
`Abschlussform`, starts 684 pixels from the left and 3660 from the top. The first
word of the value, `Exercises,`, starts 1114 pixels from the left and 3661 from
the top. The near-identical distance from the top is the same clue as the ruler.
We should retain those positions so we can associate labels with their values.
Plain 450-DPI text ·
450-DPI TSV

## Full-page engine comparison

We gave both engines identical full-page pixels at each DPI, with German and
English on CPU. Tesseract used automatic page segmentation (PSM 3). EasyOCR
used its usual recognition settings and internal 2560-pixel canvas. The text
files group boxes at similar heights into approximate lines, then read each
line from left to right. This can put a label beside its value. It can also put
unrelated text on the same line, so these files show reading order rather than
detected table cells. The JSON and marked images show the underlying words or
regions.

| Configuration | Date strings present | Selected phrases present | Observed OCR time |
| --- | ---: | ---: | ---: |
| Tesseract, 300 DPI | 7/7 | 7/8 | 1.64 s |
| EasyOCR, 300 DPI | 7/7 | 8/8 | 20.51 s |
| Tesseract, 450 DPI | 7/7 | 8/8 | 2.16 s |
| EasyOCR, 450 DPI | 7/7 | 8/8 | 18.42 s |

The counts check whether selected strings appear, so they can miss errors in
time punctuation and label recognition. Tesseract was faster at both settings
in this CPU trial. At 450 DPI it took 2.16 seconds versus 18.42 for EasyOCR,
about 8.5 times faster for the OCR step on this page. That matters when students
upload several captures. These single observations exclude rendering and model
loading and do not measure batch upload time.

Settings and results

We also checked all seven lines against the PDF. EasyOCR read the room
`2.A07` at both resolutions, including where Tesseract missed it at 300 DPI.
EasyOCR's 450-DPI output preserved all seven dates and locations, but read
`Termin/e` as `Terminle` and changed at least one time separator on each row.
For example, 29 September contains `16.15 20.00`. Tesseract at 450 DPI retained
the label and all seven dates, time ranges and rooms.
EasyOCR at 300 DPI ·
EasyOCR at 450 DPI ·
Tesseract at 450 DPI

## Table extraction: an actual alternative trial

The lecturer suggested extracting table structure to simplify interpretation.
We used img2table with Tesseract on the 450-DPI Programming page. We tried the
original page, a crop around the table, that crop with increased contrast and
sharpness, the crop with implicit rows and columns switched off, and a
black-and-white version of the crop. The crop was chosen for this example.

Each configuration returned one table containing `Dozent/in`,
`Veranstaltungsart`, `Code` and `Semester`. None returned the appointment
section. Open the original outline and cell text alongside the PDF and the
plain OCR text. The outline ends above the appointments even though the plain
OCR text contains all seven.
Detected outline ·
Returned cells ·
Plain 450-DPI OCR

## Findings and where to inspect them

We ran Tesseract at 450 DPI on every page of the four contrasting August
captures and compared the appointment dates, times and locations with the
rendered PDFs. All 41 listed appointment rows matched on those fields. The
second pages contained continuation material or page controls. The appointment
and assessment examples below are on page one.

| Capture | What to check in the saved text |
| --- | --- |
| Programming | Seven explicit appointments with gaps. The last one is on 19 January 2027 in `2.A07`. Text |
| Data Handling | Five appointments. The first is online, 14:15–16:00, and the later four end at 18:00 in `4.B55`. Text |
| International Macroeconomics | Fourteen lectures plus a labelled exam. Both 14 December rows are present, the lecture 14:15–16:00 in HS 5 and the exam 14:15–15:15 in HS 1. Text |
| Ethics of AI | Fourteen appointments and the multiline assessment choices with 2, 3 and 0 credits. The optional `Weitere Daten` and `Schlagworte` labels are present. Text |

The field map links the four PDFs and identifies the fields relevant to course
planning. We recognise the whole page, then evaluate the fields we need, such
as appointment dates, times, rooms and assessment options. `Literatur` is
outside those checks. Its continuation on Programming page two provides a
visible example of an unrelated error. In the first line, the publication year
`2021` appears as `2U21`. This does not affect an appointment or assessment.
[Field map](capture-field-map.md#observed-differences-and-possible-handling) ·
Programming page-two text

To repeat the check, pass a PDF path to `ocr_trial.py` with `--dpi 450` and
repeat with `--page 2` for each two-page PDF. Each page produces one TXT and one
TSV. Data Handling has one page (two files), Ethics and Macroeconomics have
two each (four files each), and Programming has two pages plus the 300-DPI
trial of page one (six files). Programming is our resolution example. The
four-capture check uses 450 DPI to see how that setting handles different
course fields and appointment patterns.

## Design conclusion

For these captures, we choose Tesseract at 450 DPI. It supplied positioned text
for the relevant fields across four PDFs, preserved timetable notation on the
comparison page and ran faster in that trial. EasyOCR's correct reading of the
January room at 300 DPI shows where Tesseract was sensitive to the rendering
setting. The table trial gives us little reason to add img2table for this
layout. Direct Tesseract output supplied all the appointment text, and the
word coordinates give us a way to associate labels and values.

The engine and table comparisons each use one page. The broader check covers
four PDFs. PNG input goes to the same recognition step as a PDF rendered into
pixels. A PNG arrives with its pixel dimensions already fixed. A sharp PNG of
the same layout can be a good input, but the PDF trial did not compare separate
PNG captures of different sizes or quality.
