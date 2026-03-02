from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os, json
from scanners.mobsf_scanner import run_mobsf_scan
from flask import render_template

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
REPORT_FOLDER = os.path.join(BASE_DIR, "reports")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)

@app.route("/upload-apk", methods=["POST"])
def upload_apk():
    file = request.files["file"]
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)
    return jsonify({"file_name": file.filename})

@app.route("/scan-apk", methods=["POST"])
def scan_apk():
    apk_name = request.json["file_name"]
    apk_path = os.path.join(UPLOAD_FOLDER, apk_name)

    mobsf_report = run_mobsf_scan(apk_path)

    summary = {
        "High": len(mobsf_report.get("vulnerabilities", {}).get("high", [])),
        "Medium": len(mobsf_report.get("vulnerabilities", {}).get("medium", [])),
        "Low": len(mobsf_report.get("vulnerabilities", {}).get("low", []))
    }

    final_report = {
        "apk": apk_name,
        "tool": "MobSF",
        "summary": summary,
        "raw_report": mobsf_report
    }

    with open(os.path.join(REPORT_FOLDER, "final_report.json"), "w") as f:
        json.dump(final_report, f, indent=4)

    return jsonify({"status": "Scan completed"})

@app.route("/report")
def get_report():
    with open(os.path.join(REPORT_FOLDER, "final_report.json")) as f:
        return jsonify(json.load(f))

@app.route("/download-report")
def download_report():
    return send_file(
        os.path.join(REPORT_FOLDER, "final_report.json"),
        as_attachment=True
    )

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/report-page")
def report_page():
    return render_template("report.html")

if __name__ == "__main__":
    app.run(debug=True)