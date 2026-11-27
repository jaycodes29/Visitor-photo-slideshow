const area = document.getElementById("slideArea");
let slides = [], current = 0, lastSignature = "";
async function refresh() {
  try {
    const response = await fetch("/api/photos");
    const latest = await response.json();
    const signature = latest.map(p => p.id).join(",");
    if (signature !== lastSignature) {
      slides = latest; lastSignature = signature;
      if (current >= slides.length) current = 0;
      render();
    }
  } catch (_) { /* retry on next refresh */ }
}
function render() {
  if (!slides.length) {
    area.innerHTML = '<div class="empty">Visitor photos will appear here.<br><small>Waiting for uploads…</small></div>';
    return;
  }
  const photo = slides[current % slides.length];
  area.innerHTML = "";
  const img = document.createElement("img");
  img.className = "slide"; img.src = photo.url; img.alt = "Photo submitted by " + photo.name;
  const caption = document.createElement("div");
  caption.className = "caption"; caption.textContent = photo.name;
  area.append(img, caption);
}
refresh();
setInterval(refresh, 5000);
setInterval(() => { if (slides.length) { current = (current + 1) % slides.length; render(); } }, window.SLIDE_SECONDS * 1000);
