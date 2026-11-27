# Assumptions

1. **Identity:** The app uses a random browser cookie UUID, not name matching. Names are not unique and matching by name could mix different visitors' photos. Same browser/device is recognized; cleared cookies or another device are not.
2. **Duration:** Each slide is displayed for 8 seconds. This is a configurable constant in `app.py`.
3. **Accepted image types:** JPG/JPEG, PNG, WEBP. GIF, SVG, videos, and other files are not accepted.
4. **Limits:** Maximum 10 photos per upload and 5 MB per image. These values balance demo convenience with basic resource protection.
5. **Consent:** Visitor must tick a consent checkbox. Consent text says photos may be shown publicly. For real use, a moderator and removal process are required.
6. **Display order:** Photos are shown in upload/database order, oldest first. New uploads are added to the end.
7. **Several simultaneous uploads:** Flask handles each request; SQLite stores metadata; UUID filenames avoid file-name collisions. The display polls for updates every 5 seconds. Very large simultaneous traffic is outside this demo's scope.
8. **Storage:** Files and SQLite database are stored locally. No cloud storage is assumed.
9. **Public display:** Anyone able to access `/display` can view uploaded photos. This is intended only for a controlled classroom/demo network.
10. **Returning visitor:** Cookie is issued after a successful upload. If the browser cookie is lost, the visitor is treated as new.
11. **No authentication:** The demo assumes a trusted event network; this is not suitable for unrestricted public internet deployment.
12. **Upload validation:** File extension and size are checked. This is basic validation; production systems should also inspect actual file signatures and re-encode images.
