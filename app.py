from flask import Flask, render_template, request, jsonify, send_file
from scanner import scan_website
from database import init_db, save_scan, get_history, get_scan
from io import BytesIO
import csv

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False
init_db()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/scan", methods=["POST"])
def api_scan():
    data = request.get_json(silent=True) or {}
    url = (data.get("url") or "").strip()
    try:
        result = scan_website(url)
        scan_id = save_scan(url, result)
        result["scan_id"] = scan_id
        return jsonify(result)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    except Exception as exc:
        return jsonify({"error": f"Could not scan this website: {exc}"}), 502

@app.route("/api/history")
def history():
    return jsonify(get_history())

@app.route("/api/scan/<int:scan_id>")
def scan_detail(scan_id):
    result = get_scan(scan_id)
    if not result:
        return jsonify({"error": "Scan not found"}), 404
    return jsonify(result)

@app.route("/api/report/<int:scan_id>.csv")
def report_csv(scan_id):
    result = get_scan(scan_id)
    if not result:
        return jsonify({"error": "Scan not found"}), 404
    output = BytesIO()
    # CSV is generated as UTF-8 with BOM for spreadsheet compatibility.
    import io
    text_output = io.StringIO()
    writer = csv.writer(text_output)
    writer.writerow(["Website", result["url"]])
    writer.writerow(["Accessibility score", result["score"]])
    writer.writerow(["Issue count", len(result["issues"])])
    writer.writerow([])
    writer.writerow(["Severity", "Rule", "Count", "Description", "Recommendation"])
    for issue in result["issues"]:
        writer.writerow([issue["severity"], issue["rule"], issue["count"],
                         issue["description"], issue["recommendation"]])
    return send_file(BytesIO(("\ufeff" + text_output.getvalue()).encode("utf-8")),
                     mimetype="text/csv", as_attachment=True,
                     download_name=f"accessibility-report-{scan_id}.csv")

if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
