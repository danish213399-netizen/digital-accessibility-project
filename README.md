# Digital Accessibility Evaluation and Improvement for Public Websites

## 1. Project overview
AccessCheck is an educational web application that scans one public HTML page for selected accessibility issues. It uses Python Flask, Requests, BeautifulSoup, SQLite, HTML, CSS and JavaScript.

## 2. Requirements
- Python 3.10 or later
- pip
- Internet connection to scan public websites

## 3. Installation
Open a terminal in this project folder:

```bash
python -m venv venv
```

Activate the environment:

Windows:
```bash
venv\Scripts\activate
```

macOS/Linux:
```bash
source venv/bin/activate
```

Install packages:
```bash
pip install -r requirements.txt
```

Run:
```bash
python app.py
```

Open `http://127.0.0.1:5000` in a browser.

## 4. How to use
1. Start the Flask application.
2. Enter a public webpage URL.
3. Select Scan website.
4. Review the score and detected issues.
5. Read each recommendation.
6. Download the CSV report.
7. Review previous scans in the history section.

## 5. Accessibility checks included
- Missing or empty page title
- Missing HTML language
- Images without alt attributes
- Form controls without programmatic labels
- Unnamed buttons
- Unnamed links
- Skipped heading levels
- Primary h1 heading count
- Data tables without header cells
- Iframes without title attributes

## 6. Project structure
```text
digital_accessibility_major_project/
├── app.py
├── scanner.py
├── database.py
├── requirements.txt
├── README.md
├── PROJECT_REPORT.md
├── templates/
│   └── index.html
└── static/
    ├── app.js
    └── style.css
```

The SQLite database file is created automatically when the application starts.

## 7. Important limitations
This project is a static HTML screening tool, not a complete WCAG conformance evaluator. It cannot reliably assess computed colour contrast, keyboard operation, focus order, screen-reader behavior, captions, or complex dynamic interactions. Test with keyboard-only navigation, screen readers and a recognized browser-based accessibility engine such as axe-core. Review findings manually against WCAG 2.2.

Only scan public pages you have permission to assess. Do not use this project to test private systems or bypass access controls.


## 8. Publish as a public website with Render

1. Create a GitHub account and a new repository for this project.
2. Upload all project files and folders to the repository. Do not upload your local virtual environment or database file.
3. Create or sign in to a Render account at https://render.com/.
4. In the Render dashboard, choose **New → Blueprint**.
5. Connect GitHub and select your project repository.
6. Render reads `render.yaml`, installs dependencies and starts the Flask app with Gunicorn.
7. When deployment finishes, open the `onrender.com` URL shown by Render.

The exact public URL is assigned by Render and cannot be guaranteed in advance.

### Deployment notes
- The included `render.yaml` configures a Python web service.
- SQLite data on a free hosting instance may be lost when the instance is replaced or restarted because its filesystem is not persistent. For durable production scan history, use a managed PostgreSQL database or an appropriately configured persistent disk.
- Before public use, add stronger request controls, rate limiting, logging and robust redirect/DNS-rebinding protections. Only scan websites you have permission to assess.
