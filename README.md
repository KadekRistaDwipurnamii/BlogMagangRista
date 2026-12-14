# RISTA — Internship Journal Blog

A personal **Internship Journey** website documenting my internship at **Interlace Studies Bali** from **03 August 2026** to **31 December 2026**.

---

## Project Overview

This is a data-driven Flask website that feels like a personal portfolio + interactive timeline + digital journal. Every page is generated dynamically from JSON data files.

---

## Tech Stack

| Layer    | Technology            |
|----------|-----------------------|
| Backend  | Python 3, Flask       |
| Templating | Jinja2              |
| Frontend | HTML, Tailwind CSS, Vanilla JS |
| Icons    | Lucide Icons (CDN)    |
| Data     | JSON files (no database) |

---

## Folder Structure

```
blogmagangrista/
├── app.py                  # Flask application
├── requirements.txt
├── journal_source.md       # Original journal source (Markdown table)
│
├── data/
│   ├── august.json         # August entries (21 entries)
│   ├── september.json      # September entries (22 entries)
│   ├── october.json        # October entries (22 entries)
│   ├── november.json       # November entries (21 entries)
│   └── december.json       # December entries (9 entries, up to 11 Dec)
│
├── templates/
│   ├── base.html           # Shared layout, navbar, footer
│   ├── index.html          # Landing page
│   ├── month.html          # Month overview
│   ├── week.html           # Week timeline
│   ├── day.html            # Daily detail
│   ├── 404.html
│   └── 500.html
│
└── static/
    ├── css/style.css       # Custom styles
    ├── js/main.js          # Vanilla JS (nav, animations)
    └── images/             # Journal photos go here
```

---

## Installation

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate it

**Windows:**
```powershell
.venv\Scripts\activate
```

**macOS/Linux:**
```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## How to Run

```bash
python app.py
```

Open your browser at: **http://localhost:5000**

---

## How to Add a New Daily Journal Entry

1. Open the correct month file in `data/`, e.g. `data/october.json`.
2. Find the right week, or add a new week block.
3. Add your entry to the `entries` array:

```json
{
  "date": "2026-10-05",
  "day": "Monday",
  "type": "work",
  "title": "Your Journal Title",
  "summary": "What you did today...",
  "location": "Interlace Studies Bali",
  "activities": ["Task 1", "Task 2"],
  "tools": ["Python", "VS Code"],
  "output": "What you produced.",
  "learning": "What you learned.",
  "reflection": "Your thoughts.",
  "images": []
}
```

**Entry types:**
- `"type": "work"` — normal work day
- `"type": "dayoff"` — day off (holiday, exam, etc.)

**Rules:**
- Leave any field as `""` or `[]` if you have no content. The UI will hide empty sections automatically.
- Make sure dates are sorted chronologically within each week.
- The `date` format must be `YYYY-MM-DD`.

---

## How to Add a New Month

If a month file is empty and you want to start adding entries:

1. Open `data/october.json` (or whichever month).
2. Replace the content with the full structure:

```json
{
  "month": "October",
  "year": 2026,
  "weeks": [
    {
      "week": 1,
      "label": "Week 1",
      "start_date": "2026-10-05",
      "end_date": "2026-10-09",
      "entries": []
    }
  ]
}
```

3. Add entries inside `"entries"`.

---

## How to Add a Photo

1. Copy your image into `static/images/`. Example:
   ```
   static/images/october-05-workshop.jpg
   ```

2. Add the path to the `images` array in the JSON entry:
   ```json
   "images": ["/static/images/october-05-workshop.jpg"]
   ```

3. The photo will appear in the "Documentation" section of that day's page.

---

## How Week Grouping Works

Weeks follow the **Monday–Friday working period** of the internship:

- Week 1: First Mon–Fri of the month
- Week 2: Second Mon–Fri
- etc.

Day-off entries still appear on their actual date within the correct week.

The `start_date` and `end_date` in each week block define the display range.

The app sorts entries chronologically automatically.

---

## Routes

| URL | Page |
|-----|------|
| `/` | Landing page |
| `/journal/august` | August overview |
| `/journal/august/week-1` | August Week 1 |
| `/journal/august/2026-08-03` | Daily detail |

---

## About

- **Name:** Kadek Rista Dwi Purnami  
- **University:** Universitas Pendidikan Ganesha  
- **Program:** Ilmu Komputer  
- **Internship:** Interlace Studies Bali  
- **Period:** 03 August – 31 December 2026  

To edit these details, open `app.py` and find the `ABOUT` dictionary near the top.
