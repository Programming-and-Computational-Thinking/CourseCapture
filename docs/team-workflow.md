# CourseCapture – Team Collaboration and Further Development

## 1. Division of work

| | Ferdinand | Justin | Lea |
|---|---|---|---|
| **Main responsibility** | File processing, text recognition and spatial reconstruction | Interpretation, data validation and semester planning | User interface, session management and export |
| **Functionality** | PDF and PNG processing, image preparation, OCR, reconstruction of rows and columns, assignment of recognised content to fields | Interpretation of course information, appointments and credit alternatives, data validation, conflict detection and credit calculation | Display and editing of course information and appointments, source preview, user interactions, session management, CSV and ICS export |
| **Implementation** | `ocr.py` and the functions `_lines()` and `_fields()` in `interpret.py` | Remaining functions in `interpret.py` and `planning.py` | `app.py` and `export.py` |
| **Automated tests** | `test_interpret.py` – file processing, OCR and spatial reconstruction | `test_interpret.py` – interpretation of course information and appointments; `test_planning.py` – validation, conflict detection and credit calculation | `test_app.py` and export-related tests in `test_planning.py` |
| **Additional evaluation focus** | Recognition and reconstruction accuracy across different course captures | Correct interpretation and processing of varying, incomplete or ambiguous information | Usability, interaction workflows and correctness of exported information in external applications |

### Shared responsibilities

- **Data structures (`model.py`), interfaces and interaction between components.**
- Understanding of the overall application and development tools.
- Evaluation using additional, previously unseen course captures.
- Reviewing each other's contributions.
- Project documentation and presentation.

Each team member takes primary responsibility for understanding and critically assessing the AI-generated implementation within their area, evaluating the adequacy of existing tests, investigating potential improvements and implementing justified changes. **AND use their own current schedule of courses to test the whole application, + add their captures to the shared OneDrive folder.** The respective findings (in general and specifically from their own schedule) and contributions will form part of our documentation and presentation.

We will reassess the distribution of work as the project progresses and adjust responsibilities where necessary.

## 2. Working with Git

### Workflow

- `main` represents our shared, functioning application.
- Start each new task from an updated `main` and create a separate branch.
- Organise related changes into meaningful commits.
- Run the established development checks and manually verify affected functionality where appropriate.
- Have at least one other team member review the Pull Request before merging.

### Naming conventions

Use `firstname/short-task-description` for branches, for example:

```text
ferdinand/ocr-evaluation
justin/credit-interpretation
lea/course-overview
```

Use English for commit messages and Pull Requests. Commit messages should briefly describe the change, for example:

```text
Extend tests for ambiguous credit alternatives
Improve reconstruction of multiline table fields
Adjust source preview and appointment editor layout
```

### Pull Request descriptions

We suggest the following structure, keeping the description proportionate to the change.

```markdown
## Changes
What was changed?

## Reason
Why was the change necessary or valuable?

## Verification
How was the change verified and what were the results?
```

### Side note: Working on shared files

We can work independently on different functions within the same file. Git can generally merge these changes automatically. This is particularly relevant for `interpret.py`, `test_interpret.py` and `test_planning.py`.

Coordinate changes to shared data structures, interfaces, test data, dependencies and project configuration with the affected team members beforehand.

For example, changes to the structure returned by `_fields()` may affect the subsequent interpretation of course information, even if Git can merge both contributions without reporting a conflict.

Resolve merge conflicts together with the affected team members.

## 3. Shared documentation

| Document | Purpose |
|---|---|
| Project Specification V3 | Functional requirements, architecture, interfaces, testing, acceptance criteria and implementation prompts |
| Capture Field Map | Initial source investigation **and shared collection of further observations / limitations and potential additions** |
| System Context View | Interaction between students, CourseCapture, source material and external applications |
| Container View | Internal responsibilities and information exchange between application components |
| Supporting documentation | Preparatory work, OCR experiments and Streamlit feasibility experiment  CHECK OneDrive e.g. for captures and full experiments |

V3 establishes the specification against which we developed and accepted the AI-generated base case. Subsequent decisions, improvements and deviations should remain distinguishable from the original specification.

We collect relevant new observations and ideas in the designated section of the Capture Field Map. These may arise from examining source material, reviewing the implementation, testing or using the application.

**Each team member should retain relevant AI conversations, experimental findings and significant implementation decisions for our final project documentation.**

