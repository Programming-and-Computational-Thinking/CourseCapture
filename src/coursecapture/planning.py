"""Evaluate only applied values, selected courses and included appointments."""

import re
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime
from itertools import combinations
from typing import TYPE_CHECKING
from zoneinfo import ZoneInfo

if TYPE_CHECKING:
    from coursecapture.model import Appointment, Course

ZURICH = ZoneInfo("Europe/Zurich")


@dataclass(frozen=True)
class Event:
    """Associate a valid Swiss time interval with its original row."""

    course: Course
    appointment: Appointment
    start: datetime
    end: datetime


@dataclass(frozen=True)
class Plan:
    """Collect the results for a single evaluation of the current selection."""

    courses: list[Course]
    events: list[Event]
    credits: float | None
    notices: list[str]
    errors: list[str]


def _local_time(day: str, clock: str) -> datetime:
    """Return a validated Swiss time.

    Raises:
        ValueError: For incomplete or invalid input.

    """
    if not re.fullmatch(r"\d{1,2}\.\d{1,2}\.\d{4}", day) or not re.fullmatch(
        r"\d{1,2}:\d{2}", clock
    ):
        raise ValueError
    return datetime.strptime(f"{day} {clock}", "%d.%m.%Y %H:%M").replace(tzinfo=ZURICH)


def evaluate(courses: list[Course]) -> Plan:
    """Return warnings, blocking errors, valid events and the credit total."""
    selected = [c for c in courses if c.selected]
    notices: list[str] = []
    errors: list[str] = []
    events: list[Event] = []
    total: float | None = 0.0
    if len({c.semester for c in selected if c.semester}) > 1:
        notices.append("Die Auswahl enthält unterschiedliche Semester.")
    for course in selected:
        name = course.title or "Kurs ohne Titel"
        if course.credits is None:
            total = None
            notices.append(f"{name}: Credits noch offen.")
        elif total is not None:
            total += course.credits
        included = [a for a in course.appointments if a.included]
        if not included:
            notices.append(f"{name}: Keine Termine eingeschlossen.")
        missing = [str(a.number) for a in included if not a.location.strip()]
        if missing:
            notices.append(f"{name}: Ort fehlt bei Termin Nr. {', '.join(missing)}.")
        for row in included:
            label = f"{name}, Termin {row.number}"
            try:
                start = _local_time(row.date, row.start)
                end = _local_time(row.date, row.end)
            except ValueError:
                errors.append(f"{label}: Datum oder Uhrzeit fehlt oder ist ungültig.")
                continue
            if end <= start:
                errors.append(f"{label}: Das Ende muss nach dem Beginn liegen.")
                continue
            events.append(Event(course, row, start, end))
    events.sort(key=lambda event: event.start)
    return Plan(selected, events, total, notices, errors)


def conflicts(events: list[Event]) -> list[str]:
    """Return the exact overlap for every conflicting pair on the same day."""
    by_day: dict[str, list[Event]] = defaultdict(list)
    for event in events:
        by_day[event.start.strftime("%d.%m.%Y")].append(event)
    messages: list[str] = []
    for day, entries in by_day.items():
        for first, second in combinations(entries, 2):
            start = max(first.start, second.start)
            end = min(first.end, second.end)
            if start >= end:
                continue
            if first.course is second.course:
                pair = (
                    f"{first.course.title} (Termine {first.appointment.number} "
                    f"und {second.appointment.number})"
                )
            else:
                pair = f"{first.course.title} / {second.course.title}"
            messages.append(f"{day}, {start:%H:%M} bis {end:%H:%M} · {pair}")
    return messages
