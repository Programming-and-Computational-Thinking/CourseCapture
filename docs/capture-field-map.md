# Course captures and their intended use

## Source material

Our original collection contains 19 PDFs of different UniLU courses for Herbstsemester 2026. We captured seventeen on 27 August 2026 and two on 22 October 2026. Eleven PDFs have one page and eight have two. On 16 December 2026 we added a full-page PNG of Unsupervised Machine Learning from Frühjahrssemester 2026. This gives us a PNG and a course from another semester alongside the original PDFs.

The collection was initially chosen for practical reasons: Justin already had 17 captures saved from planning his own semester, and we added two more during our investigation. It therefore reflects the full range of courses he considered rather than a systematically selected sample. After reviewing the material, we considered it a sufficient starting point for our project. Our aim is not to cover every possible course-page variation, as investigating all potential edge cases would require substantial effort better spent on developing and testing the core functionality.

This decision is also informed by our own experience using UniLU course pages: we are familiar with their typical content, structure and practical use. Moreover, working with real course selections gives us a meaningful initial test of CourseCapture: once the application is functional, we can use it to e.g. reconstruct Ferdinand's and Lea's timetables and compare the results with their actual schedules.

Our exploratory comparison starts with four deliberately contrasting courses:
Programming and Computational Thinking, Data Handling, International
Macroeconomics, and Ethics of AI and Digital Transformation. We add relevant observations from other
captures where they broaden the picture. This is a record of the differences
we identified as useful/relevant for our design, not an exhaustive catalogue. Further
experiments and use of the application may reveal other cases.

## The standard capture

The course title appears above a table with field labels on the left and their
contents on the right. A field may contain a short value, several appointments
or a long paragraph. Our material mixes German and English, with predominantly
German field labels. This shared label/value layout is consistent across our
examples; the optional rows and differences in contents are described below.

University branding, navigation, login controls and footers surround the table.
They are not information we need in the course overview or calendar.

## Working assumption about the source

We treat the university's published details as the starting point for planning.
In the reviewed captures, dates, times and other details generally form usable
course information, although some rooms or exam dates are absent and snapshots
can become outdated. Therefore starting from captures that were actually used for schedule planning adds additional value because it's a more realistic representation of what is actually contained in the captures at the time of course planning. Primarily, we do not try to audit the university's timetable or infer
missing arrangements. This is a practical assumption, not proof that every
entry is correct. Naturally we will include some sanity checks for clearly determinable mistakes or other noticeable issues.

## Fields and intended use

Each row below refers to one source field. The course title sits above the table;
«Abschlussform / Credits» is a single combined field on the source page.

| Source field | Meaning and intended use in CourseCapture |
| --- | --- |
| Course title | Identifies the course in the app, calendar and conflict warnings. Students normally recognise courses by title. |
| Dozent/in | Lecturer name or names, shown beside the course information. |
| Kontakt | Email addresses listed in this field, retained as a useful reference. |
| Veranstaltungsart | Teaching format, such as lecture or tutorial. An optional addition, not included yet. |
| Code | University identifier. We omit it from the overview because course titles are more useful for our planning; titles need not be universally unique. |
| Semester | The explicit semester/year label supports a warning if selected courses belong to different semesters. Its main value is this input check. The student can correct the selection or label without being forbidden to proceed. |
| Durchführender Fachbereich | Department. It adds little to our intended purpose, so we leave it in the source. |
| Studienstufe | Permitted study levels. Could support an optional eligibility check for the selected study level. |
| Termin/e | Each explicit appointment supplies its date, start/end times, location and any exam label for the appointment list, conflict check and calendar. |
| Umfang | Teaching hours. We do not need this separate measure alongside credits and the actual appointments. |
| Turnus | General teaching rhythm. We use every listed appointment in Termin/e rather than generating dates from this field, because it is not reliable enough. |
| Inhalt | Course topics/content. The full description remains available in the source rather than being copied or summarised in the compact overview. Students don't need it. |
| Lernziele | Learning objectives. Might be somewhat useful for detailed course selection, but not part of our core functionality. |
| Voraussetzungen | Prerequisites. An optional course-selection detail we don't require. |
| Sprache | Teaching language. An optional course-selection detail. |
| Anmeldung | Registration information, often including an OLAT link. It's more reliable to check registration dates at the official source (lecture). Potentially valuable could be to optionally select to include general editable deadline reminders that would use manually entered dates. |
| Leistungsnachweis | Assessment details, registration rules or both. Detailed exam arrangements are usually communicated (and relied upon) in current course materials.  |
| Abschlussform / Credits | Source of both the assessment wording and credit choices. Descriptions such as written exam, take-home exam or presentation help compare the semester's assessment mix. Credits indicate workload, one chosen value (there might be multiple credit options) per course contributes to the total. Credits can be fractional. |
| Begrenzung | Participation limit. We have not needed it for our timetable planning and do not propose it as a separate core field, it also can't be managed reliably. |
| Hörer/-innen | Guest participation arrangements. Not relevant to the regular course combinations we are planning. |
| Anzahl Anmeldungen | Enrolment relative to capacity when the page was captured. Current availability must be checked at registration. |
| Hinweise | Additional course arrangements. These remain available in the source, mostly not relevant. |
| Literatur | Reading list. Useful for studying the course rather than deciding on a semester schedule. |
| Weitere Daten | A row for additional dates, present but empty in the Ethics example. Our core appointment source remains Termin/e; any further notes would need manual review. |
| Schlagworte | Descriptive keywords, present in the Ethics example. Not needed for our planning output. |

## Observed differences and possible handling

1. **Termin/e is more precise than Turnus.**
   Programming
   lists seven appointments although Turnus says weekly. We therefore use every
   appointment listed in Termin/e, including gaps, rather than deriving a series
   from the general weekly rhythm.

2. **Times and locations change within Termin/e.**
   Programming uses Inseliquai 10 INE 220 for earlier appointments and 2.A07 for
   19 January. Data Handling
   starts online on 22 September, 14:15–16:00; its later appointments end at
   18:00 in 4.B55. Time and location therefore belong to each appointment.

3. **Termin/e contains an overlapping lecture/exam pair.**
   International Macroeconomics
   lists fourteen teaching appointments and one labelled exam. On 14 December,
   teaching runs 14:15–16:00 in HS 5 and the exam 14:15–15:15 in HS 1. We expect
   the exam to replace teaching, but the capture does not confirm which entry
   should remain. Keeping both visible with a review notice lets the student
   resolve this rather than silently losing an entry.

4. **Abschlussform / Credits contains alternatives.**
   Ethics of AI and Digital Transformation
   offers an ungraded written exam for 2 credits or a graded written exam for
   3 credits, alongside 0-credit options. We retain the wording so the student
   can decide and enter the chosen credit value for the semester total.

5. **Leistungsnachweis contains different kinds of information.**
   Abschlussform / Credits supplies our concise assessment description.
   Leistungsnachweis often contains registration instructions, but Ethics also
   explains assessment choices there. The
   R packages workshop
   discusses participation and the absence of an exam. Big Data Analytics and
   Python Business Analytics include assessment text before registration prose;
   Data Science Toolkits gives project/oral-exam details after it.
   We use Abschlussform / Credits for the overview and let students consult current
   course materials for detailed assessment instructions.

6. **Some entries in Termin/e have no stated room.**
   The Advanced Marketing Management teaching entries
   omit a location. A blank room may accurately reflect the source, rather than
   an extraction mistake. We want a notice, but this should not prevent export.

7. **One field can span lines or pages.**
   Ethics has several lines within Abschlussform / Credits. Programming's
   Literatur field continues from page 1 to page 2, without repeating its
   heading. In Data Science Toolkits and Architectures,
   Anmeldung reaches the bottom of page 1 and continues on page 2. These
   examples show why a visual break need not mean a new field, even when that
   particular field is not selected for display. Labels and contents must
   remain associated across the capture.

8. **Anmeldung and Leistungsnachweis describe different registration processes.**
   Programming gives the same OLAT and UniPortal period, 31 August–13 September
   2026, with a 09:00 opening time only for UniPortal. Macroeconomics gives OLAT
   as 31 August–25 September and UniPortal as 29 October–12 November. The Causal
   Analysis tutorial refers to the lecture. We prefer checking registration
   deadlines where the university communicates them directly. Any general
   reminders would use dates entered separately from the course captures.

9. **Snapshots can become outdated.**
   The August Programming PDF lists 10 November; the current course list instead shows an online appointment on 3 November.
   The August Ethics PDF includes 22 October, which the later screenshot omits.
   Students may therefore have differently dated captures of the same course. Thus it might be valuable to add a warning if multiple courses with the same title are uploaded.

10. **Studienstufe can legitimately contain several levels.**
    Programming says Master; Ethics says Bachelor Master, meaning the course is
    open to both levels. A possible check would compare the permitted levels
    with the student's chosen level. Both examples would pass for a Master
    student. This would not establish degree-credit eligibility.

11. **Optional rows use the same layout.**
    Programming includes Begrenzung and Anzahl Anmeldungen. The current
    screenshot supplied on 5 November shows «4 von maximal 24» under Anzahl
    Anmeldungen. In our experience this counter is shown for some capacity-limited
    courses. A saved count can change before the student registers and a student will have to read the course information either way before starting to plan the schedule. Accounting for it might help a student who missed it, but could also provide false safety, because it would only be a snapshot. Ethics of AI and Digital Transformation additionally includes
    the empty row Weitere Daten and the populated row Schlagworte, while it has
    no Anmeldung or Voraussetzungen row. These are differences in which rows
    appear, not different page layouts and we decided not to use them anyway, because we don't consider them part of our core functionality.

## Further observations, design decisions and project review

Following Specification V2, we extended our initial investigation to collect observations and ideas arising throughout the further specification, implementation, testing and review of CourseCapture.

This section provides a shared place for the team to document relevant findings, identify implementation decisions, discuss potential improvements and collect questions for our project meetings.

The entries reflect our understanding at the time of writing. Observations and proposed alternatives do not automatically imply that changes are necessary. We subsequently assess their practical value, complexity and relevance to our project.

Obvious mistakes that can simply be corrected during development do not need to be recorded here.

| Section | Purpose |
|---|---|
| A | Observations, limitations and potential improvements |
| B | Independent AI implementation decisions |
| C | Deviations from course concepts and conventions |
| D | Questions and discussion points for Kai |
| E | Requirements and deviation review |

<a name="observations"></a>

### A – Observations and potential improvements

Here we collect relevant findings from examining course captures, working with the code, testing and using the application. These may support existing requirements, reveal limitations or suggest improvements. Ideas for additional functionality can also arise independently of specific observations.

#### A01 – Differing semester information confirms the relevance of mixed-semester warnings

The Unsupervised Machine Learning capture illustrates the practical value of checking whether selected courses belong to the same semester, as specified in requirement 6 of V2. Even when browsing the university's course catalogue with a particular semester in mind, students could inadvertently capture a course from another semester.

In this example, the page selector shows Herbstsemester 2026 while the Semester row in the course table gives Frühjahrssemester 2026. We use the table value. Selecting this course alongside an HS2026 course should trigger a mixed-semester warning.

#### A02 – Alternating background colours may help identify table row boundaries

During our discussion of the interfaces between text recognition and interpretation, we observed that the UniLU course tables use alternating grey and white backgrounds for consecutive fields. A field containing several lines, such as Termin/e, retains the same background throughout its contents.

A preliminary AI-assisted investigation detected alternating background regions on the first page of all 19 collected PDFs and in the additional PNG. In the four reference PDFs, all 41 previously recognised appointment dates fell within the background regions containing their respective Termin/e labels.

As the page images are already available during processing, we could use the existing image processing capabilities to examine these background transitions without introducing additional tools. This could simplify the identification of field boundaries, particularly for fields containing several lines.

Whether this approach actually simplifies interpretation remains to be assessed during implementation. If the recognised words and their positions already allow a straightforward and reliable interpretation, we see little reason to introduce additional processing solely for increased robustness. A more extensive project could investigate whether combining both sources of information improves reliability across different capture variations.

**Subsequent observation:** The AI-generated base case reconstructs the table using recognised words and their positions without considering background colours. We can still investigate the potential benefits of this alternative during further development.

**Decision:** Retain the position-based reconstruction used in the AI-generated base case. The existing approach has proven effective on our reference material, and we have not identified a simplification that would justify introducing additional processing based on background colours. The successful extraction of course information from additional PDFs without alternating background colours provides a further argument for retaining the current approach (A16).

*The original implementation prompt in V3 refers to A02 as observation 13.*

#### A03 – Line breaks can affect credit interpretation

In a constructed example, CourseCapture recognised 6 credits when «/ 6 Credits» started on a new line after «Written exam». When we placed the line break between «6» and «Credits», the value remained open. Students can check the assessment text against the source and enter the value manually.

#### A04 – OCR can produce inconsistent spacing in room names

The Causal Analysis PDF shows the same room for nine appointments. Tesseract returned «HS 5» four times and «HS5» five times. CourseCapture preserved both spellings. The room remained identifiable in all nine cases.

An inspection of the underlying OCR output showed that Tesseract sometimes recognises the room designation as a single word (`HS5`) and sometimes as two separate words (`HS` and `5`). Our reconstruction joins individual words with spaces, resulting in the observed difference.

During our initial investigation of A07, we considered whether similar inconsistencies could affect examination recognition. In a constructed example, introducing a single space before the closing bracket in `(Prüfung )` prevented recognition of the examination marker.

Using AI assistance, we executed the existing OCR and interpretation functions on our 30 available captures and programmatically examined the reconstructed appointment lines for examination markers and entries without recognisable dates. We did not identify an occurrence of this particular spacing variation. We did not independently verify every extracted appointment against its source.

**Decision:** Retain the current behaviour. We have not identified a functional problem attributable to inconsistent OCR spacing during our manual use and additional investigations. We will keep this potential source of errors in mind and reconsider its treatment if we encounter a relevant functional issue.

#### A05 – Long assessment descriptions can be cut off in the course overview

For Causal Analysis and its tutorial, the assessment alternatives exceed the available row height. Increasing the height of every row would make it harder to compare several courses at a glance. The full text remains available under «Angaben & Quellen».

#### A06 – The Credits field can partially hide a newly entered value

When we entered 0 for the previously unresolved Ethics credits, the clear button appeared alongside the minus and plus buttons, leaving part of the decimal value hidden. When we later entered 2, the clear button was absent and «2.00» was fully visible. Both values were applied correctly.

#### A07 – Recognition of examination appointments

Ferdinand reported in PR #3 that CourseCapture included the examination marker in the location and left «Prüfung?» unchecked for Introduction to Statistics for the Social Sciences. A separate capture of the same course worked correctly.

Our initial investigation considered inconsistent spacing as a possible explanation (A04). Ferdinand subsequently identified that Tesseract had recognised `(Prüfung)` as `(Prufung)`, which the original interpretation logic did not recognise as an examination marker.

Justin processed Ferdinand's original PDF on his own system using the application before the correction introduced in PR #6. The examination was already classified correctly. An additional AI-assisted comparison of the OCR output and the original and revised interpretation logic confirmed that Tesseract recognised `(Prüfung)` with the umlaut on Justin's system.

The different recognition results obtained from the same source document warrant further investigation of our respective OCR environments (A15).

**Decision:** PR #6 extended examination recognition to accommodate the missing umlaut and introduced a corresponding automated regression test.

#### A08 – Inconsistent examination information across source fields

For the examination on 16 December 2026 in the same course (HS261580), Termin/e gives 12:15–14:15, while Weitere Daten and Leistungsnachweis both give 12:15–13:45. Weitere Daten also lists two re-examinations in February 2027.

CourseCapture uses Termin/e. This example shows why students may need to check the additional information even when the application reads the appointment correctly.

#### A09 – Excluding apparently empty PDF pages

Tesseract recognised no words on the second page of the International Macroeconomics capture. Could we use this as a simple indication that an additional page can be skipped during further processing and left out of the preview?

A failed OCR attempt could produce the same result. Hiding the page would also remove the student's opportunity to check it and would require revisiting V3's multipage preview requirement.

#### A10 – Docstring quality and course alignment

Many functions have a single-sentence docstring. For more complex functions, it can be difficult to tell which inputs they expect, what they guarantee and how they handle incomplete data.

For example, `_fields()` always includes the key `title` in the returned dictionary, even if no title was recognised. Other keys may be absent. This explains why `interpret()` can directly access `fields["title"]` while using `fields.get("Semester", [])` for potentially missing information. Documenting such guarantees allows us to understand and use a function without examining its implementation.

**Decision:** Review and revise the docstrings in our respective areas following the Google-style convention established by the repository template and Lecture 4's distinction between assumptions and guarantees. Document relevant input conditions, return values, exceptional behaviour and significant side effects using `Args`, `Returns` and `Raises` where applicable. Retain concise descriptions where they already explain the behaviour adequately. See C03.

#### A11 – Distribution of functionality between classes and standalone functions

Our classes mainly hold data. Standalone functions perform most operations on them. Consider storing the date and times in `Appointment` as Python `date` and `time` values, using `None` for missing or invalid values. Conversion would happen during interpretation and when students apply edits.

Could methods for datetime conversion, interval validation or overlap detection make a separate `Event` unnecessary? Compare the effect on editing, planning and export before deciding whether this simplifies the application overall. See B02, C02 and D01.

#### A12 – Automatic conflict detection and integration into `Plan`

Students currently activate «Überschneidungen prüfen» before either download becomes available. After that first click, CourseCapture automatically recalculates conflicts when the selection or applied information changes.

We could provide immediate feedback by calling `conflicts(events)` inside `evaluate()` from the start. Keeping `conflicts()` separate allows independent testing. A dedicated `plan.conflicts` list lets us confirm that no conflicts exist even when other notices are present.

This would remove the button and its session flag. Display conflicts clearly before both downloads, allow valid overlaps and keep both exports blocked for invalid included appointments. Assess visual clutter and update the planning and interface tests if adopted. This would deliberately revise requirement 6 of V3 and the follow-up instructions.

#### A13 – Further decomposition of `evaluate()`

The function currently calculates credits, checks semesters and missing information, validates appointments and creates events. It could coordinate smaller functions such as `calculate_credits()`, `course_notices()` and `prepare_events()`. A helper such as `_time_interval()` could reuse `_local_time()` for both endpoints.

Compare readability and independent testability with the additional functions and any repeated passes over the selection. Avoid splitting individual conditions into separate functions without a clear benefit. Consider A11 and A12 together with this proposal.

#### A14 – Interpretation of recurring appointments

The app is currently not able to interpret date entries which read "weekly from [first date and place] instead of listing every course date. In these cases the app only takes the first date which is spelled out and ignores all the following course date which are implied by the "weekly". Examples of classes which were misread in this manner are the following: https://portal.unilu.ch/details?code=HS261635 and https://portal.unilu.ch/details?code=HS261293. 

Automatically generating subsequent appointments would require assumptions about the duration of the recurrence, semester breaks and potential cancellations. In particular, the first appointment and the indication «wöchentlich» alone do not establish when the course ends. Incorrect assumptions could introduce appointments into the semester plan and calendar that do not actually take place.

**Consider:** Recognise recurring appointment descriptions and inform students that subsequent appointments are missing. This also provides an additional argument for the previously identified option of allowing students to add appointments manually. Assess whether the benefit justifies the additional implementation effort or whether explicitly documenting the limitation is sufficient.

#### A15 – Broader recognition of German special characters

During the investigation of A07, Ferdinand identified that Tesseract recognised «Prüfung» as «Prufung». While his adjustment to the interpretation logic accommodates both representations, this raises the question of whether similar recognition errors could also affect other parts of our application.

A constructed test using «Frühjahrssemester 2026» and «Fruhjahrssemester 2026» incorrectly triggered a mixed-semester warning. This particular problem can only occur if OCR recognises the same semester inconsistently across different captures. If the umlaut is consistently recognised or consistently omitted, the comparison still produces the correct result.

Using AI assistance, we executed `scan()` on Ferdinand's original Statistics tutorial and Cybercrime PDFs and inspected the recognised words and reconstructed `Termin/e` entries before appointment interpretation. Tesseract recognised «wöchentlich» as «wochentlich» in the Statistics tutorial and correctly as «wöchentlich» in Cybercrime. Justin additionally verified the discrepancy in the application.

The consequences depend on how the recognised information is subsequently used.

| Example | Potential consequence |
|---|---|
| «Müller» → «Muller» | Incorrect spelling, functionally irrelevant to semester planning |
| «Prüfung» → «Prufung» | Incorrect examination classification, observed and addressed in PR #6 |
| «Frühjahrssemester» → «Fruhjahrssemester» | Incorrect mixed-semester warning, demonstrated in a constructed test |
| «wöchentlich» → «wochentlich» | Potential failure of future recurrence recognition (A14) |

**Consider:**

- Investigate the underlying causes of differences in OCR results across captures and installations. The missing umlaut in «Prüfung» has so far only been observed by Ferdinand. Compare identical captures across our systems, including the installed Tesseract versions and language data.
- Assess whether recognition variations affecting application logic require specific adjustments.
- Consider standardising semester descriptions for comparison within `evaluate()` while preserving the original recognised information.
- If implemented, include an automated test covering equivalent semester descriptions and genuinely different semesters.

**Related to:** A04, A07 and A14.

#### A16 – Robustness across different methods of creating course captures

Our initial investigation and implementation were based on full-page screenshots of UniLU course detail pages. During subsequent testing, Ferdinand independently created course PDFs using Microsoft Print to PDF. This resulted in noticeable differences in text size, page layout, background colours and page breaks.

Despite these differences, CourseCapture successfully extracted relevant course information from several of these documents. This is a promising indication that our approach can accommodate layout variations beyond those considered during development.

The additional material also revealed a limitation in our interpretation of appointment information distributed across multiple lines (A19). Since long location descriptions can also extend across multiple lines in full-page screenshots, this finding is relevant to our intended input.

**Decision:** Retain full-page screenshots preserving the original webpage layout as our intended input. We will document the additional findings as exploratory evidence of robustness. We do not intend to formally support Microsoft Print to PDF or systematically evaluate alternative capture methods.

#### A17 – Guidance on creating suitable course captures

The current README specifies that users should provide complete course captures in PDF or PNG format. However, it does not explain how suitable captures can be created. Different interpretations of this requirement can result in substantially different input documents, as observed in A16.

**Decision:** Add brief instructions to the README explaining that users should capture the entire course detail page using a full-page screenshot function and preserve the original webpage layout.

#### A18 – Robustness against variations in line breaks

Information belonging to a single logical entry may be distributed across multiple visual lines depending on the length of its contents, available horizontal space and layout of the course capture. Consequently, even correctly recognised and reconstructed visual lines can lead to incorrect interpretation.

The current implementation handles multiple lines differently depending on the information they contain.

| Field | Current treatment |
|---|---|
| Course title | Combine lines into a single string |
| Semester | Combine lines into a single string |
| Lecturers | Preserve individual lines |
| Contact | Combine lines before extracting email addresses |
| Assessment | Recognise selected continuation patterns |
| Appointments | Interpret individual lines as separate appointments, with an exception for standalone examination markers |

Assessment alternatives and appointments are particularly relevant because an additional line may represent either a new entry or the continuation of an existing one. We have already identified examples where this distinction affects credit interpretation (A03) and appointment recognition (A19).

**Consider:** Review whether the current treatment of multiple lines is appropriate for each field. Where necessary, investigate whether characteristics of the recognised information can help distinguish independent entries from continuations. A19 presents a concrete application of this approach to appointments.

#### A19 – Distinguishing appointments from continuation lines

In Ferdinand's Causal Analysis tutorial capture, nine appointment locations extend onto a second line containing «HSLU».

```text
Mi, 16.09.2026, 14:15 - 16:00 Uhr, Inseliquai 12b INQ Auditorium
HSLU
```

CourseCapture correctly reconstructs the two visual lines but interprets the second line as an independent appointment. Across the entire capture, this results in 20 appointments instead of 11 and nine validation errors, preventing export.

The current implementation explicitly accommodates examination markers appearing on a separate line. During our review, we questioned whether this exception was too specific to the examples used during development and whether a more general distinction between appointments and continuation lines would be preferable.

**Consider:** Within `Termin/e`, identify whether a line contains at least one of the following appointment indicators:

- A recognisable date.
- A recognisable time.
- The designation «Uhr».
- An initial weekday abbreviation.

If none is present and the preceding entry can reasonably be identified as an appointment, consider combining the lines before interpreting the appointment.

This could accommodate both wrapped locations and separate examination markers. The existing examination recognition within `_appointment()` could then process the combined information, allowing us to remove the separate `EXAM.fullmatch(line)` condition in `interpret()`.

A preliminary AI-assisted experiment temporarily applied a similar rule to the reconstructed appointment lines without modifying the implementation. The resulting appointment information was processed and evaluated using the existing application functions.

| | Current implementation | Preliminary experiment |
|---|---:|---:|
| Expected appointments | 11 | 11 |
| Generated appointments | 20 | 11 |
| Additional incorrect appointments | 9 | 0 |
| Validation errors | 9 | 0 |

The proposed rule still requires evaluation. In particular, test incomplete appointment lines retaining only one of the four indicators to establish whether each safeguard prevents unintended combinations. Also verify that previously recognised appointments and standalone examination markers continue to be interpreted correctly.

#### A20 – More consistent use of keyword arguments

Several data structures are initialised using positional arguments, even when multiple parameters share the same data type. This makes it difficult to understand the assignment of values without consulting the corresponding class definition. Accidentally exchanging arguments of the same type may also remain undetected by static type checking.

For example, `Course` receives the course title, semester, lecturers, contact information and assessment description as consecutive strings. Explicit keyword arguments make the relationship between the supplied values and the corresponding attributes directly visible.

The benefit depends on the individual call. For example, replacing `interpret(pages)` with `interpret(pages=pages)` provides little additional information. Similarly, the repeated use of keyword arguments for individual OCR words can make it more difficult to compare the spatial arrangement of test data consisting of numerous word coordinates.

**Decision:** Apply the following convention consistently throughout the application and automated tests.

| Class | Argument convention |
|---|---|
| `Course` | Keyword arguments |
| `Appointment` | Keyword arguments |
| `Plan` | Keyword arguments |
| `Event` | Keyword arguments |
| `Capture` | Retain positional arguments |
| `Page` | Retain positional arguments |
| `Word` | Retain positional arguments |

The selected changes are repetitive and follow a clearly defined convention. We intend to use AI assistance to apply them consistently across the relevant files and reduce manual editing effort. We will review the resulting changes and execute the existing automated checks to verify that the supplied values and application behaviour remain unchanged.

#### A21 – Simplification of the assessment interpretation interface

`_fields()` already provides the assessment information as a list of strings. In `interpret()`, these strings are joined using newline characters before being passed to `assessment_details()`, which immediately separates them again using `splitlines()`.

**Consider:** Pass the list of strings directly to `assessment_details()` and combine the individual lines only where necessary to produce the final assessment text. Assess whether this simplifies the interface while preserving the interpretation of assessment alternatives, credit values and incomplete information.

<a name="potential-additions"></a>

#### Potential additional functionality

Here we collect ideas for functionality extending beyond our established core requirements. This includes potential additions identified during our initial project preparation and subsequent development. We can assess them based on their practical value, the effort and complexity involved and the time available.

- **Warn users about potentially duplicated courses.** As already suggested in observation 9, we could alert users when they upload multiple courses with the same title.

- **Provide additional course information.** Information such as the teaching format, language, prerequisites or learning objectives could help students decide which courses to take. A separate detail view could accommodate additional information while keeping the semester overview compact.

- **Check the study level.** Students could specify their study level and receive a warning if a selected course is not listed for that level. As discussed in observation 10, this would not establish whether the course can be credited towards their degree.

- **Include general registration reminders.** Students could review, adjust and optionally export suggested default registration deadlines for OLAT and UniPortal to their calendar. These dates would be entered independently of the individual course captures.

- **Save and reopen a planning session.** Students could continue working on their course selection at a later time without uploading and correcting all captures again. We would need to consider whether and how to retain the original captures for the source previews.

- **Allow users to add missing appointments manually.** If an appointment listed in the source is missed during extraction, students could add it using the existing appointment editor.

- **Contact lecturers directly.** Clicking a contact address in the course information could open the student's email application with the recipient already entered.

- **Compare the course selection with a recommended study plan (Musterstudienplan).** Students could identify which compulsory requirements their selection covers and which remain outstanding. This would require additional information about study regulations and individual study progress. As discussed in V2, we consider this more suitable for a larger project.

### B – Implementation decisions made independently by the AI

Here we identify significant decisions the AI made when generating the base case in areas where our specifications and implementation instructions deliberately left room for independent solutions. We collect our thoughts on their purpose, practical benefits, limitations and possible alternatives.

#### B01 – Separation of `Capture` and `Course`

`Capture` holds the filename, previews and editor revision alongside a reference to the current `Course`. Keeping these details outside `Course` allows planning and testing to work with course and appointment information alone.

For example, `sample()` in `test_planning.py` constructs a course without loading a PDF, running OCR or starting Streamlit. Combining everything in `Course` would also expose these unrelated details to planning code. This illustrates decomposition, abstraction and independent testing.

#### B02 – Separation of `Appointment`, `Event` and `Plan`

| Class | Responsibility |
|---|---|
| `Appointment` | Holds editable appointment information, including the date and times as text. |
| `Event` | Links a course and appointment to the timezone-aware start and end values validated by `evaluate()`. |
| `Plan` | Collects selected courses, valid events, credits, notices and errors for the current selection. |

The two overlapping International Macroeconomics appointments on 14 December 2026 illustrate the benefit. The same prepared datetime values support chronological ordering, calculation of the exact overlap and calendar export.

Each `Event` references the corresponding `Course` and `Appointment` objects while storing separately calculated start and end times. If a developer directly modifies the underlying appointment times after evaluating a plan, the previously calculated values can become outdated.

Declaring `Event` and `Plan` as frozen dataclasses prevents reassignment of their attributes but does not prevent changes to the mutable objects they reference.

The current application workflow prevents students from introducing this inconsistency through the course editor. When students apply changes, CourseCapture replaces the corresponding course information and reruns the application. It then calls `evaluate()` again using the current courses, creating a new `Plan` and recalculating the events, credit total, notices and errors.

This illustrates how consistency depends on the interaction between mutable objects, shared references and the application's evaluation workflow.

`Plan` groups related results and could also support A12 and A13. Compare `Event` with the typed attributes and methods proposed in A11. Preserving invalid time strings offers little benefit on its own, and credits already belong to the course independently of appointment selection.

#### B03 – Reconstruction of all source fields before selective interpretation

The AI implementation reconstructs all identifiable source fields in `_fields()`, regardless of whether their contents are subsequently used by `interpret()`. For International Macroeconomics, this results in 20 dictionary entries, of which six are directly accessed during interpretation.

**Decision:** Retain the current approach. Identifying neighbouring fields remains necessary to determine where relevant field contents end. Since OCR has already been performed, restricting the stored values would primarily introduce additional filtering logic. The current approach keeps spatial reconstruction independent of the application-specific selection of information.

### C – Observed deviations from course concepts and conventions

Here we collect implementation approaches that differ from the programming conventions taught in the lectures or extend beyond the concepts explicitly covered in the course. We can subsequently assess their suitability, our understanding of them and whether closer alignment with the course would be beneficial.

#### C01 – Use of dataclasses

The lectures demonstrate classes with explicitly written constructors and methods. Our data model uses `@dataclass`, which generates methods such as `__init__()` automatically. We should be able to explain what Python generates and assess how much repetitive code this saves. See D01.

#### C02 – Direct attribute access and modification

Lecture 9 recommends getters and setters for accessing data attributes from outside a class. Our implementation reads and modifies attributes directly, for example when changing `course.selected`.

Compare keeping public attributes, introducing getters and setters throughout, and encapsulating selected operations. For example, `Capture.apply_course()` could combine course replacement with revision updates, `Course.included_appointments()` could centralise filtering, and `Event.overlap()` could separate interval comparison from message formatting. See A11 and D01.

#### C03 – Docstring conventions and function specifications

Lecture 4 describes function specifications as contracts covering assumptions and guarantees. The original GitHub template illustrates Google-style docstrings with explicit `Args` and `Returns` sections. The base case passed the configured Ruff checks, but several short docstrings leave important behaviour unexplained. See A10.

### D – Questions and discussion points for Kai

Here we collect questions arising during our project work that would benefit from clarification or discussion with Kai. Where relevant, we reference the corresponding observations and subsequently record the outcome of our discussion.

#### D01 – Expectations regarding getters, setters and dataclasses

> In der Vorlesung wird empfohlen, ausserhalb einer Klasse ausschliesslich über Getter- und Setter-Methoden auf Attribute zuzugreifen. Unsere KI-generierte Ausgangsversion verwendet Python-Dataclasses mit direktem Attributzugriff. Was haltest du davon? Ewartest du eine konsequente Umsetzung der Getter- und Setter-Konvention oder wäre es auch sinnvoll, einfache Datenattribute direkt zugänglich zu lassen und gezielt relevante Operationen in Methoden zu sammeln, also eine Mischform zu machen. Vollständig getter setter macht irgendwie keinen sinn (viel mehr lines ohne Mehrwert) und funktioniert gar nicht vollständig (frozen=True) und wäre mit einigem an Aufwand verbunden

Related entries include A11, B02, C01 and C02.

#### D02 – Independent evaluation and distinction between development and evaluation material

We distinguish between our original design and development material, additional captures from Ferdinand and Lea used to evaluate the AI-generated base case, and examples subsequently used to improve the implementation.

Does the evaluation using previously unseen captures from Ferdinand and Lea sufficiently address the intended assessment of generalisability, or should we additionally evaluate the final implementation using independently selected captures? If so, what extent of additional evaluation would be appropriate?

D03 - 
>
D04 - 
>
D05 - 
>
D06 - 
>
D07 - 
>
D08 - 
>

### E – Requirements and deviation review

Here we will record the findings of a systematic AI comparison of the implementation with the requirements and decisions established in Specification V3 and the accompanying implementation instructions.

This includes functional requirements, architecture and interfaces, explicitly prescribed data handling, technology choices, repository conventions, course alignment and testing requirements. We will consider both the initial implementation prompt and the targeted follow-up instructions.

