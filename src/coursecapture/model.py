"""Keep source geometry separate from editable planning data."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Word:
    """Locate one OCR token in page pixels."""

    text: str
    left: int
    top: int
    width: int
    height: int

    @property
    def center(self) -> float:
        """Return the vertical midpoint of the word."""
        return self.top + self.height / 2


@dataclass(frozen=True)
class Page:
    """Group words by page in capture order."""

    number: int
    width: int
    height: int
    words: list[Word]


@dataclass
class Appointment:
    """Keep even invalid source text available for correction."""

    number: int
    date: str
    start: str
    end: str
    location: str
    exam: bool = False
    included: bool = True


@dataclass
class Course:
    """Represent the applied values for one capture."""

    title: str
    semester: str
    lecturers: str
    contacts: str
    assessment: str
    credits: float | None
    appointments: list[Appointment]
    selected: bool = True


@dataclass
class Capture:
    """Bind an applied course to its source throughout the session."""

    name: str
    previews: list[bytes]
    course: Course
    revision: int = 0
