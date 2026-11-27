# Visitor Photo Slideshow

A beginner-friendly Flask + SQLite web app. Visitors enter a name, upload photos, and explicitly consent to public display. A display page cycles through every accepted photo, including photos uploaded by returning visitors.

## Tech stack
- HTML, CSS, JavaScript (browser interface and slideshow)
- Python Flask (server/API)
- SQLite (visitor and photo metadata)
- Local `uploads/` directory (photo files)

## Requirements
Python 3.9+ recommended.

## Setup and run
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000` to upload. Open `http://127.0.0.1:5000/display` on the TV/computer display.

For demo use, connect both devices to the same network and use the host computer's LAN IP instead of `127.0.0.1`. Configure firewall access only for the demo network.

## Behavior
- Visitor identity: a random UUID cookie is issued after first successful upload. Returning visitors on the same browser/device are associated with the same visitor record. Their new photos join the existing collection. Cookie deletion or a different device means the app cannot recognize them.
- Display: refreshes its photo list every five seconds; cycles every eight seconds.
- Uploads: up to 10 images per request, 5 MB each; JPG/JPEG, PNG and WEBP extensions accepted.
- Consent: required checkbox before upload. The display is public on the app network, so do not upload photos without permission.
- Concurrency: SQLite records each upload; unique filenames prevent overwriting. Display polls and will pick up new uploads.
- Validation: server validates name, consent, count, extension, and file size. Client also checks count/size for convenience.

## Privacy / limitations
This classroom demo does not include admin moderation, deletion UI, authentication, image-content inspection, or production-grade file scanning. Uploads remain on the server until manually removed. Use only consenting participants' photos. For real deployment, add moderator approval, retention/deletion, HTTPS, stronger content validation, rate limits, and protected display access.

## Tests
Run:
```bash
pytest -q
```
A manual demo checklist is in `TEST_PLAN.md`.
