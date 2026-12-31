"""Test layout and OCR boundaries without requiring an installed OCR engine."""

from io import BytesIO

import pytest
from PIL import Image

from coursecapture.interpret import assessment_details, interpret
from coursecapture.model import Appointment, Page, Word
from coursecapture.ocr import scan


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("Paper (70%) / test (30%) / 4.5 Credits", ("Paper (70%) / test (30%)", 4.5)),
        ("Essay / 0 Credits", ("Essay", 0.0)),
        ("Test / 1,5 Credits", ("Test", 1.5)),
        ("Exam / exercises\n/3 Credits", ("Exam / exercises", 3.0)),
        ("A / 0 Credits\nB / 2 Credits", ("A / 0 Credits\nB / 2 Credits", None)),
        ("Paper / 2 / 3 Credits", ("Paper / 2 / 3 Credits", None)),
        ("Prüfung", ("Prüfung", None)),
        ("", ("", None)),
    ],
)
def test_credits(source: str, expected: tuple[str, float | None]) -> None:
    """Separate only clear credit values."""
    assert assessment_details(source) == expected


@pytest.mark.parametrize(
    ("text", "credits"),
    [
        ("Exam / 6 Credits (Modul A)\nExam / 6 Credits (Modul\nB)", 6.0),
        ("A / 0 Credits\nB / 0 Credits", 0.0),
        ("A / 4,5 Credits\nB / 4.5 Credits", 4.5),
        ("A / 6 Credits\nB / ? Credits\nC / 6 Credits", None),
        ("A / 6 Credits\nB / 6 Credits\nC /", None),
        ("A / offen\nB / 6 Credits", None),
        ("A / 6 Credits (Modul A)\nB / 6 Credits (Modul", None),
    ],
)
def test_credit_alternatives(text: str, credits: float | None) -> None:
    """Keep all alternatives and require every entry to confirm the same value."""
    assert assessment_details(text) == (text, credits)


def test_appointment_word_order() -> None:
    """Rebuild two lines whose vertical jitter puts times and places out of order."""
    words = [
        Word("Semester", 20, 40, 75, 16),
        Word("HS", 180, 40, 22, 16),
        Word("Termin/e", 20, 80, 70, 16),
        Word("Online", 498, 79, 53, 16),
        Word("16:00", 393, 78, 46, 16),
        Word("Di,", 180, 81, 20, 16),
        Word("Uhr,", 450, 82, 37, 16),
        Word("22.09.2026,", 210, 80, 98, 16),
        Word("-", 377, 85, 10, 4),
        Word("14:15", 320, 82, 46, 16),
        Word("5", 535, 111, 9, 16),
        Word("18:00", 393, 110, 46, 16),
        Word("Di,", 180, 114, 20, 16),
        Word("HS", 498, 113, 25, 16),
        Word("14:15", 320, 113, 46, 16),
        Word("Uhr,", 450, 112, 37, 16),
        Word("-", 377, 118, 10, 4),
        Word("06.10.2026,", 210, 111, 98, 16),
    ]
    course = interpret([Page(1, 600, 800, words)])
    assert course.appointments == [
        Appointment(1, "22.09.2026", "14:15", "16:00", "Online"),
        Appointment(2, "06.10.2026", "14:15", "18:00", "HS 5"),
    ]


def test_table() -> None:
    """Reconstruct shuffled columns, page continuations and an explicit exam."""
    first = Page(
        1,
        500,
        700,
        [
            Word("Herbstsemester", 10, 0, 80, 10),
            Word("Seminar", 10, 20, 100, 18),
            Word("Dozent/in", 10, 100, 50, 10),
            Word("Semester", 10, 120, 50, 10),
            Word("Termin/e", 10, 140, 50, 10),
            Word("FS", 110, 122, 20, 10),
            Word("Rossi;", 110, 100, 30, 10),
            Word("Ali", 150, 101, 20, 10),
            Word("Di, 02.02.2027, 12:00 - 14:00 Uhr", 110, 140, 300, 10),
        ],
    )
    second = Page(
        2,
        1000,
        1400,
        [
            Word("Di, 09.02.2027, 12:00 - 14:00 Uhr, HS 3", 220, 10, 600, 20),
            Word("(Prüfung)", 220, 50, 80, 20),
            Word("Turnus", 20, 90, 60, 20),
            Word("weekly", 220, 90, 70, 20),
            Word("Begrenzung", 20, 130, 100, 20),
            Word("x@test.ch", 220, 130, 80, 20),
            Word("Kontakt", 20, 170, 80, 20),
            Word("a@test.ch / b@test.ch", 220, 170, 200, 20),
        ],
    )
    course = interpret([first, second])
    assert course.title == "Seminar" and course.semester == "FS"
    assert course.lecturers == "Rossi; Ali"
    assert course.contacts == "a@test.ch\nb@test.ch"
    assert course.appointments == [
        Appointment(1, "02.02.2027", "12:00", "14:00", ""),
        Appointment(2, "09.02.2027", "12:00", "14:00", "HS 3", exam=True),
    ]
    with pytest.raises(ValueError, match="UniLU"):
        _ = interpret([Page(1, 500, 700, [])])


def mock_tsv(image: Image.Image, *, lang: str, timeout: int) -> str:
    """Return the word and line records needed by the parser."""
    assert lang == "deu+eng" and timeout > 0 and image.mode == "RGB"
    return "\n".join(
        [
            "level\tleft\ttop\twidth\theight\ttext",
            "4\t0\t0\t20\t10\t",
            "5\t2\t1\t12\t6\tKurs",
        ]
    )


@pytest.mark.parametrize("file_format", ["PDF", "PNG"])
def test_scan(monkeypatch: pytest.MonkeyPatch, file_format: str) -> None:
    """Render a two-page PDF or keep a PNG at original resolution."""
    monkeypatch.setattr("coursecapture.ocr.pytesseract.image_to_data", mock_tsv)
    image = Image.new("RGB", (72, 144), "white")
    buffer = BytesIO()
    if file_format == "PDF":
        image.save(buffer, format="PDF", save_all=True, append_images=[image])
    else:
        image.save(buffer, format="PNG")
    pages, images = scan(buffer.getvalue(), "file." + file_format)
    assert len(pages) == len(images) == (2 if file_format == "PDF" else 1)
    assert pages[-1].number == len(images)
    assert pages[0].width == (450 if file_format == "PDF" else 72)
    assert pages[0].words == [Word("Kurs", 2, 1, 12, 6)]
    assert images[0].startswith(b"\x89PNG")


@pytest.mark.parametrize("name", ["a.pdf", "b.png"])
def test_bad_upload(name: str) -> None:
    """Reject invalid captures with a readable diagnostic."""
    with pytest.raises(ValueError, match="nicht lesbar"):
        _ = scan(b"broken", name)


def test_exam_marker_without_umlaut() -> None:
    """Recognise the exam marker when OCR drops the umlaut."""

    words = [
        Word("Termin/e", 0, 0, 100, 20),
        Word("16.12.2026", 300, 0, 100, 20),
        Word("12:15-14:15", 420, 0, 100, 20),
        Word("Uhr,", 540, 0, 40, 20),
        Word("HS", 600, 0, 30, 20),
        Word("10", 640, 0, 30, 20),
        Word("(Prufung)", 690, 0, 100, 20),
    ]
    appointment = interpret([Page(1, 1000, 1000, words)]).appointments[0]
    assert appointment.exam
    assert appointment.location == "HS 10"
