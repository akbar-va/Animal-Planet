# Animal Planet — Flask Wildlife Field Guide

A simple Flask web application showcasing wildlife species with custom local SVG imagery, category filtering, search, detailed species profiles, and a JSON API.

## Project Structure

- `app.py` — Flask application, animal catalog data, and routes (`/`, `/animal/<slug>`, `/api/animals`)
- `templates/` — Jinja2 HTML templates (`base.html`, `index.html`, `detail.html`, `404.html`)
- `static/css/style.css` — Responsive dark-theme wildlife styling
- `static/images/` — Local SVG wildlife illustrations
- `requirements.txt` — Python dependencies

## Setup & Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000 in your browser.
