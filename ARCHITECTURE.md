# Architecture

## Stack decisions
- **Flask:** lightweight Python web server; approachable for an MCA beginner.
- **SQLite:** simple local database with no separate database server.
- **HTML/CSS/JS:** upload form and display slideshow work in a browser, including a TV browser.
- **Local file storage:** easy to understand for a classroom demo; not scalable or backed up.

## Data model
```text
Visitor
  id (UUID, primary key)
  name
  created_at

Photo
  id (integer, primary key)
  visitor_id (foreign key -> Visitor.id)
  filename
  created_at
```

## Flow diagram
```mermaid
flowchart TD
 A[Visitor form] --> B[Consent and file validation]
 B -->|Valid| C[Flask upload API]
 C --> D[(SQLite visitor/photo records)]
 C --> E[Local uploads folder]
 F[Display browser] --> G[Poll photo API every 5 seconds]
 G --> D
 G --> H[Cycle photos every 8 seconds]
 E --> H
```

## Sequence
1. Visitor submits name, photos and consent.
2. Server validates inputs, finds visitor via cookie or creates UUID.
3. Files are stored under random safe filenames; metadata is saved in SQLite.
4. Display page polls `/api/photos` and updates its list.
5. Slideshow shows one photo for eight seconds, then moves to the next.
