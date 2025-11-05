from flask import Flask, render_template, request, jsonify, send_file
from reviewer import analyze_code, generate_ai_review
import os
import json
from io import BytesIO

app = Flask(__name__, static_folder="static", template_folder="templates")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/review", methods=["POST"])
def review():
    data = request.json or request.form
    code = data.get("code", "")
    filename = data.get("filename", "uploaded_code.py")
    use_ai = data.get("use_ai", "false").lower() == "true"

    if not code:
        return jsonify({"error": "No code provided"}), 400

    report = analyze_code(code, filename=filename)

    ai_review_text = None
    if use_ai:
        openai_key = os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_KEY")
        if not openai_key:
            report.setdefault("warnings", []).append("OPENAI_API_KEY not set — AI review skipped.")
        else:
            try:
                ai_review_text = generate_ai_review(code, filename=filename, api_key=openai_key)
                report["ai_review"] = ai_review_text
            except Exception as e:
                report.setdefault("errors", []).append(f"AI review failed: {str(e)}")

    return jsonify(report)

@app.route("/download", methods=["POST"])
def download_report():
    payload = request.json
    if not payload:
        return jsonify({"error": "No report provided"}), 400
    buf = BytesIO()
    buf.write(json.dumps(payload, indent=2).encode("utf-8"))
    buf.seek(0)
    return send_file(buf, as_attachment=True, download_name="code_review_report.json", mimetype="application/json")

if __name__ == "__main__":
    app.run(debug=True, port=5000)
