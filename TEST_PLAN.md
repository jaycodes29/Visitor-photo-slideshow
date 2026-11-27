# Test Plan

## Automated checks
- [ ] `pytest -q` completes successfully.
- [ ] `/api/health` returns `{"status":"ok"}`.

## Manual test cases
| # | Test | Expected result |
|---|---|---|
| 1 | Submit blank name | Error; no visitor created |
| 2 | Upload without consent | Error message; no photo saved |
| 3 | Upload no photos | Error message |
| 4 | Upload .txt file | Rejected |
| 5 | Upload image larger than 5 MB | Rejected |
| 6 | Upload 11 photos | Rejected |
| 7 | Upload 1 valid image with consent | Success message; photo appears on display |
| 8 | Upload another image using same browser | New image is added to slideshow |
| 9 | Open display on second device | Display can be viewed on same network |
| 10 | Upload several images quickly | Files have unique names and appear in display list |

## Automated test file
`test_app.py` checks health, missing consent and empty-name handling. Use manual tests for file upload and browser behavior.
