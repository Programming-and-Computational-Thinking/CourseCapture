# Related projects and design ideas

These projects place CourseCapture alongside other attempts to turn course or
syllabus information into calendar entries. We use them as related examples,
not as proof that our choices are correct. We have not run their applications
or copied their code.

- [University Schedule Parser](https://github.com/M-Alhaig/University-Schedule-Parser)
- [SmartSyllabus](https://github.com/ysyed9/SmartSyllabus)
- [Timetable Scanner](https://github.com/krishte/timetableScanner)

The source review on 4 November 2026 used University Schedule Parser at
[`6722a66`](https://github.com/M-Alhaig/University-Schedule-Parser/tree/6722a665f3dd0c62af923f20b8770b519e58cc96)
and SmartSyllabus at
[`2b21622`](https://github.com/ysyed9/SmartSyllabus/tree/2b21622a46502de0fccfe777f8fc8c31ce8fa281).

## Separating recognition from interpretation

In [Parse.py](https://github.com/M-Alhaig/University-Schedule-Parser/blob/6722a665f3dd0c62af923f20b8770b519e58cc96/app/Parse.py#L369),
`parse()` delegates file conversion, box detection, course extraction and calendar
generation. `extract_and_create_courses()` separates OCR results from
`create_courses()`, which interprets recognised text. Intermediate results have
different meanings: image, boxes, subject dictionaries, Course objects, ICS bytes.

For CourseCapture, a useful boundary is the point where OCR supplies words
and their positions. We can check how those words become course fields and
appointments using the saved OCR output. This lets us investigate a missing
appointment without having to run text recognition again.
