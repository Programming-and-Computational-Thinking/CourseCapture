"""Build both downloads from the same evaluated selection."""

import csv
from datetime import UTC, datetime
from io import StringIO
from typing import TYPE_CHECKING
from uuid import uuid4

from icalendar import Calendar, Event

if TYPE_CHECKING:
    from coursecapture.model import Appointment, Course
    from coursecapture.planning import Plan


def _check(plan: Plan) -> None:
    """Reject incomplete exports.

    Raises:
        ValueError: For invalid included appointments or an empty selection.

    """
    if plan.errors or not plan.courses:
        raise ValueError("Auswahl und Termine vor dem Export prüfen.")


def appointment_text(row: Appointment) -> str:
    """Return a compact line for the overview and CSV."""
    suffix = " (Prüfung)" if row.exam else ""
    return f"{row.date} {row.start} - {row.end} {row.location}".strip() + suffix


def overview(course: Course) -> dict[str, str]:
    """Return the visible course fields in export order."""
    return {
        "Kurs": course.title,
        "Semester": course.semester,
        "Dozierende": course.lecturers,
        "Kontakt": course.contacts,
        "Abschlussform": course.assessment,
        "Credits": "" if course.credits is None else f"{course.credits:g}",
        "Termine": "\n".join(
            appointment_text(a) for a in course.appointments if a.included
        ),
    }


def course_csv(plan: Plan) -> bytes:
    """Return one semicolon-delimited record per course with UTF-8 signature."""
    _check(plan)
    output = StringIO(newline="")
    rows = [overview(c) for c in plan.courses]
    writer = csv.writer(output, delimiter=";")
    writer.writerows([rows[0].keys()])
    writer.writerows(row.values() for row in rows)
    return output.getvalue().encode("utf-8-sig")


def calendar_ics(plan: Plan) -> bytes:
    """Return UTC events converted from Swiss local time on each date."""
    _check(plan)
    calendar = Calendar()
    calendar.add("prodid", "-//CourseCapture//Semesterplanung//DE")
    calendar.add("version", "2.0")
    now = datetime.now(UTC)
    for item in plan.events:
        event = Event()
        event.add("uid", f"{uuid4()}@coursecapture.local")
        event.add("dtstamp", now)
        event.add("dtstart", item.start.astimezone(UTC))
        event.add("dtend", item.end.astimezone(UTC))
        suffix = " (Prüfung)" if item.appointment.exam else ""
        event.add("summary", item.course.title + suffix)
        event.add("location", item.appointment.location)
        calendar.add_component(event)
    return calendar.to_ical()
