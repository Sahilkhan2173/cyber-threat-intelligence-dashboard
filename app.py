import os, io, csv
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, jsonify, send_file, flash
from dotenv import load_dotenv

from db import init_db, summarize_stats, recent_lookups, insert_lookup, tag_ioc
from services.virustotal import vt_lookup
from services.abuseipdb import abuseipdb_check
from services.feeds import pull_urlhaus_recent

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET", "dev-secret")
DEBUG = os.getenv("DEBUG", "1") == "1"

# Initialize SQLite tables
init_db()

@app.route("/")
def dashboard():
    stats = summarize_stats()
    return render_template("dashboard.html", stats=stats)

@app.route("/lookup", methods=["GET","POST"])
def lookup():
    if request.method == "POST":
        ioc_type = request.form.get("ioc_type")
        value = request.form.get("value","").strip()
        if not value:
            flash("Please enter a value", "warning")
            return redirect(url_for("lookup"))

        results = []
        vt_res = vt_lookup(ioc_type, value)
        if vt_res:
            results.append(vt_res)
        if ioc_type == "ip":
            abuse_res = abuseipdb_check(value)
            if abuse_res:
                results.append(abuse_res)

        combined = 0
        details = {}
        srcs = []
        for r in results:
            s = r.get("score") or r.get("abuseConfidenceScore") or 0
            try: s = int(s)
            except: s = 0
            combined = max(combined, s)
            srcs.append(r.get("source"))
            details.setdefault("sources", []).append(r)

        doc = {
            "type": ioc_type, "value": value, "score": combined,
            "tags": [], "sources": srcs, "details": details,
            "created_at": datetime.utcnow(),
        }
        insert_lookup(doc)
        flash("Lookup saved.", "success")
        return redirect(url_for("history"))
    return render_template("lookup.html")

@app.route("/history")
def history():
    items = list(recent_lookups(limit=300))
    return render_template("history.html", items=items)

@app.route("/api/stats")
def api_stats():
    return jsonify(summarize_stats())

@app.route("/api/tag/<int:ioc_id>", methods=["POST"])
def api_tag(ioc_id):
    tag = request.form.get("tag","").strip()
    if tag:
        tag_ioc(ioc_id, tag)
        return jsonify({"ok": True, "tag": tag})
    return jsonify({"ok": False}), 400

@app.route("/export.csv")
def export_csv():
    items = list(recent_lookups(limit=10000))
    output = io.StringIO()
    w = csv.writer(output)
    w.writerow(["id","type","value","score","tags","sources","created_at"])
    for it in items:
        w.writerow([
            it.id, it.type, it.value, it.score,
            it.tags or "", it.sources or "",
            it.created_at.strftime("%Y-%m-%d %H:%M:%S") if it.created_at else ""
        ])
    output.seek(0)
    return send_file(io.BytesIO(output.getvalue().encode()),
                     as_attachment=True, download_name="cti_export.csv",
                     mimetype="text/csv")

@app.route("/feeds/pull")
def feeds_pull():
    added = pull_urlhaus_recent(limit=40)
    flash(f"Pulled {added} recent items from URLHaus.", "info")
    return redirect(url_for("dashboard"))

if __name__ == "__main__":
    app.run(debug=DEBUG)
