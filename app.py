"""
app.py - Internship Journal Blog
Flask backend for Kadek Rista's internship journey website.
Data is loaded from JSON files in /data folder.
"""

from flask import Flask, render_template, abort
import json
import os
from datetime import datetime, date

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "public", "static"),
    static_url_path="/static",
)

# =============================================================================
# CONFIGURATION
# =============================================================================

MONTHS_ORDER = ["august", "september", "october", "november", "december"]

MONTH_DISPLAY = {
    "august":    "August",
    "september": "September",
    "october":   "October",
    "november":  "November",
    "december":  "December",
}

ABOUT = {
    "name":         "Kadek Rista Dwi Purnami",
    "university":   "Universitas Pendidikan Ganesha",
    "program":      "Ilmu Komputer",
    "organization": "Interlace Studies Bali",
    "role":         "IT Intern — EduGates & Scraper Engineering",
    "start":        "03 August 2026",
    "end":          "31 December 2026",
}

HIGHLIGHTS = [
    {
        "icon": "terminal",
        "accent": "indigo",
        "tag": "Engineering",
        "title": "EduGates Unified Scraper CLI v2.0",
        "desc": "Membangun unified scraping engine berbasis Python 3.12+, Pydantic v2, Click, Rich, Firecrawl MCP, pdfplumber, dan Cloudflare R2 Sync untuk 4.325+ perguruan tinggi nasional.",
        "metric": "4,325+ Kampus Target",
    },
    {
        "icon": "users",
        "accent": "cyan",
        "tag": "UX Research",
        "title": "User Research & Product Discovery",
        "desc": "Penerjunan langsung ke Undiksha mewawancarai 22 mahasiswa baru, menganalisis insight, menyusun POV Statement, hingga ideasi dan prioritas fitur EduGates.",
        "metric": "22 Responden Wawancara",
    },
    {
        "icon": "check-square",
        "accent": "emerald",
        "tag": "QA & CBT",
        "title": "ExamGates & Production Readiness",
        "desc": "Menyusun paket soal UTBK/SNBT & TKA untuk pengujian fitur CBT ExamGates, melakukan QA menyeluruh pada website EduGates, serta validasi kesiapan menuju production.",
        "metric": "CBT & Production QA",
    },
    {
        "icon": "sparkles",
        "accent": "pink",
        "tag": "Collaboration",
        "title": "Agile Workflow & Team Culture",
        "desc": "Terlibat aktif dalam Daily Stand-up, integrasi kode tim developer Interlace Studies Bali, evaluasi deployment VPS, hingga sesi bimbingan dan Monev LPMPP Undiksha.",
        "metric": "5 Bulan Kolaborasi",
    },
]

TECH_STACK = [
    "Python 3.12+",
    "Flask & Jinja2",
    "Pydantic v2",
    "Firecrawl MCP",
    "Click · Questionary · Rich",
    "pdfplumber",
    "Cloudflare R2",
    "Data Consolidation",
    "User Research",
    "Agile / Scrum",
    "QA & CBT Testing",
]

DOCUMENTATION_GALLERY = [
    {
        "id": "onboarding",
        "num": "01",
        "category": "team",
        "category_label": "Team & Culture",
        "title": "Onboarding Magang Interlace Studies Bali",
        "caption": "Kegiatan onboarding dan pengenalan awal bersama seluruh tim Interlace Studies Bali — mengawali perjalanan magang 5 bulan di proyek EduGates.",
        "image": "/static/images/docs/onboarding.jpg",
        "featured": True,
    },
    {
        "id": "edugates-cli",
        "num": "06",
        "category": "technical",
        "category_label": "Technical Build",
        "title": "EduGates Unified Scraper Engine (CLI v2.0)",
        "caption": "Tampilan antarmuka CLI interaktif Scraper Tools EduGates: PDDikti Master Sync (4.325 Perguruan Tinggi), Firecrawl Engine, Pydantic v2 Strict Validation, dan Cloudflare R2 Sync.",
        "image": "/static/images/docs/edugates-cli.png",
        "featured": True,
    },
    {
        "id": "standup-1",
        "num": "02",
        "category": "team",
        "category_label": "Team & Culture",
        "title": "Koordinasi Tim — Daily Stand-up",
        "caption": "Sesi Stand-Up Meeting pagi untuk update progres harian, berbagi kendala teknis, dan menyelaraskan target kerja tim developer.",
        "image": "/static/images/docs/standup-1.jpg",
        "featured": False,
    },
    {
        "id": "standup-2",
        "num": "02",
        "category": "team",
        "category_label": "Team & Culture",
        "title": "Suasana Stand-up di Ruang Kerja",
        "caption": "Briefing singkat bersama seluruh tim IT dan magang Interlace Studies Bali sebelum memulai pengerjaan sprint harian.",
        "image": "/static/images/docs/standup-2.jpg",
        "featured": False,
    },
    {
        "id": "bimbingan-1",
        "num": "03",
        "category": "academic",
        "category_label": "Academic & Monev",
        "title": "Kunjungan & Bimbingan Dosen Pembimbing",
        "caption": "Kunjungan sekaligus sesi bimbingan dan review progres pengembangan EduGates langsung bersama Dosen Pembimbing Magang Undiksha.",
        "image": "/static/images/docs/bimbingan-1.jpg",
        "featured": False,
    },
    {
        "id": "bimbingan-2",
        "num": "03",
        "category": "academic",
        "category_label": "Academic & Monev",
        "title": "Diskusi Teknis & Evaluasi Progres",
        "caption": "Pemaparan perkembangan sistem, struktur data, dan diskusi solusi bersama dosen pembimbing serta rekan mahasiswa magang.",
        "image": "/static/images/docs/bimbingan-2.jpg",
        "featured": False,
    },
    {
        "id": "monev-1",
        "num": "04",
        "category": "academic",
        "category_label": "Academic & Monev",
        "title": "Monev Kepala LPMPP Undiksha",
        "caption": "Momen penyerahan cenderamata dan foto bersama dalam kunjungan Monitoring dan Evaluasi (Monev) Kepala LPMPP Undiksha di Interlace Studies Bali.",
        "image": "/static/images/docs/monev-1.jpg",
        "featured": False,
    },
    {
        "id": "monev-2",
        "num": "04",
        "category": "academic",
        "category_label": "Academic & Monev",
        "title": "Sesi Evaluasi Bersama Kepala LPMPP",
        "caption": "Diskusi hangat dan evaluasi pelaksanaan program magang mahasiswa Ilmu Komputer Undiksha bersama Kepala LPMPP.",
        "image": "/static/images/docs/monev-2.jpg",
        "featured": False,
    },
    {
        "id": "tim-it-1",
        "num": "05",
        "category": "team",
        "category_label": "Team & Culture",
        "title": "Foto Bersama Tim IT Magang Interlace",
        "caption": "Kebersamaan seluruh Tim Developer & Magang IT Interlace Studies Bali mengenakan seragam polo biru khas Interlace.",
        "image": "/static/images/docs/tim-it-1.jpg",
        "featured": True,
    },
    {
        "id": "tim-it-2",
        "num": "05",
        "category": "team",
        "category_label": "Team & Culture",
        "title": "Keluarga Besar Tim Dev Interlace",
        "caption": "Potret penuh kebersamaan tim pengembangan perangkat lunak Interlace Studies Bali yang solid dan suportif.",
        "image": "/static/images/docs/tim-it-2.jpg",
        "featured": False,
    },
]

# =============================================================================
# DATA HELPERS
# =============================================================================

def load_month_data(month_name: str) -> dict | None:
    """Load JSON data for a given month name (e.g. 'august')."""
    filepath = os.path.join(DATA_DIR, f"{month_name}.json")
    if not os.path.exists(filepath):
        return None
    try:
        with open(filepath, "r", encoding="utf-8-sig") as f:
            data = json.load(f)
        # Sort weeks by start_date, sort entries within each week
        for week in data.get("weeks", []):
            week["entries"] = sorted(
                week.get("entries", []),
                key=lambda e: e.get("date", "")
            )
        data["weeks"] = sorted(
            data.get("weeks", []),
            key=lambda w: w.get("start_date", "")
        )
        return data
    except (json.JSONDecodeError, KeyError):
        return None


def get_all_entries(month_data: dict) -> list:
    """Flatten all entries from a month's weeks into a single list."""
    entries = []
    for week in month_data.get("weeks", []):
        entries.extend(week.get("entries", []))
    return entries


def get_entry_by_date(month_data: dict, date_str: str) -> dict | None:
    """Find a single entry by its ISO date string or slug."""
    for entry in get_all_entries(month_data):
        if entry.get("slug") == date_str or entry.get("date") == date_str:
            return entry
    return None


def get_week_data(month_data: dict, week_number: int) -> dict | None:
    """Find week data by week number (1-indexed)."""
    for week in month_data.get("weeks", []):
        if week.get("week") == week_number:
            return week
    return None


def get_all_months_summary() -> list:
    """Return summary info for all months (for index page)."""
    # First identify which months have data to determine active/latest month
    active_months = []
    for month_key in MONTHS_ORDER:
        data = load_month_data(month_key)
        if data and len(get_all_entries(data)) > 0:
            active_months.append(month_key)

    latest_active_month = active_months[-1] if active_months else None

    summaries = []
    for month_key in MONTHS_ORDER:
        data = load_month_data(month_key)
        entry_count = 0
        has_data = False
        date_range = "Coming soon"
        timeline_status = "upcoming"
        status_label = "Upcoming"

        if data:
            entries = get_all_entries(data)
            entry_count = len(entries)
            has_data = entry_count > 0
            if has_data:
                start_dt = datetime.strptime(entries[0]["date"], "%Y-%m-%d")
                end_dt = datetime.strptime(entries[-1]["date"], "%Y-%m-%d")
                date_range = f"{start_dt.strftime('%d %b')} \u2013 {end_dt.strftime('%d %b')}"

                if month_key == latest_active_month:
                    timeline_status = "current"
                    status_label = "In Progress"
                else:
                    timeline_status = "completed"
                    status_label = "Completed"

        summaries.append({
            "key":   month_key,
            "name":  MONTH_DISPLAY.get(month_key, month_key.capitalize()),
            "year":  2026,
            "count": entry_count,
            "has_data": has_data,
            "date_range": date_range,
            "timeline_status": timeline_status,
            "status_label": status_label,
        })
    return summaries


def get_all_journal_entries() -> list:
    """Return all entries across all months with their month_key."""
    all_entries = []
    for month_key in MONTHS_ORDER:
        data = load_month_data(month_key)
        if data:
            for week in data.get("weeks", []):
                for entry in week.get("entries", []):
                    entry_copy = dict(entry)
                    entry_copy["month_key"] = month_key
                    all_entries.append(entry_copy)
    all_entries.sort(key=lambda e: (e.get("date", ""), e.get("slug", "")))
    return all_entries


def prev_next_entries(month_data_or_date, current_date_str=None) -> tuple:
    """Return (prev_entry, next_entry) for navigation on the day page across months."""
    target = current_date_str if current_date_str is not None else month_data_or_date
    all_entries = get_all_journal_entries()
    idx = next((i for i, e in enumerate(all_entries) if e.get("slug") == target or e.get("date") == target), None)
    if idx is None:
        return None, None
    prev_entry = all_entries[idx - 1] if idx > 0 else None
    next_entry = all_entries[idx + 1] if idx < len(all_entries) - 1 else None
    return prev_entry, next_entry


def format_date_range(start: str, end: str) -> str:
    """Format a date range like '03 – 07 August 2026'."""
    try:
        s = datetime.strptime(start, "%Y-%m-%d")
        e = datetime.strptime(end, "%Y-%m-%d")
        if s.month == e.month:
            return f"{s.day:02d} \u2013 {e.day:02d} {s.strftime('%B %Y')}"
        return f"{s.strftime('%d %b')} \u2013 {e.strftime('%d %b %Y')}"
    except Exception:
        return f"{start} \u2013 {end}"


# Make helpers available in all templates
app.jinja_env.globals.update(
    format_date_range=format_date_range,
    MONTHS_ORDER=MONTHS_ORDER,
    MONTH_DISPLAY=MONTH_DISPLAY,
)

# =============================================================================
# ROUTES
# =============================================================================

@app.route("/")
def index():
    """Landing page with hero, highlights, documentation gallery, journal, and about."""
    months = get_all_months_summary()
    all_entries = get_all_journal_entries()

    total_weeks = 0
    for month_key in MONTHS_ORDER:
        mdata = load_month_data(month_key)
        if mdata:
            total_weeks += len(mdata.get("weeks", []))

    active_months_count = sum(1 for m in months if m["has_data"])
    recent_entries = list(reversed(all_entries[-3:]))

    stats = {
        "total_entries": len(all_entries),
        "total_weeks": total_weeks,
        "active_months": active_months_count,
        "total_photos": len(DOCUMENTATION_GALLERY),
    }

    latest_entry = all_entries[-1] if all_entries else None

    return render_template(
        "index.html",
        months=months,
        about=ABOUT,
        stats=stats,
        highlights=HIGHLIGHTS,
        tech_stack=TECH_STACK,
        gallery=DOCUMENTATION_GALLERY,
        recent_entries=recent_entries,
        latest_entry=latest_entry,
    )


@app.route("/journal/<month_key>")
def month_page(month_key: str):
    """Month overview page showing weeks."""
    month_key = month_key.lower()
    if month_key not in MONTHS_ORDER:
        abort(404)

    data = load_month_data(month_key)
    if data is None:
        abort(404)

    entry_count = len(get_all_entries(data))
    return render_template(
        "month.html",
        month_key=month_key,
        month_name=MONTH_DISPLAY.get(month_key, month_key.capitalize()),
        data=data,
        entry_count=entry_count,
    )


@app.route("/journal/<month_key>/week-<int:week_number>")
def week_page(month_key: str, week_number: int):
    """Week detail page showing daily entries."""
    month_key = month_key.lower()
    if month_key not in MONTHS_ORDER:
        abort(404)

    data = load_month_data(month_key)
    if data is None:
        abort(404)

    week = get_week_data(data, week_number)
    if week is None:
        abort(404)

    return render_template(
        "week.html",
        month_key=month_key,
        month_name=MONTH_DISPLAY.get(month_key, month_key.capitalize()),
        data=data,
        week=week,
    )


@app.route("/journal/<month_key>/<date_str>")
def day_page(month_key: str, date_str: str):
    """Daily detail page."""
    month_key = month_key.lower()
    if month_key not in MONTHS_ORDER:
        abort(404)

    # Validate date format (supports YYYY-MM-DD or YYYY-MM-DD-N)
    clean_date = date_str[:10]
    try:
        datetime.strptime(clean_date, "%Y-%m-%d")
    except ValueError:
        abort(404)

    data = load_month_data(month_key)
    if data is None:
        abort(404)

    entry = get_entry_by_date(data, date_str)
    if entry is None:
        abort(404)

    # Find which week this entry belongs to
    current_week = None
    for week in data.get("weeks", []):
        for e in week.get("entries", []):
            if e.get("slug") == date_str or (not e.get("slug") and e.get("date") == date_str) or e == entry:
                current_week = week
                break
        if current_week:
            break

    prev_entry, next_entry = prev_next_entries(data, date_str)

    # Calculate chronological day number & journey progress
    all_entries = get_all_journal_entries()
    total_days = len(all_entries)
    entry_slug = entry.get("slug") or entry.get("date")
    day_idx = next(
        (i for i, e in enumerate(all_entries) if (e.get("slug") or e.get("date")) == entry_slug),
        0,
    )
    day_number = day_idx + 1
    journey_percent = round((day_number / total_days) * 100) if total_days else 0

    # Format entry date for display
    dt = datetime.strptime(clean_date, "%Y-%m-%d")
    formatted_date = f"{dt.day} {dt.strftime('%B %Y')}"
    if entry.get("slug") and entry.get("slug") != entry.get("date"):
        formatted_date += " (Part 2)"

    return render_template(
        "day.html",
        month_key=month_key,
        month_name=MONTH_DISPLAY.get(month_key, month_key.capitalize()),
        data=data,
        entry=entry,
        current_week=current_week,
        prev_entry=prev_entry,
        next_entry=next_entry,
        formatted_date=formatted_date,
        day_number=day_number,
        total_days=total_days,
        journey_percent=journey_percent,
    )


# =============================================================================
# ERROR HANDLERS
# =============================================================================

@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


@app.errorhandler(500)
def server_error(e):
    return render_template("500.html"), 500


# =============================================================================
# MAIN
# =============================================================================

if __name__ == "__main__":
    app.run(debug=True, port=5000)
