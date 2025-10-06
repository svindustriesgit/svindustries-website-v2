# SV Industries — Website (Flask + Tailwind-lite CSS)

Production-ready starter for SV Industries with:
- Flask backend (Python)
- Responsive HTML templates
- Header + Side navigation
- Contact form (local email handler OR Formspree)
- SEO metadata + JSON-LD
- Selenium Page Object Model (POM) tests (pytest)

## Quick Start

```bash
# 1) Setup
python -m venv .venv
source .venv/bin/activate  # on Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 2) Run locally
export FLASK_APP=run.py     # Windows: set FLASK_APP=run.py
flask run                   # http://127.0.0.1:5000

# Optional: Use Formspree/Web3Forms instead of local mail handler
# Update CONTACT_FORM_MODE in app/config.py to 'formspree' and put your endpoint.
```

## Deploy
- **GitHub Pages** serves static only (no Python). Use Netlify/Render/Heroku for Flask.
- For static-only mode, you can export templates to a single `index.html` (already provided earlier).

## Tests (Selenium POM)
```bash
pip install -r tests/requirements_tests.txt
pytest -q
```
See `tests/README_TESTS.md` for driver options.

## Structure
```
sv-industries-site/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── routes.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── services.html
│   │   ├── airtech.html
│   │   ├── material.html
│   │   ├── about.html
│   │   └── contact.html
│   └── static/
│       ├── css/styles.css
│       ├── js/main.js
│       └── img/ (logo + placeholders)
│
├── run.py
├── requirements.txt
├── README.md
└── tests/
    ├── README_TESTS.md
    ├── requirements_tests.txt
    ├── conftest.py
    ├── pages/
    │   ├── base_page.py
    │   ├── home_page.py
    │   └── contact_page.py
    ├── test_smoke.py
    └── test_contact_form.py
```

## Credits & License
© SV Industries. All rights reserved.
