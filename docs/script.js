// Live theme switcher
const buttons = document.querySelectorAll("[data-set-theme]");
buttons.forEach((btn) => {
  btn.addEventListener("click", () => {
    const theme = btn.dataset.setTheme;
    document.documentElement.dataset.theme = theme;
    buttons.forEach((b) => b.classList.toggle("active", b === btn));
    try { localStorage.setItem("cachymac-site-theme", theme); } catch (_) {}
  });
});

try {
  const saved = localStorage.getItem("cachymac-site-theme");
  if (saved) {
    document.documentElement.dataset.theme = saved;
    buttons.forEach((b) => b.classList.toggle("active", b.dataset.setTheme === saved));
  }
} catch (_) {}

// Live clock inside the mockup top bar
function updateClock() {
  const el = document.getElementById("mock-clock");
  if (!el) return;
  const now = new Date();
  el.textContent = now.toLocaleTimeString("it-IT", { hour: "2-digit", minute: "2-digit" });
}
updateClock();
setInterval(updateClock, 15000);

// Copy buttons for merge commands
document.querySelectorAll("[data-copy]").forEach((btn) => {
  btn.addEventListener("click", async () => {
    const text = btn.dataset.copy;
    try {
      await navigator.clipboard.writeText(text);
      const prev = btn.textContent;
      btn.textContent = "Copiato!";
      setTimeout(() => { btn.textContent = prev; }, 1600);
    } catch (_) {}
  });
});
