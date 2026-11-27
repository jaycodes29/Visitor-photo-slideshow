import os, sqlite3, uuid
from pathlib import Path
from flask import Flask, request, jsonify, render_template, send_from_directory, make_response
from werkzeug.utils import secure_filename

ROOT = Path(__file__).resolve().parent
UPLOAD_DIR = ROOT / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)
DB_PATH = ROOT / "visitors.db"
ALLOWED = {"jpg", "jpeg", "png", "webp"}
MAX_BYTES = 5 * 1024 * 1024
SLIDE_SECONDS = 8

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = MAX_BYTES + 256 * 1024

def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS visitors (
            id TEXT PRIMARY KEY, name TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")
        conn.execute("""CREATE TABLE IF NOT EXISTS photos (
            id INTEGER PRIMARY KEY AUTOINCREMENT, visitor_id TEXT NOT NULL,
            filename TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(visitor_id) REFERENCES visitors(id)
        )""")

def visitor_id_from_request():
    return request.cookies.get("visitor_id")

def get_or_create_visitor(name):
    visitor_id = visitor_id_from_request()
    with db() as conn:
        if visitor_id:
            existing = conn.execute("SELECT id FROM visitors WHERE id=?", (visitor_id,)).fetchone()
            if existing:
                conn.execute("UPDATE visitors SET name=? WHERE id=?", (name, visitor_id))
                return visitor_id
        visitor_id = str(uuid.uuid4())
        conn.execute("INSERT INTO visitors(id,name) VALUES(?,?)", (visitor_id, name))
    return visitor_id

def valid_file(file):
    if not file or not file.filename:
        return False, "Please choose a photo."
    ext = file.filename.rsplit(".", 1)[-1].lower() if "." in file.filename else ""
    if ext not in ALLOWED:
        return False, "Only JPG, JPEG, PNG, and WEBP images are allowed."
    # Read one byte beyond limit to detect oversized files.
    file.stream.seek(0, 2)
    size = file.stream.tell()
    file.stream.seek(0)
    if size > MAX_BYTES:
        return False, "Each photo must be 5 MB or smaller."
    return True, ""

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/display")
def display():
    return render_template("display.html", seconds=SLIDE_SECONDS)

@app.route("/api/upload", methods=["POST"])
def upload():
    name = (request.form.get("name") or "").strip()
    consent = request.form.get("consent") == "yes"
    photos = request.files.getlist("photos")
    if not name or len(name) > 80:
        return jsonify(error="Enter a name between 1 and 80 characters."), 400
    if not consent:
        return jsonify(error="Consent is required before photos can be displayed."), 400
    if not photos or all(not p.filename for p in photos):
        return jsonify(error="Select at least one photo."), 400
    if len(photos) > 10:
        return jsonify(error="Upload up to 10 photos at a time."), 400
    for photo in photos:
        ok, message = valid_file(photo)
        if not ok:
            return jsonify(error=message), 400

    visitor_id = get_or_create_visitor(name)
    saved = []
    with db() as conn:
        for photo in photos:
            safe_name = secure_filename(photo.filename)
            ext = safe_name.rsplit(".", 1)[-1].lower()
            filename = f"{uuid.uuid4().hex}.{ext}"
            photo.save(UPLOAD_DIR / filename)
            conn.execute("INSERT INTO photos(visitor_id,filename) VALUES(?,?)",
                        (visitor_id, filename))
            saved.append(filename)
    response = make_response(jsonify(message=f"Uploaded {len(saved)} photo(s).", count=len(saved)))
    response.set_cookie("visitor_id", visitor_id, httponly=True, samesite="Lax")
    return response

@app.route("/api/photos")
def photos():
    with db() as conn:
        rows = conn.execute("""SELECT photos.id, photos.filename, visitors.name
            FROM photos JOIN visitors ON photos.visitor_id=visitors.id
            ORDER BY photos.id ASC""").fetchall()
    return jsonify([{"id": r["id"], "url": f"/uploads/{r['filename']}", "name": r["name"]}
                   for r in rows])

@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(UPLOAD_DIR, filename)

@app.route("/api/health")
def health():
    return jsonify(status="ok")

init_db()
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
