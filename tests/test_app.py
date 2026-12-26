"""Exercise Streamlit reruns with small, deterministic OCR results."""

from io import BytesIO
from typing import TYPE_CHECKING

from PIL import Image
from streamlit.testing.v1 import AppTest

from coursecapture.model import Page, Word

if TYPE_CHECKING:
    import pytest


def fake_scan(data: bytes, name: str) -> tuple[list[Page], list[bytes]]:
    """Return a one-row capture."""
    assert data
    words = [
        Word(name, 10, 10, 90, 15),
        Word("Dozent/in", 10, 50, 60, 10),
        Word("Rossi", 120, 50, 50, 10),
        Word("Termin/e", 10, 70, 60, 10),
        Word("Di, 15.09.2026, 16:15 - 18:00 Uhr, Online", 120, 70, 300, 10),
    ]
    buffer = BytesIO()
    Image.new("RGB", (5, 5)).save(buffer, format="PNG")
    return [Page(1, 500, 200, words)], [buffer.getvalue()]


def test_session(monkeypatch: pytest.MonkeyPatch) -> None:
    """Apply edits and verify selection, upload and course-switch behaviour."""
    monkeypatch.setattr("coursecapture.ocr.scan", fake_scan)
    app = AppTest.from_string("from coursecapture.app import main\nmain()").run()
    assert not app.exception and not app.metric
    _ = app.file_uploader[0].upload("A.pdf", b"A", "application/pdf").run()
    assert app.metric[0].value == "offen"
    assert not app.download_button
    assert list(app.data_editor[0].value.columns) == [
        "Kurs",
        "Semester",
        "Dozierende",
        "Kontakt",
        "Abschlussform",
        "Credits",
    ]
    assert app.data_editor[0].value.at[0, "Credits"] == "offen"
    app.session_state["view"] = "Angaben & Quellen"
    _ = app.run()
    _ = app.text_input[0].set_value("Kurs A")
    _ = app.number_input[0].set_value(0.0)
    key = app.data_editor[-1].key
    assert key
    app.session_state[key] = {
        "edited_rows": {0: {"Ort": "Saal", "Prüfung?": True}},
        "added_rows": [],
        "deleted_rows": [],
    }
    _ = app.button[-1].click().run()
    assert app.metric[0].value == "0"
    assert app.data_editor[0].value.at[0, "Credits"] == "0"
    assert app.session_state["view"] == "Angaben & Quellen"
    assert app.get("toast") and not app.success
    _ = app.file_uploader[0].upload("B.png", b"B", "image/png").run()
    assert not app.download_button and not app.get("toast")
    _ = app.button[0].click().run()
    assert any("Kurs A / B.png" in w.value for w in app.warning)
    assert len(app.download_button) == 2
    _ = app.selectbox[0].select_index(1).run()
    assert app.text_input[0].value == "B.png"
    _ = app.checkbox[0].uncheck().run()
    assert not any("Kurs A" in w.value for w in app.warning)
    _ = app.checkbox[0].check().run()
    _ = app.selectbox[0].select_index(0).run()
    assert app.text_input[0].value == "Kurs A"
    assert app.data_editor[1].value.at[0, "Ort"] == "Saal"
    assert app.data_editor[1].value.at[0, "Prüfung"]
    assert not app.exception
    key = app.data_editor[-1].key
    assert key
    app.session_state[key] = {
        "edited_rows": {0: {"Ende": "12:00"}},
        "added_rows": [],
        "deleted_rows": [],
    }
    _ = app.button[-1].click().run()
    assert app.error and not app.download_button
    _ = app.checkbox[0].uncheck().run()
    _ = app.checkbox[1].uncheck().run()
    assert not app.error and not app.download_button


def test_no_included_appointments(monkeypatch: pytest.MonkeyPatch) -> None:
    """Keep the CSV after review even when the selected course has no events."""
    monkeypatch.setattr("coursecapture.ocr.scan", fake_scan)
    app = AppTest.from_string("from coursecapture.app import main\nmain()").run()
    _ = app.file_uploader[0].upload("A.pdf", b"A", "application/pdf").run()
    key = app.data_editor[-1].key
    assert key
    app.session_state[key] = {
        "edited_rows": {0: {"Berücksichtigen?": False}},
        "added_rows": [],
        "deleted_rows": [],
    }
    _ = app.button[-1].click().run()
    assert not app.download_button
    _ = app.button[0].click().run()
    assert app.metric[2].value == "0"
    assert len(app.download_button) == 1 and ".csv" in app.download_button[0].label
