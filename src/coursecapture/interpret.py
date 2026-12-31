"""Recover UniLU table fields from spatially positioned words."""

import re
from statistics import median
from typing import TYPE_CHECKING

from coursecapture.model import Appointment, Course

if TYPE_CHECKING:
    from coursecapture.model import Page, Word


def _lines(page: Page) -> list[list[Word]]:
    """Return visual lines even when OCR read the two columns separately."""
    words = sorted(page.words, key=lambda word: word.center)
    if not words:
        return []
    tolerance = median(word.height for word in words) * 0.7
    lines: list[list[Word]] = []
    for word in words:
        if not lines or word.center - lines[-1][0].center > tolerance:
            lines.append([])
        lines[-1].append(word)
    for line in lines:
        line.sort(key=lambda word: word.left)
    return lines


def _fields(pages: list[Page]) -> dict[str, list[str]]:
    """Return label contents using the recurring left edge of the value column.

    Raises:
        ValueError: If no UniLU table can be located.

    """
    lines = [_lines(page) for page in pages]
    anchors = {"Dozent/in", "Semester", "Code", "Termin/e", "Veranstaltungsart"}
    rows = [row for row in lines[0] if row[0].text in anchors] if lines else []
    starts = [row[1].left for row in rows if len(row) > 1]
    if not starts:
        raise ValueError(
            "Keine UniLU-Kurstabelle erkannt. Vollständige Aufnahme prüfen."
        )
    # Scale the boundary on subsequent pages. Allow slight glyph offsets.
    offset = median(row[0].height for row in rows) / 2
    boundary = (median(starts) - offset) / pages[0].width
    header = lines[0][: lines[0].index(rows[0])]
    lines[0] = lines[0][len(header) :]
    # Titles are larger than table text and aligned with the labels.
    body_height = median(word.height for word in pages[0].words)
    title: list[str] = []
    for row in reversed(header):
        if row[0].left >= boundary * pages[0].width:
            continue
        if row[0].height < body_height * 1.15:
            break
        title.insert(0, " ".join(word.text for word in row))
    fields = {"title": title}
    label = ""
    for page, page_lines in zip(pages, lines, strict=True):
        for row in page_lines:
            if row[0].left < boundary * page.width:
                label = row[0].text
            value = " ".join(w.text for w in row if w.left >= boundary * page.width)
            if value:
                fields.setdefault(label, []).append(value)
    return fields


def _assessment_entry(text: str) -> tuple[str, float | None]:
    """Return a description and its single explicit credit value."""
    match = re.fullmatch(
        r"(.*?)(?:/\s*|^)(\d+(?:[.,]\d+)?)\s+Credits?(\s*\(.*\))?", text, re.I
    )
    if not match or len(re.findall(r"\bCredits?\b", text, re.I)) != 1:
        return text, None
    description, number, note = match.groups()
    # "2 / 3 Credits" still describes a choice despite a single unit.
    if re.search(r"\d\s*$", description):
        return text, None
    return (description.rstrip() + (note or "")).strip(), float(
        number.replace(",", ".")
    )


def assessment_details(text: str) -> tuple[str, float | None]:
    """Return all alternatives intact and only their shared explicit value."""
    entries: list[str] = []
    for line in text.splitlines():
        # The credit suffix or a parenthesised module note may wrap.
        if entries and (
            entries[-1].count("(") > entries[-1].count(")") or line.startswith("/")
        ):
            entries[-1] += " " + line
        else:
            entries.append(line)
    if any(entry.count("(") != entry.count(")") for entry in entries):
        return text, None
    if len(entries) == 1:
        return _assessment_entry(entries[0])
    # Keep None in the set so an incomplete option cannot be overlooked.
    values = {_assessment_entry(entry)[1] for entry in entries}
    return text, values.pop() if len(values) == 1 else None


EXAM = re.compile(r"\((?:Pr[üu]fung|Exam|Examination)\)", re.I)


def _appointment(number: int, line: str) -> Appointment:
    """Return one editable row, preserving incomplete date and time values."""
    exam = EXAM.search(line)
    if exam:
        line = line.replace(exam[0], "")
    time_part, _, location = line.partition("Uhr")
    date = re.search(r"\b\d{1,2}\.\d{1,2}\.\d{4}\b", time_part)
    times = time_part[date.end() :] if date else time_part
    parts = re.split(r"[-\u2013\u2014]", times, maxsplit=1)
    start = re.search(r"\b\d{1,2}:\d{2}\b", parts[0])
    end = re.search(r"\b\d{1,2}:\d{2}\b", parts[1]) if len(parts) > 1 else None
    return Appointment(
        number,
        date[0] if date else "",
        start[0] if start else "",
        end[0] if end else "",
        location.strip(" ,"),
        bool(exam),
    )


def interpret(pages: list[Page]) -> Course:
    """Return a course from one capture in page order."""
    fields = _fields(pages)
    assessment, credits = assessment_details("\n".join(fields.get("Abschlussform", [])))
    contacts = re.findall(r"[\w.+-]+@[\w.-]+\.\w+", " ".join(fields.get("Kontakt", [])))
    appointments: list[Appointment] = []
    for line in fields.get("Termin/e", []):
        # A long location can push the exam marker onto its own line.
        if appointments and EXAM.fullmatch(line):
            appointments[-1].exam = True
        else:
            appointments.append(_appointment(len(appointments) + 1, line))
    return Course(
        " ".join(fields["title"]),
        " ".join(fields.get("Semester", [])),
        "\n".join(fields.get("Dozent/in", [])),
        "\n".join(contacts),
        assessment,
        credits,
        appointments,
    )
