# GitHub Submission Guide

## Create a public repository
1. Sign in to GitHub.
2. Select **New repository**.
3. Name it `visitor-photo-slideshow`.
4. Choose **Public**.
5. Create the repository.

## Upload the project using Git (recommended)
Open terminal in the project folder and run:

```bash
git status
git remote add origin https://github.com/YOUR-USERNAME/visitor-photo-slideshow.git
git branch -M main
git push -u origin main
```

If `origin` already exists, inspect it with `git remote -v` rather than adding it again.

## Repository checklist before submitting
- Confirm repository is Public.
- README setup steps are correct.
- No passwords, API keys, or personal data are committed.
- Update AI_LOG with your actual prompts, AI mistakes, and your corrections.
- Run automated tests after installing requirements: `pip install -r requirements.txt`, then `pytest -q`.
- Complete the manual checklist in TEST_PLAN.md.
- Copy the public repository URL for submission.

**Important:** A public GitHub repository and deployment are not created automatically by this project ZIP. You must create/push the repository using your own GitHub account. Do not publish real visitor photos.
