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

12. **Exam not recognized in once case.**
For the course "Introduction to Statistics for the Social Sciences" (https://portal.unilu.ch/details?code=HS261580) the exam was not recognized as such. The brackets indictating the exam "(Prüfung)" were added to the location in the semester plan table. No tick was made in the exam column
     

## Further observations and ideas following Specification V2

We use this section to collect relevant observations and ideas that arise throughout the further development and testing of CourseCapture. This gives all team members a common place to record findings, share suggestions and consider possible improvements.

### Observations

Observations may arise from further examination of the source material, working with the code, testing or using the application. They can support previous decisions, clarify existing requirements or highlight problems that need to be addressed to fulfil them. We focus on observations that are worth sharing with the team or retaining for future reference. Obvious mistakes that can simply be corrected during development do not need to be recorded here.

12. **The user could select/upload courses from different semesters.**

    The Unsupervised Machine Learning capture illustrates the practical value of checking whether selected courses belong to the same semester, as specified in requirement 6 of V2. Even when browsing the university's course catalogue with a particular semester in mind, students could inadvertently capture a course from another semester.

    In this example, the page selector shows Herbstsemester 2026 while the Semester row in the course table gives Frühjahrssemester 2026. We use the table value. Selecting this course alongside an HS2026 course should trigger a mixed-semester warning.

13. **Alternating background colours may help identify table row boundaries.**

    During our discussion of the interfaces between text recognition and interpretation, we observed that the UniLU course tables use alternating grey and white backgrounds for consecutive fields. A field containing several lines, such as Termin/e, retains the same background throughout its contents.

    A preliminary AI-assisted investigation detected alternating background regions on the first page of all 19 collected PDFs and in the additional PNG. In the four reference PDFs, all 41 previously recognised appointment dates fell within the background regions containing their respective Termin/e labels.

    As the page images are already available during processing, we could use the existing image processing capabilities to examine these background transitions without introducing additional tools. This could simplify the identification of field boundaries, particularly for fields containing several lines.

    Whether this approach actually simplifies interpretation remains to be assessed during implementation. If the recognised words and their positions already allow a straightforward and reliable interpretation, we see little reason to introduce additional processing solely for increased robustness. A more extensive project could investigate whether combining both sources of information improves reliability across different capture variations.

14. **Line breaks can affect credit interpretation.**

    In a constructed example, CourseCapture recognised 6 credits when «/ 6 Credits» started on a new line after «Written exam». When we placed the line break between «6» and «Credits», the value remained open. Students can check the assessment text against the source and enter the value manually.

15. **OCR can produce inconsistent spacing in room names.**

    The Causal Analysis PDF shows the same room for nine appointments. Tesseract returned «HS 5» four times and «HS5» five times. CourseCapture preserved both spellings. The room remained identifiable in all nine cases.

16. **Long assessment descriptions can be cut off in the course overview.**

    For Causal Analysis and its tutorial, the assessment alternatives exceed the available row height. Increasing the height of every row would make it harder to compare several courses at a glance. The full text remains available under «Angaben & Quellen».

17. **The Credits field can partially hide a newly entered value.**

    When we entered 0 for the previously unresolved Ethics credits, the clear button appeared alongside the minus and plus buttons, leaving part of the decimal value hidden. When we later entered 2, the clear button was absent and «2.00» was fully visible. Both values were applied correctly.

### Potential additions

Ideas for additional functionality or improvements may arise from our observations or independently. This also includes ideas that could add value to existing functionality even where it already sufficiently fulfils its intended purpose.

Our initial implementation focuses on fulfilling the core requirements defined in V2. We can subsequently assess potential additions based on their practical value, the effort and complexity involved and the time available.

The following list also includes ideas previously discussed in our specifications and initial investigation.

- **Warn users about potentially duplicated courses.** As already suggested in observation 9, we could alert users when they upload multiple courses with the same title.

- **Provide additional course information.** Information such as the teaching format, language, prerequisites or learning objectives could help students decide which courses to take. A separate detail view could accommodate additional information while keeping the semester overview compact.

- **Check the study level.** Students could specify their study level and receive a warning if a selected course is not listed for that level. As discussed in observation 10, this would not establish whether the course can be credited towards their degree.

- **Include general registration reminders.** Students could review, adjust and optionally export suggested default registration deadlines for OLAT and UniPortal to their calendar. These dates would be entered independently of the individual course captures.

- **Save and reopen a planning session.** Students could continue working on their course selection at a later time without uploading and correcting all captures again. We would need to consider whether and how to retain the original captures for the source previews.

- **Allow users to add missing appointments manually.** If an appointment listed in the source is missed during extraction, students could add it using the existing appointment editor.

- **Contact lecturers directly.** Clicking a contact address in the course information could open the student's email application with the recipient already entered.

- **Compare the course selection with a recommended study plan (Musterstudienplan).** Students could identify which compulsory requirements their selection covers and which remain outstanding. This would require additional information about study regulations and individual study progress. As discussed in V2, we consider this more suitable for a larger project.
