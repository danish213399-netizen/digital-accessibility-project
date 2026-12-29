# PROJECT REPORT
## Digital Accessibility Evaluation and Improvement for Public Websites

### Abstract
Digital accessibility ensures that people with different abilities can use websites and online services. Public websites often contain barriers such as missing image descriptions, unlabeled form fields, poor document structure and inaccessible interactive controls. This project develops AccessCheck, a web-based application that performs selected static HTML accessibility checks on a public webpage. The application uses Python Flask as the backend, HTML/CSS/JavaScript for the user interface, BeautifulSoup for HTML parsing and SQLite for storing scan history. It displays detected issues, severity, recommendations and a heuristic score, and allows users to export a CSV report. The tool supports early identification of common accessibility barriers. It is a screening aid and does not claim full WCAG certification.

### Chapter 1: Introduction
The internet is an important source of public information, education and services. Websites should be designed so that people with visual, hearing, motor and cognitive disabilities can use them. Accessibility barriers can prevent users from understanding content, navigating pages or completing forms. This project proposes a simple automated evaluation tool to identify selected common issues and guide developers toward improvements.

### Chapter 2: Problem Statement
Many public websites are published without sufficient accessibility testing. Developers may overlook alternative text, form labels, document language, heading structure and descriptive links. Manual checking of every page can be time-consuming. A lightweight tool is therefore useful for identifying common problems and presenting recommendations in one dashboard.

### Chapter 3: Objectives
1. Build a web-based accessibility evaluation application.
2. Accept and validate a public webpage URL.
3. Retrieve and parse HTML content.
4. Detect selected accessibility issues.
5. Classify findings by severity.
6. Provide improvement recommendations.
7. Store scan history in SQLite.
8. Generate downloadable CSV reports.

### Chapter 4: Existing and Proposed System
**Existing approach:** Accessibility reviews may be performed manually or with separate browser tools. Manual reviews require time and expertise, while individual tools may present findings in different interfaces.

**Proposed approach:** AccessCheck provides a single interface to submit a public page, run static checks, view results, review recommendations and download a report. It complements, rather than replaces, specialist accessibility testing.

### Chapter 5: System Requirements
**Hardware:** A computer with at least 4 GB RAM, a modern processor and network connectivity.

**Software:** Python 3.10+, Flask, Requests, BeautifulSoup4, SQLite, a modern web browser and a code editor.

### Chapter 6: System Design
**Input:** Public webpage URL.

**Processing:** URL validation, HTTP retrieval, HTML parsing, rule checks, score calculation and database storage.

**Output:** Accessibility score, issue list, recommendations, scan history and CSV report.

**Modules:**
- URL input and validation
- Website retrieval
- HTML parsing
- Accessibility rule engine
- Score and report generation
- Scan history management

### Chapter 7: Methodology
1. The user submits a URL.
2. The backend validates the scheme and resolves the host.
3. The backend requests the public HTML page.
4. BeautifulSoup parses the document.
5. The scanner checks selected HTML accessibility rules.
6. Findings are categorized and recommendations are attached.
7. A heuristic score is calculated.
8. Results are stored in SQLite and returned to the frontend.
9. The frontend displays the results and offers a CSV export.

### Chapter 8: Algorithms
**Algorithm: Website Accessibility Scan**
1. Start.
2. Read URL from user.
3. Validate URL and reject local/private destinations.
4. Fetch HTML content.
5. Parse HTML document.
6. Check title and language.
7. Check image alternative text.
8. Check form labels and accessible names.
9. Check links, buttons, headings, tables and frames.
10. Calculate a heuristic score.
11. Save results.
12. Display report.
13. Stop.

### Chapter 9: Implementation
The backend is implemented in `app.py`, `scanner.py` and `database.py`. The frontend is implemented in `templates/index.html`, `static/style.css` and `static/app.js`. Installation and execution instructions are provided in README.md.

### Chapter 10: Testing
Test cases:
1. Valid public HTML URL — scan should return a report.
2. Invalid URL — validation error should be displayed.
3. Unresolvable domain — clear error should be displayed.
4. Non-HTML URL — scanner should reject the response.
5. Page with image missing alt — image issue should be reported.
6. Page with unlabeled input — form-label issue should be reported.
7. Page with no declared language — language issue should be reported.
8. Scan history — completed scan should appear.
9. CSV report — report should download and contain findings.
10. Large HTML response — scanner should reject pages above the configured size limit.

### Chapter 11: Results and Discussion
The application provides a dashboard with a heuristic score, total issue count, HTTP status and individual findings. Each finding includes a rule identifier, severity, count, explanation and recommendation. Results depend on the HTML returned by the target website. Pages that render content only after JavaScript execution may not be fully assessed by this static scanner.

### Chapter 12: Limitations
- Only one page is scanned per request.
- JavaScript-rendered content may not be present in retrieved HTML.
- Computed colour contrast is not evaluated.
- Keyboard navigation and focus order are not tested.
- Screen-reader output is not tested.
- Automated checks cannot establish complete WCAG conformance.
- The score is a project-specific heuristic, not an official WCAG score.

### Chapter 13: Future Enhancements
- Add Playwright browser automation.
- Integrate axe-core for browser-based automated checks.
- Add multi-page crawling with domain and rate limits.
- Add computed colour contrast analysis.
- Add PDF reports and charts.
- Add user accounts and role-based access.
- Add manual audit checklists and remediation tracking.

### Conclusion
AccessCheck demonstrates how a web application can support early accessibility evaluation of public websites. It identifies selected common HTML accessibility barriers and provides actionable recommendations. By combining automated screening with manual testing and assistive technology evaluation, developers can improve the inclusiveness and usability of public digital services.

### References
1. W3C, Web Content Accessibility Guidelines (WCAG) 2.2, https://www.w3.org/TR/WCAG22/
2. W3C, Web Accessibility Initiative (WAI), https://www.w3.org/WAI/
3. Flask Documentation, https://flask.palletsprojects.com/
4. Beautiful Soup Documentation, https://www.crummy.com/software/BeautifulSoup/bs4/doc/
5. MDN Web Docs, Accessibility, https://developer.mozilla.org/en-US/docs/Web/Accessibility
6. axe-core, https://github.com/dequelabs/axe-core
