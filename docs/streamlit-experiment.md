# Streamlit: PDF preview, course editing and downloads

We wanted to see whether a small Python interface lets us check a course
against its source, apply a correction, and export the resulting overview
and calendar. The trial uses two prepared course records and their actual
PDFs. PDFium renders the previews. The sample course data are supplied
directly so the interface can be evaluated independently of OCR.

## What we checked

| Check | What we observed | Evidence |
| --- | --- | --- |
| PDF preview and editing | The selected source PDF appeared beside the editor. We switched from Programming to Ethics, then set Ethics to **2 credits** and shortened its assessment wording. After applying the edit, the overview showed the new values. The captures demonstrate the side-by-side layout and edit flow. | Programming preview · Applied Ethics edit |
| Overview CSV | With both courses selected, we used the labelled CSV button. The file contained two course rows with **6 and 2 credits**, the applied assessment wording, and the sample dates, times and rooms in the **Beispieltermine** column. Re-uploading that file under **CSV prüfen** showed a match. The spreadsheet view showed both Programming appointments in one cell on separate lines. | CSV check · Downloaded CSV · Spreadsheet view |
| Calendar import | We downloaded the `.ics` and imported it into an Outlook test calendar. In the week of **14–20 September 2026**, all three events appeared with the expected course names, Swiss local times and rooms. The Friday entry was a demo date so all three events could be seen together. | Downloaded calendar file · Outlook week view |

## Why Streamlit fits

Streamlit provides the page layout, preview display, form, course selection,
overview table and download controls in Python. That lets us focus on the
course data and planning rules while keeping the source next to the values
students edit. The browser run shows that these pieces work together for our
example. Streamlit can also display validation or conflict messages through
`st.warning`. The application determines when a warning is needed.
[Streamlit tables](https://docs.streamlit.io/develop/concepts/design/dataframes) ·
[Download button](https://docs.streamlit.io/develop/api-reference/widgets/st.download_button) ·
[Warning messages](https://docs.streamlit.io/develop/api-reference/status/st.warning)

## Repeat the run

Open an integrated terminal in the project folder. On Mac, create the
environment once if needed and install the trial packages:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install streamlit==1.66.1 pypdfium2==5.14.0 pillow==13.0.0 icalendar==7.3.0 tzdata==2026.5
```

Start the trial:

```sh
.venv/bin/python -m streamlit run experiments/streamlit_csv_trial.py --server.address 127.0.0.1
```

Open the Local URL. Choose Ethics, inspect its preview, set the credits to
`2`, and apply the edit. Leave both courses selected. Download the overview
CSV and upload it under **CSV prüfen** to check the downloaded contents.
Open **Beispieltermine für den Kalender** for the `.ics` download and compare
the imported week with the three appointments listed in the experiment.
The script header includes standalone
Windows setup.
