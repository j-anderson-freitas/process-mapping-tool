import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

from flask import Flask, render_template, jsonify, request, redirect, url_for, abort
from services.db_service import DBService
from services.openai_service import OpenAIService

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "default_dev_key")

db = DBService()
openai_svc = OpenAIService()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/generate", methods=["POST"])
def generate():
    description = request.form.get("description")
    if not description:
        return "Description is required", 400
    
    # 1. Generate JSON via AI
    diagram_json = openai_svc.generate_diagram(description)
    if not diagram_json:
        return "Failed to generate diagram from AI", 500
    
    # 2. Save to DB
    process = db.create_process(description, diagram_json)
    if not process:
        return "Database Error", 500
        
    # 3. Redirect to Admin View
    return redirect(url_for('view_process_admin', process_id=process['id'], admin_token=process['admin_token']))

@app.route("/process/<process_id>")
def view_process_public(process_id):
    process = db.get_process_public(process_id)
    if not process:
        abort(404)
    return render_template("diagram.html", process=process, is_admin=False)

@app.route("/process/<process_id>/<admin_token>")
def view_process_admin(process_id, admin_token):
    process = db.get_process_admin(process_id, admin_token)
    if not process:
        abort(404)
    
    suggestions = db.get_pending_suggestions(process_id)
    return render_template("diagram.html", process=process, is_admin=True, suggestions=suggestions)

@app.route("/api/suggest", methods=["POST"])
def suggest_change():
    process_id = request.form.get("process_id")
    text = request.form.get("suggested_text")
    if not process_id or not text:
        return "Missing data", 400
    
    db.create_suggestion(process_id, text)
    return redirect(url_for('view_process_public', process_id=process_id))

@app.route("/api/approve", methods=["POST"])
def approve_change():
    # Admin only - validated by token in the form or URL (simplified here, in reality we'd check session or token)
    # Ideally passing admin_token to verify authority
    process_id = request.form.get("process_id")
    suggestion_id = request.form.get("suggestion_id")
    admin_token = request.form.get("admin_token")
    
    if not db.get_process_admin(process_id, admin_token):
        return "Unauthorized", 403

    suggestion = db.get_suggestion(suggestion_id)
    if not suggestion:
        return "Suggestion not found", 404
    # For MVP, let's assume we just implement the update logic here or in DB service
    # We need to updating the process description AND regenerate the diagram
    
    # 1. Update Process Description
    new_text = suggestion['suggested_text']
    
    # 2. Regenerate Diagram
    new_diagram = openai_svc.generate_diagram(new_text)
    
    if new_diagram:
        db.update_process(process_id, new_text, new_diagram)
        db.update_suggestion_status(suggestion_id, 'accepted')
    
    return redirect(url_for('view_process_admin', process_id=process_id, admin_token=admin_token))

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(debug=True)
