import io
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from PIL import Image
import config
from database.database import init_db
from services import ai_service, prompt_service as ps, evaluation_service as ev

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = config.MAX_UPLOAD_MB * 1024 * 1024
init_db()

def fail(msg, code=400):
    return jsonify(ok=False, error=msg), code

@app.context_processor
def inject():
    return {"demo_mode": config.DEMO_MODE}

@app.get("/")
def index(): return render_template("index.html")
@app.get("/mri-analysis")
def mri_page(): return render_template("mri_analysis.html", max_mb=config.MAX_UPLOAD_MB)
@app.get("/report-explanation")
def report_page(): return render_template("report_explanation.html", samples=ps.SAMPLE_REPORTS, styles=ps.STYLE_LABELS)
@app.get("/prompt-playground")
def playground_page(): return render_template("prompt_playground.html", labels=ps.LABELS, questions=ps.SAMPLE_QUESTIONS)
@app.get("/evaluation")
def evaluation_page(): return render_template("evaluation.html", labels=ps.LABELS)
@app.get("/about")
def about_page(): return render_template("about.html")

@app.post("/analyze-mri")
def analyze_mri():
    f = request.files.get("image")
    if not f or not f.filename:
        return fail("Please choose an image first.")
    name = secure_filename(f.filename)
    ext = name.rsplit(".", 1)[-1].lower() if "." in name else ""
    if ext not in config.ALLOWED_EXT or f.mimetype not in config.ALLOWED_MIME:
        return fail("Only PNG, JPG and JPEG images are allowed.")
    data = f.read()
    try:
        img = Image.open(io.BytesIO(data))
        fmt = img.format
        img.verify()
    except Exception:
        return fail("The file is not a valid image.")
    if fmt not in ("PNG", "JPEG"):
        return fail("Only PNG and JPEG image content is allowed.")
    res = ai_service.describe_image(data, "image/png" if fmt == "PNG" else "image/jpeg", ps.MRI_PROMPT)
    return jsonify(res) if res["ok"] else (jsonify(res), 502)

@app.post("/explain-report")
def explain_report():
    d = request.get_json(silent=True) or {}
    report, style = str(d.get("report", "")).strip(), d.get("style", "simple")
    if not report:
        return fail("Please paste an MRI report first.")
    if len(report) > 6000:
        return fail("Report is too long (max 6000 characters).")
    if style not in ps.STYLES:
        return fail("Unknown explanation style.")
    res = ai_service.explain_report(ps.build_report_prompt(report, style))
    return jsonify(res) if res["ok"] else (jsonify(res), 502)

@app.post("/generate-prompt")
def generate_prompt():
    d = request.get_json(silent=True) or {}
    term, tech = str(d.get("input", "")).strip(), d.get("technique")
    if not term:
        return fail("Please enter an MRI-related term or question.")
    if len(term) > 200:
        return fail("Input is too long (max 200 characters).")
    if tech not in ps.TEMPLATES:
        return fail("Unknown prompting technique.")
    prompt = ps.build_prompt(tech, term)
    res = ai_service.generate_prompt_answer(tech, term, prompt)
    res["prompt"], res["technique"] = prompt, tech
    return jsonify(res) if res["ok"] else (jsonify(res), 502)

@app.post("/evaluate")
def evaluate():
    avg, err = ev.save_evaluation(request.get_json(silent=True) or {})
    return fail(err) if err else jsonify(ok=True, average=avg)

@app.get("/evaluation-results")
def evaluation_results():
    rows, summary = ev.get_results()
    return jsonify(ok=True, results=rows, summary=summary)

@app.errorhandler(413)
def too_big(e): return fail(f"File too large. Maximum size is {config.MAX_UPLOAD_MB} MB.", 413)
@app.errorhandler(404)
def nf(e): return fail("Not found.", 404)
@app.errorhandler(500)
def server_err(e): return fail("Something went wrong on the server. Please try again.", 500)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
