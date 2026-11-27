# Demo Steps and Viva Preparation

## Live demo (about 3 minutes)
1. Run `python app.py` and open the visitor page.
2. Enter a visitor name, select 2–3 sample images, and tick the consent checkbox.
3. Upload and show the success message.
4. Open `/display` in another browser tab or display.
5. Explain that the slideshow advances every 8 seconds.
6. Upload another photo using the same browser. Explain that the visitor cookie identifies this browser and old photos remain in the collection.
7. Try uploading without consent or with a non-image extension and show the rejection.

## Viva questions with short answers

**1. What is the objective?**  
To let visitors submit photos and show submitted photos automatically on a TV or computer display.

**2. Which technologies are used?**  
HTML, CSS, JavaScript, Python Flask, and SQLite.

**3. Why Flask?**  
It is a lightweight Python framework and is easy to understand for a small project.

**4. How are returning visitors identified?**  
A random UUID is stored in an HTTP cookie. The server uses it to look up the visitor record.

**5. Why not identify people by name?**  
Different people may have the same name. A random ID avoids accidental merging.

**6. What happens if a visitor clears cookies?**  
The app treats them as a new visitor because the browser identifier is lost.

**7. Why ask for consent?**  
Photos are displayed publicly, so visitors must agree before uploading.

**8. What validation is done?**  
Name length, consent, file extension, file size, and upload count are checked on the server.

**9. How does the display get new uploads?**  
It polls the photos API every five seconds and updates its list if it changes.

**10. How long does each image show?**  
Eight seconds, configured by `SLIDE_SECONDS` in `app.py`.

**11. Where are photos stored?**  
Image files are in `uploads/`; photo and visitor metadata is stored in SQLite.

**12. Is it production-ready?**  
No. It is a classroom demo. Production would need moderation, authentication, secure image-signature checks, retention/deletion controls, HTTPS, rate limiting and secure storage.

**13. How do you avoid filename conflicts?**  
Each saved file gets a randomly generated UUID filename.

**14. What if many people upload simultaneously?**  
SQLite records metadata and unique filenames prevent overwriting. This demo is designed for small event traffic, not high-scale use.
