"""Exercise selection, validation and export as a single planning workflow."""

import csv
from datetime import UTC, datetime
from io import StringIO

import pytest
from icalendar import Calendar

from coursecapture.export import calendar_ics, course_csv, overview
from coursecapture.model import Appointment, Course
from coursecapture.planning import conflicts, evaluate


def sample(title: str = "A") -> Course:
    """Return a course with overlapping teaching and exam rows."""
    return Course(
        title,
        "HS",
        "Müller",
        "a@example.org",
        "Test",
        None,
        [
            Appointment(1, "14.09.2026", "14:15", "16:00", "HS 5"),
            Appointment(2, "14.09.2026", "14:15", "15:15", "HS 1", exam=True),
        ],
    )


@pytest.mark.parametrize(
    ("day", "start", "end"),
    [
        ("31.02.2026", "12:00", "13:00"),
        ("", "12:00", "13:00"),
        ("14.09.2026", "16:75", "17:00"),
        ("14.09.2026", "10:00", ""),
        ("14.09.2026", "14:00", "14:00"),
        ("14.09.2026", "15:00", "14:00"),
    ],
)
def test_invalid_row(day: str, start: str, end: str) -> None:
    """Keep bad rows editable while rejecting both exports until exclusion."""
    course = sample()
    row = course.appointments[0]
    row.date, row.start, row.end = day, start, end
    plan = evaluate([course])
    assert len(plan.events) == 1 and not conflicts(plan.events)
    assert "Termin 1" in plan.errors[0]
    assert (row.date, row.start, row.end) == (day, start, end)
    for export in (calendar_ics, course_csv):
        with pytest.raises(ValueError):
            _ = export(plan)
    row.included = False
    assert len(Calendar.from_ical(calendar_ics(evaluate([course]))).events) == 1


def test_combination() -> None:
    """Recompute mixed semesters, missing rooms, credits and touching boundaries."""
    a, b = sample(), sample("B")
    b.semester = "FS"
    b.credits = 4.5
    b.appointments = [Appointment(1, "14.09.2026", "16:00", "17:00", "")]
    plan = evaluate([a, b])
    assert plan.credits is None
    assert any("Semester" in n and "unterschied" in n for n in plan.notices)
    assert any("A:" in n and "Credits" in n and "offen" in n for n in plan.notices)
    assert any("B:" in n and "Ort" in n and "1" in n for n in plan.notices)
    assert len(Calendar.from_ical(calendar_ics(plan)).events) == 3
    assert conflicts(plan.events) == [
        "14.09.2026, 14:15 bis 15:15 · A (Termine 1 und 2)"
    ]
    a.credits = 0
    assert evaluate([a, b]).credits == 4.5
    a.appointments[0].included = False
    b.appointments[0].start = "15:00"
    assert conflicts(evaluate([a, b]).events) == ["14.09.2026, 15:00 bis 15:15 · A / B"]
    a.selected = False
    assert not conflicts(evaluate([a, b]).events)
    a.selected = True
    assert not a.appointments[0].included
    a.appointments[1].included = False
    assert any("Keine Termine" in n for n in evaluate([a]).notices)


def test_corrections() -> None:
    """Compare corrected overview, parsed CSV and UTC instants across seasons."""
    course = sample("Ökonomie; Übung")
    other = sample()
    other.selected = False
    course.credits = 2
    row = course.appointments[0]
    row.date, row.start, row.location = "19.01.2027", "13:15", "Raum, neu"
    row.exam = True
    plan = evaluate([course, other])
    assert not conflicts(plan.events)
    data = course_csv(plan).decode("utf-8-sig")
    records = list(csv.DictReader(StringIO(data), delimiter=";"))
    assert records == [overview(course)]
    assert records == [
        {
            "Kurs": "Ökonomie; Übung",
            "Semester": "HS",
            "Dozierende": "Müller",
            "Kontakt": "a@example.org",
            "Abschlussform": "Test",
            "Credits": "2",
            "Termine": "19.01.2027 13:15 - 16:00 Raum, neu (Prüfung)\n"
            + "14.09.2026 14:15 - 15:15 HS 1 (Prüfung)",
        }
    ]
    autumn, winter = Calendar.from_ical(calendar_ics(plan)).events
    assert autumn.decoded("dtstart") == datetime(2026, 9, 14, 12, 15, tzinfo=UTC)
    assert winter.decoded("dtstart") == datetime(2027, 1, 19, 12, 15, tzinfo=UTC)
    assert winter.decoded("dtend") == datetime(2027, 1, 19, 15, tzinfo=UTC)
    assert str(winter["location"]) == "Raum, neu"
    assert str(winter["summary"]) == "Ökonomie; Übung (Prüfung)"
    assert winter["uid"] != autumn["uid"]
