"""Run the local CourseCapture interface with Streamlit."""

from hashlib import sha256
from typing import TYPE_CHECKING, cast

import streamlit as st

from coursecapture.export import calendar_ics, course_csv, overview
from coursecapture.interpret import interpret
from coursecapture.model import Appointment, Capture, Course
from coursecapture.ocr import scan
from coursecapture.planning import conflicts, evaluate

if TYPE_CHECKING:
    from coursecapture.planning import Plan

type Row = dict[str, str | bool | int | None]


def _uploads(captures: dict[str, Capture]) -> None:
    """Read new files only, even when Streamlit resends the upload list."""
    files = st.file_uploader(
        "Kursaufnahmen hinzufügen", type=["pdf", "png"], accept_multiple_files=True
    )
    _ = st.caption("Ein Kurs pro Datei. Neuladen der Seite beendet die Planung.")
    for file in files:
        name = cast("str", file.name)
        data = file.getvalue()
        key = sha256(data).hexdigest()
        if key in captures:
            continue
        try:
            with st.spinner(f"Lese {name} …"):
                pages, previews = scan(data, name)
                captures[key] = Capture(name, previews, interpret(pages))
        except ValueError as error:
            _ = st.error(f"{name}: {error}")


def _appointments(course: Course, key: str) -> list[Appointment]:
    """Return draft appointments without modifying the applied rows."""
    if not course.appointments:
        _ = st.info("Keine Termine erkannt. Bitte mit der Aufnahme vergleichen.")
        return []
    _ = st.caption("Doppelklick zum Bearbeiten · Datum TT.MM.JJJJ · Zeit HH:MM")
    rows: list[Row] = [
        {
            "Nr.": a.number,
            "Berücksichtigen?": a.included,
            "Datum": a.date,
            "Beginn": a.start,
            "Ende": a.end,
            "Ort": a.location,
            "Prüfung?": a.exam,
        }
        for a in course.appointments
    ]
    edited = st.data_editor(
        rows,
        key=key,
        hide_index=True,
        disabled=["Nr."],
        column_config={
            "Berücksichtigen?": st.column_config.CheckboxColumn(width=160),
            "Prüfung?": st.column_config.CheckboxColumn(width=110),
            "Ort": st.column_config.TextColumn(width="medium"),
        },
        width="stretch",
    )
    _ = st.caption(
        "**Berücksichtigen?** Nur ausgewählte Termine werden im Semesterplan, "
        + "bei der Konflikterkennung und in den Exporten berücksichtigt."
    )
    _ = st.caption(
        "**Prüfung?** Kennzeichnet den Termin als Prüfung. Im Semesterplan wird "
        + "die Kennzeichnung angezeigt, in beiden Exporten erhält der Termin "
        + "den Zusatz «Prüfung»."
    )
    return [
        Appointment(
            original.number,
            str(row["Datum"] or "").strip(),
            str(row["Beginn"] or "").strip(),
            str(row["Ende"] or "").strip(),
            str(row["Ort"] or "").strip(),
            bool(row["Prüfung?"]),
            bool(row["Berücksichtigen?"]),
        )
        for original, row in zip(course.appointments, edited, strict=True)
    ]


def _editor(captures: dict[str, Capture]) -> None:
    """Apply all edits together and refresh widgets from the new revision."""
    keys = list(captures)
    labels = {
        key: f"{i} · {captures[key].course.title}" for i, key in enumerate(keys, 1)
    }
    key = st.selectbox(
        "Kurs bearbeiten",
        keys,
        format_func=labels.__getitem__,
        key="current",
    )
    capture = captures[key]
    course = capture.course
    _ = st.caption(
        "Änderungen vor dem Kurswechsel übernehmen. Die Vorschau bleibt unverändert."
    )
    version = f"{key}-{capture.revision}"
    with st.form(version, enter_to_submit=False):
        left, right = st.columns([35, 65])
        with left:
            _ = st.subheader("Kursangaben")
            title = st.text_input("Kurstitel", course.title)
            a, b = st.columns([2, 1])
            semester = a.text_input("Semester", course.semester)
            credits = b.number_input(
                "Credits",
                value=course.credits,
                min_value=0.0,
                step=0.5,
                placeholder="offen",
            )
            lecturers = st.text_area("Dozierende", course.lecturers, height=75)
            contacts = st.text_area("Kontakt", course.contacts, height=75)
            assessment = st.text_area("Abschlussform", course.assessment, height=140)
        with right:
            _ = st.subheader("Quellenvorschau")
            _ = st.caption(capture.name)
            with st.container(height=550, border=True):
                for number, image in enumerate(capture.previews, 1):
                    _ = st.caption(f"Seite {number} von {len(capture.previews)}")
                    _ = st.image(image, width="stretch")
        _ = st.subheader("Termine")
        appointments = _appointments(course, f"rows-{version}")
        if st.form_submit_button("Änderungen übernehmen", type="primary"):
            if not title.strip():
                _ = st.error("Bitte einen Kurstitel eintragen.")
                return
            capture.course = Course(
                title.strip(),
                semester.strip(),
                lecturers.strip(),
                contacts.strip(),
                assessment.strip(),
                credits,
                appointments,
                course.selected,
            )
            capture.revision += 1
            st.session_state.saved = True
            st.rerun()


def _schedule(plan: Plan) -> None:
    """Show a chronological schedule and the applied details by course."""
    _ = st.subheader("Kursübersicht")
    courses: list[dict[str, str]] = []
    for course in plan.courses:
        row = overview(course)
        del row["Termine"]
        row["Credits"] = row["Credits"] or "offen"
        courses.append(row)
    _ = st.data_editor(
        courses,
        disabled=True,
        hide_index=True,
        row_height=95,
        column_config={
            "Kurs": st.column_config.TextColumn(width=230),
            "Dozierende": st.column_config.TextColumn(width=180),
            "Kontakt": st.column_config.TextColumn(width=230),
            "Abschlussform": st.column_config.TextColumn(width=280),
            "Credits": st.column_config.TextColumn(width=85),
        },
    )
    total, count = st.columns(2)
    _ = total.metric(
        "Credits", "offen" if plan.credits is None else f"{plan.credits:g}"
    )
    _ = count.metric("Gewählte Kurse", len(plan.courses))

    _ = st.subheader("Semesterplan")
    if plan.events:
        rows = [
            {
                "Datum": event.start.strftime("%d.%m.%Y"),
                "Beginn": event.start.strftime("%H:%M"),
                "Ende": event.end.strftime("%H:%M"),
                "Kurs": event.course.title,
                "Nr.": event.appointment.number,
                "Ort": event.appointment.location,
                "Prüfung": event.appointment.exam,
            }
            for event in plan.events
        ]
        _ = st.data_editor(rows, disabled=True, hide_index=True)
    _ = st.metric("Gültige Termine", len(plan.events))


def _results(plan: Plan) -> None:
    """Show current warnings and review conflicts before calendar download."""
    if not plan.courses:
        _ = st.info("Wähle links mindestens einen Kurs aus.")
        return
    _schedule(plan)
    for message in plan.notices:
        _ = st.warning(message)
    for error in plan.errors:
        _ = st.error(error)
    if st.button("Überschneidungen prüfen", type="primary"):
        st.session_state.review = True
    if not st.session_state.get("review", False):
        _ = st.caption(
            "Nach der Prüfung stehen Kalender und CSV zum Download bereit. "
            + "Überschneidungen sind erlaubt."
        )
        return

    messages = conflicts(plan.events)
    for message in messages:
        _ = st.warning(message)
    if not messages:
        _ = st.success("Keine Überschneidungen unter den gültigen Terminen.")
    if plan.errors:
        _ = st.info(
            "Für beide Downloads ungültige Termine korrigieren oder ausschliessen."
        )
        return
    if not plan.events:
        _ = st.info("Für den Kalender mindestens einen Termin einschliessen.")
    else:
        _ = st.download_button(
            "Kalender herunterladen (.ics)",
            calendar_ics(plan),
            "Semester.ics",
            "text/calendar",
            type="primary",
            on_click="ignore",
        )
    _ = st.download_button(
        "Kursübersicht herunterladen (.csv)",
        course_csv(plan),
        "Kurse.csv",
        "text/csv",
        on_click="ignore",
    )


def main() -> None:
    """Build a fresh plan from the session's applied courses on every run."""
    st.set_page_config(page_title="CourseCapture", layout="wide")
    _ = st.title("CourseCapture")
    if "captures" not in st.session_state:
        st.session_state.captures = {}
    captures = cast("dict[str,Capture]", st.session_state.captures)
    with st.sidebar:
        _uploads(captures)
        if captures:
            _ = st.subheader("Kursauswahl")
            for number, (key, capture) in enumerate(captures.items(), 1):
                course = capture.course
                course.selected = st.checkbox(
                    f"{number} · {course.title}",
                    value=course.selected,
                    key=f"select-{key}",
                )
    if not captures:
        _ = st.subheader("Dein Semester planen")
        st.write(
            "Lade links vollständige UniLU-Kursseiten als PDF oder PNG hoch. "
            + "Vergleiche die Angaben mit den Quellen und erstelle deinen Kalender."
        )
        return
    if st.session_state.pop("saved", False):
        _ = st.toast("Änderungen übernommen.")
    plan = evaluate([capture.course for capture in captures.values()])
    planning, editor = st.tabs(
        ["Semesterplan & Export", "Angaben & Quellen"], key="view", on_change="rerun"
    )
    with planning:
        _results(plan)
    with editor:
        _editor(captures)


if __name__ == "__main__":
    main()
