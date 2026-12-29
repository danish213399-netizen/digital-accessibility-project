import ipaddress
import socket
from urllib.parse import urlparse
import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "PublicWebsiteAccessibilityAuditor/1.0 (educational project)"}
TIMEOUT = 15

def validate_url(raw_url):
    parsed = urlparse(raw_url if "://" in raw_url else "https://" + raw_url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise ValueError("Enter a valid HTTP or HTTPS website URL.")
    host = parsed.hostname.lower()
    if host in ("localhost",) or host.endswith(".local"):
        raise ValueError("Local and private network addresses are not allowed.")
    try:
        addresses = socket.getaddrinfo(host, None)
        for item in addresses:
            ip = ipaddress.ip_address(item[4][0])
            if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved:
                raise ValueError("Scanning private or local network addresses is not allowed.")
    except socket.gaierror:
        raise ValueError("The website domain could not be resolved.")
    return parsed.geturl()

def add_issue(issues, severity, rule, count, description, recommendation):
    if count > 0:
        issues.append({
            "severity": severity, "rule": rule, "count": int(count),
            "description": description, "recommendation": recommendation
        })

def scan_website(raw_url):
    url = validate_url(raw_url)
    response = requests.get(url, headers=HEADERS, timeout=TIMEOUT,
                            allow_redirects=True)
    response.raise_for_status()
    if len(response.content) > 3_000_000:
        raise ValueError("The page is too large for this educational scanner (limit: 3 MB).")
    content_type = response.headers.get("Content-Type", "")
    if "text/html" not in content_type.lower():
        raise ValueError("The URL did not return an HTML page.")
    soup = BeautifulSoup(response.text, "html.parser")
    issues = []

    add_issue(issues, "serious", "missing-page-title",
              len(soup.find_all("title")) == 0 or not soup.title.get_text(strip=True),
              "The page has no meaningful document title.",
              "Add a concise, descriptive title inside the HTML title element.")
    html = soup.find("html")
    add_issue(issues, "serious", "missing-document-language",
              not html or not html.get("lang"),
              "The document language is not declared.",
              'Add a valid language attribute, for example <html lang="en">.')

    images = soup.find_all("img")
    missing_alt = sum(1 for img in images if img.get("alt") is None)
    add_issue(issues, "serious", "images-missing-alt", missing_alt,
              "Images are missing alternative text attributes.",
              "Provide meaningful alt text for informative images. Use alt=\"\" for decorative images.")

    inputs = soup.find_all(["input", "select", "textarea"])
    unlabeled = 0
    for element in inputs:
        if element.get("type", "").lower() in ("hidden", "submit", "button", "reset", "image"):
            continue
        element_id = element.get("id")
        has_label = bool(element.get("aria-label") or element.get("aria-labelledby"))
        if element_id and soup.find("label", attrs={"for": element_id}):
            has_label = True
        if element.find_parent("label"):
            has_label = True
        if not has_label:
            unlabeled += 1
    add_issue(issues, "serious", "unlabeled-form-controls", unlabeled,
              "Form controls do not have a programmatic label.",
              "Associate each control with a label, or use an appropriate accessible name.")

    buttons = soup.find_all("button")
    empty_buttons = sum(1 for b in buttons if not b.get_text(" ", strip=True)
                        and not b.get("aria-label") and not b.get("title"))
    add_issue(issues, "serious", "unnamed-buttons", empty_buttons,
              "Buttons may not have an accessible name.",
              "Add visible button text or a clear aria-label.")

    links = soup.find_all("a", href=True)
    empty_links = sum(1 for a in links if not a.get_text(" ", strip=True)
                      and not a.find("img", alt=True) and not a.get("aria-label")
                      and not a.get("title"))
    add_issue(issues, "moderate", "unnamed-links", empty_links,
              "Links may not have an accessible name.",
              "Give each link descriptive text or an accessible name.")

    headings = [(int(h.name[1]), h) for h in soup.find_all(["h1","h2","h3","h4","h5","h6"])]
    skipped = 0
    previous = 0
    for level, _ in headings:
        if previous and level > previous + 1:
            skipped += 1
        previous = level
    add_issue(issues, "moderate", "heading-level-skips", skipped,
              "Heading levels skip one or more levels.",
              "Organize headings hierarchically without jumping, for example h1 to h2 to h3.")

    h1_count = len(soup.find_all("h1"))
    add_issue(issues, "moderate", "h1-count", abs(h1_count - 1),
              "The page should normally have one clear primary heading.",
              "Use one descriptive h1 for the main page topic.")

    tables = soup.find_all("table")
    tables_without_headers = sum(1 for table in tables if not table.find("th"))
    add_issue(issues, "moderate", "tables-without-headers", tables_without_headers,
              "Data tables may be missing header cells.",
              "Use th elements and suitable scope attributes for table headers.")

    frames = soup.find_all("iframe")
    untitled_frames = sum(1 for frame in frames if not frame.get("title"))
    add_issue(issues, "moderate", "iframes-without-title", untitled_frames,
              "Embedded frames are missing descriptive titles.",
              "Add a concise title attribute to each iframe.")

    # Static HTML cannot reliably determine computed contrast, keyboard behavior,
    # or the accessible name computed by a browser. Those require browser/manual tests.
    score = max(0, min(100, 100 - sum(
        issue["count"] * (8 if issue["severity"] == "serious" else 4)
        for issue in issues
    )))
    return {
        "url": response.url,
        "status_code": response.status_code,
        "score": score,
        "grade": "Good" if score >= 90 else "Needs improvement" if score >= 70 else "Poor",
        "issues": issues,
        "limitations": [
            "This educational scanner performs static HTML checks on one page.",
            "It does not certify WCAG conformance.",
            "Computed colour contrast, keyboard-only operation, focus visibility, screen-reader behavior and dynamic content require browser-based and manual testing.",
            "A zero-issue result does not prove that a website is accessible."
        ]
    }
