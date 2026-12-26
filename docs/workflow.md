# Our main working steps

## 1. Select the OCR topic

We choose OCR extraction as our project topic and look for a practical use that
we understand from our own experience as students.

## 2. Develop the CourseCapture idea

UniLU course detail pages contain appointments, rooms and assessment information,
but planning a semester and creating a personal timetable requires repeatedly
looking up or manually transferring these details. We develop the idea of
CourseCapture: extracting relevant information from captures of several course
pages, bringing it together in an overview, and exporting selected appointments
to a calendar. Manual correction and checking for timetable conflicts make the
results useful for our own course planning.

## 3. Explore feasibility and possible tools

Through discussion with AI, initial experimentation and online research, we
try to explore whether the idea is feasible and appropriate for the course. We start
to define a manageable scope and identify libraries and tools that could help
with recognition, processing and presentation. This gives us a starting point
for deciding what we can reasonably build and what needs closer investigation.

## 4. Examine captures and identify useful information

We look at a few course captures alongside our initial idea and ask which fields
we need and whether the pages contain the information required for the intended
result. We compare examples to understand what a typical page contains and where
courses differ, such as their appointments, locations or credit options.

This is mainly conceptual discussion supported by AI. Connecting the available
information to its intended use helps us think more carefully about features,
limitations and situations that may need manual review.

## 5. Shape the application around its intended use

We consider how we would use the tool to put together our own semester plans.
From this, we decide which capabilities are useful, where users should have
control, and which additions would create more work than value. These practical
judgments, together with the capture review and initial research, form the basis
of our first project specification.

## 6. Use feedback to refine the design and test key ideas

The lecturer's feedback on the first specification answers several open questions
and draws attention to table structure, OCR tools, warnings before export and
possible extensions. We consider these suggestions in relation to our intended
use and the effort appropriate for the project.

We put the complete [capture field map](capture-field-map.md) on paper, developing
our earlier discussion into a structured description of the available fields,
relevant differences and their consequences. In product design,
we collect the reasons for the chosen features, limitations and tools, together
with the initial assessment of the requirements they create. We focus on a
manageable core while retaining potentially useful additions for discussion.

We start by inspecting Tesseract's text and word positions, compare the
alternatives for recognition and table detection, then check the chosen PDF
render setting across the four captures in the field map. The findings support
Tesseract with position-based interpretation for the baseline.
[OCR experiments](ocr-experiments.md)

In a separate [Streamlit trial](streamlit-experiment.md), we use prepared
course records to check whether we can show the source beside the editor,
apply a correction, download an overview with appointments and import sample
events into Outlook. This gives us a practical basis for choosing Streamlit.

## 7. Prepare the implementation plan for feedback

We will bring the specification, [field map](capture-field-map.md),
sample captures and experiment findings together in a plan for generating
CourseCapture with a single request to Codex. We will specify what the three
parts exchange, which checks the application needs and how we will judge the
result. For example, the plan should explain how a corrected room reaches
both the course overview and the calendar export.

We will ask the lecturer to review the plan and use the feedback to refine
the instructions. We will include examples from the course to guide function
design, naming, docstrings and tests.

## 8. Generate and evaluate the application

We will run the agreed instructions in a fresh workspace and record the
generated version in Git. Each team member will review one area in depth:
file processing and OCR, interpretation and checks, or interface and export.

We will compare the result with the requirements, trace an example through
all three areas and try our own course combinations. We will check the
exported appointments against the selected entries after calendar import.
We will document where the instructions worked, which decisions Codex made
on its own and what we changed after testing.
