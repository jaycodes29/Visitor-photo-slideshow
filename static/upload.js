const form = document.getElementById("uploadForm");
const message = document.getElementById("message");
form.addEventListener("submit", async (event) => {
  event.preventDefault();
  message.textContent = "Uploading…";
  const files = document.getElementById("photos").files;
  if (files.length > 10) { message.textContent = "Please select no more than 10 photos."; return; }
  for (const file of files) {
    if (file.size > 5 * 1024 * 1024) { message.textContent = `${file.name} is over 5 MB.`; return; }
  }
  if (!document.getElementById("consent").checked) {
    message.textContent = "Please confirm consent first."; return;
  }
  const data = new FormData(form);
  data.set("consent", "yes");
  try {
    const response = await fetch("/api/upload", {method:"POST", body:data});
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Upload failed.");
    message.textContent = result.message + " The display will update shortly.";
    form.reset();
  } catch (err) { message.textContent = err.message; }
});
