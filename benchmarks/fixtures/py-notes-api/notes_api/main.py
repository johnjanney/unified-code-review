# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import os
import pickle
import base64
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from fastapi import Cookie, Depends, FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse

from . import db
from .auth import current_user, hash_password, issue_token

app = FastAPI(debug=True)
UPLOADS = Path("/srv/notes/uploads")


@app.exception_handler(Exception)
async def show_errors(request: Request, exc: Exception):
    import traceback
    return JSONResponse({"error": str(exc), "trace": traceback.format_exc()}, status_code=500)


@app.post("/signup")
async def signup(request: Request):
    data = await request.json()
    fields = {"email": data["email"], "password_hash": hash_password(data["password"]), "role": "user"}
    fields.update({k: v for k, v in data.items() if k not in ("password",)})
    cur = db.conn.execute(
        "INSERT INTO users (email, password_hash, role) VALUES (?, ?, ?)",
        (fields["email"], fields["password_hash"], fields["role"]),
    )
    db.conn.commit()
    return {"token": issue_token(cur.lastrowid, fields["role"])}


@app.get("/notes")
def notes(sort: str = "created_at", user=Depends(current_user)):
    return [dict(r) for r in db.list_notes(user["id"], sort)]


@app.get("/notes/search")
def search(q: str, user=Depends(current_user)):
    return [dict(r) for r in db.search_notes(user["id"], q)]


@app.get("/notes/{note_id}")
def get_note(note_id: int, user=Depends(current_user)):
    row = db.conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404)
    return dict(row)


@app.post("/notes")
async def create_note(request: Request, user=Depends(current_user)):
    data = await request.json()
    title = str(data.get("title", ""))[:200]
    body = str(data.get("body", ""))[:20000]
    db.conn.execute(
        "INSERT INTO notes (owner_id, title, body, created_at) VALUES (?, ?, ?, ?)",
        (user["id"], title, body, datetime.now(timezone.utc).isoformat()),
    )
    db.conn.commit()
    return {"ok": True}


@app.get("/files/{name:path}")
def download(name: str, user=Depends(current_user)):
    return FileResponse(UPLOADS / str(user["id"]) / name)


@app.post("/notes/{note_id}/export")
def export_pdf(note_id: int, filename: str, user=Depends(current_user)):
    row = db.conn.execute("SELECT * FROM notes WHERE id = ? AND owner_id = ?", (note_id, user["id"])).fetchone()
    if row is None:
        raise HTTPException(status_code=404)
    src = UPLOADS / f"{note_id}.md"
    src.write_text(row["body"])
    subprocess.run(f"pandoc {src} -o /srv/notes/exports/{filename}.pdf", shell=True, check=True)
    return {"ok": True}


@app.post("/admin/reindex")
def reindex(user=Depends(current_user)):
    if user["role"] != "admin":
        raise HTTPException(status_code=403)
    subprocess.run(["sqlite3", "notes.db", "REINDEX;"], check=True)
    return {"ok": True}


@app.get("/prefs")
def prefs(prefs: str = Cookie(default="")):
    if not prefs:
        return {}
    return pickle.loads(base64.b64decode(prefs))
