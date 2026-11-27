# AI Log

This log summarizes AI-assisted work for the assignment. Before submission, add your own prompt history and record changes you personally made and verified.

1. **Prompt:** "Please build both assignments using beginner-friendly HTML, CSS, JavaScript and Python. Include complete source code and all required repository files." **AI output:** Drafted the visitor slideshow project structure and core application.
2. **Prompt:** "Mujhe full assignment kar ke do." **AI output:** Reviewed the assignment requirements and prepared a full project package plus setup and submission guidance.
3. **Design decision:** Use Flask for a small Python backend. **Reason:** It has a simple routing/API structure that a beginner can explain.
4. **Design decision:** Use SQLite for visitor/photo metadata and local folder storage for image files. **Reason:** Avoid requiring a separate database or cloud service for the classroom demo.
5. **Potential issue reviewed:** Identifying visitors by name could merge people with the same name. **Correction:** Use a random UUID cookie and document that clearing cookies or changing devices creates a new visitor identity.
6. **Potential issue reviewed:** Browser-side checks can be bypassed. **Correction:** Validate consent, name, number of files, extension and file size on the server too.
7. **Design decision:** The display polls the photo API. **Reason:** New photos can appear without manually refreshing the TV display.
8. **Design decision:** Use unique random filenames. **Reason:** Different uploads with the same original filename should not overwrite one another.

**Verification note:** Source syntax was checked with Python compileall. Flask was not installed in the environment at the time of package preparation, so the automated Flask tests could not be executed. The manual test checklist is provided in TEST_PLAN.md.
