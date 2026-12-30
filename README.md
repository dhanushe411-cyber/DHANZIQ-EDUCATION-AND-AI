# DHANZIQ — Multi-Page College Learning Portal

A responsive, multi-page educational website built for a college project with **15 HTML pages**, covering **3 Common Subjects** and **10 Addition Subjects**, each with its own **distinct visual background theme**, an **A to Z Lesson** section (**Basic → Intermediate → Advanced → Master**), and a **20-Question Interactive Quiz** (**260 total questions**).

## Page Structure

### Home Page (`index.html`) — 7 Main Buttons
1. **Tamil Common** → `tamil.html`
2. **English** → `english.html`
3. **Maths Common** → `maths.html`
4. **Addition Subject** → `addition.html`
5. **UPSC** → `upsc.html`
6. **TNPSC** → `tnpsc.html` (**13 official books / 39 PDF parts** from `https://www.tnpsc.gov.in/english/books.html`)
7. **Program** → `program.html` (**4 animated video courses**, **100 paragraphs each / 400 total**: Front-End, Back-End, Java, Python)

### Program Hub (`program.html`) — 4 Video Courses (100 Paragraphs Each)
1. **Front-End** → `program/front-end.html` (`https://www.youtube.com/watch?v=7dSJubxFWv0&t=14s`)
2. **Back-End** → `program/back-end.html` (`https://youtu.be/hsG53qqVvxk?si=IK5fAXrUG7TE-zRE`)
3. **Java** → `program/java.html` (`https://youtu.be/kGxSyqKbzsc?si=Vk4pKogt0aYrSGFA`)
4. **Python** → `program/python.html` (`https://youtu.be/m67-bOpOoPU?si=Gtgww8DJYwnY16S3`)

### UPSC PDF Hub (`upsc.html`) — 4 Buttons (5 PDFs)
1. **History** → `upsc/history.html` (`pdfs/1.pdf` & `pdfs/2.pdf`)
2. **Geography** → `upsc/geography.html` (`pdfs/3.pdf`)
3. **Economics** → `upsc/economics.html` (`pdfs/4.pdf`)
4. **Current Affair** → `upsc/current-affair.html` (`pdfs/5.pdf`)

### Addition Subject Hub (`addition.html`) — 11 Subject Buttons
1. **Physics** → `subjects/physics.html`
2. **Chemistry** → `subjects/chemistry.html`
3. **Bio Botany** → `subjects/bio-botany.html`
4. **Zoology** → `subjects/zoology.html`
5. **History** → `subjects/history.html`
6. **Geography** → `subjects/geography.html`
7. **Civics** → `subjects/civics.html`
8. **Economics** → `subjects/economics.html`
9. **Statistics** → `subjects/statistics.html`
10. **Business Maths** → `subjects/business-maths.html`
11. **Computer** → `subjects/computer.html` (**1,040 lessons across 26 tracks + 30 quiz questions**)

## Features
- **Website Name:** **DHANZIQ** across every page, header, title, and footer.
- **Unique Background Per Subject:** Custom light & dark adaptive backgrounds (temple weave for Tamil Common, royal lined notebook for English, blueprint grid for Maths Common, orbital rings for Physics, molecular dots for Chemistry, emerald canopy for Bio Botany, bio-waves for Zoology, parchment for History, topographic contours for Geography, architectural pillars for Civics, analytical grid for Economics, scatter matrix for Statistics, ledger lines for Business Maths).
- **2 Primary Buttons on Every Subject Page:**
  - **`Lesson`** — Formatted like **Tamil Nadu State Board (Samacheer Kalvi) school textbooks** across **56 numbered Units** (`Unit 1` → `Unit 4` in all 14 subjects), with **30 long textbook paragraphs per Unit** (`120` per subject, `2,640` total including Computer's `1,080` across 27 tracks!). Every paragraph displays a prominent highlighted **Important Title**, generous reading typography, a clickable **Unit Important Titles Quick Index**, **Learning Objectives** (*கற்றல் நோக்கங்கள்*), **Do You Know?** (*உங்களுக்குத் தெரியுமா?*), and **Points to Remember / Unit Summary** (*நினைவில் கொள்க*).
  - **`Quiz`** — **20 interactive MCQ questions per subject** (**5 Basic, 5 Intermediate, 5 Advanced, 5 Master** — **260 total**) with level filter pills, live progress bar, instant explanations, score tracking, and retry.
- **Saved Progress (`localStorage`):** Tracks completed lessons and quiz answers across browser refreshes.
- **Global Search (`Ctrl + K`), Light/Dark Toggle & Printable Notes.**

## User Log In & Local SQLite Database (`login.html` + `server.py`)
- **Passwordless Log In:** Collects **Name**, **E-Mail**, **Phone**, **Address**, and **Like Subject** — **no password required**.
- **Real Local Database:** Double-click **`START_SERVER.bat`** to start `server.py` (Python built-in `http.server` + `sqlite3`, zero installs needed). All login records are saved directly to **`data/dhanziq.db`** (`users` table) on your system!
- **Built-in Viewer & Export:** View all saved users, delete test rows, and click **Export Database as CSV** right on `login.html`. If opened offline via `file://`, it gracefully falls back to browser `localStorage` with CSV export.

## How to Run
- **With Local SQLite Database (Recommended):** Double-click `START_SERVER.bat` (opens `http://localhost:8000/login.html`).
- **Static Browser Mode:** Open `index.html` directly in any modern browser.
