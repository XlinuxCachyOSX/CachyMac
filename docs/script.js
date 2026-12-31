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

// Interactive mockup tabs + live blur/opacity controls
const tabCopy = {
  temi: "Cambia tra 23 temi live, icone WhiteSur (27 varianti), tinting della Dock e Launchpad coordinato senza riavviare.",
  vetro: "Regola blur KWin, trasparenze Kvantum e raggio degli angoli arrotondati in tempo reale.",
  dock: "Dock flottante con zoom fluido, Launchpad dinamico e protezione automatica dei 3 bottoni colorati.",
  anim: "Animazioni fluide 60/144Hz: magic lamp, scale, slide Spaces, overview con sfondo sfocato e hot corners.",
};
const mockTabs = document.querySelectorAll("[data-mock-tab]");
const mockPanel = document.getElementById("mock-panel-text");
mockTabs.forEach((tab) => {
  tab.addEventListener("click", () => {
    mockTabs.forEach((t) => t.classList.toggle("active", t === tab));
    if (mockPanel) mockPanel.textContent = tabCopy[tab.dataset.mockTab] || "";
  });
});

const blurSlider = document.getElementById("blur-slider");
const opacSlider = document.getElementById("opac-slider");
const blurVal = document.getElementById("blur-val");
const opacVal = document.getElementById("opac-val");
if (blurSlider) {
  blurSlider.addEventListener("input", () => {
    document.documentElement.style.setProperty("--mock-blur", blurSlider.value + "px");
    if (blurVal) blurVal.textContent = blurSlider.value + "px";
  });
}
if (opacSlider) {
  opacSlider.addEventListener("input", () => {
    document.documentElement.style.setProperty("--mock-opac", (opacSlider.value / 100).toFixed(2));
    if (opacVal) opacVal.textContent = opacSlider.value + "%";
  });
}

// Live clock inside mockup top bar
function updateClock() {
  const el = document.getElementById("mock-clock");
  if (!el) return;
  el.textContent = new Date().toLocaleTimeString("it-IT", { hour: "2-digit", minute: "2-digit" });
}
updateClock();
setInterval(updateClock, 15000);

// Copy buttons
document.querySelectorAll("[data-copy]").forEach((btn) => {
  btn.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(btn.dataset.copy);
      const prev = btn.textContent;
      btn.textContent = "✓";
      setTimeout(() => { btn.textContent = prev; }, 1400);
    } catch (_) {}
  });
});

// Mouse glow tracking on cards
document.querySelectorAll(".glow-card").forEach((card) => {
  card.addEventListener("mousemove", (e) => {
    const r = card.getBoundingClientRect();
    card.style.setProperty("--mx", `${e.clientX - r.left}px`);
    card.style.setProperty("--my", `${e.clientY - r.top}px`);
  });
});

// Scroll reveal
const io = new IntersectionObserver((entries) => {
  entries.forEach((en) => {
    if (en.isIntersecting) {
      en.target.classList.add("visible");
      io.unobserve(en.target);
    }
  });
}, { threshold: 0.12 });
document.querySelectorAll(".reveal").forEach((el) => io.observe(el));

// IT / EN switcher
const I18N = {
  en: {
    nav_features: "Features", nav_themes: "Themes", nav_compare: "Compare", nav_download: "Download", nav_donate: "Donate",
    hero_title: 'Arch speed.<br><span class="grad-text">Liquid Glass elegance.</span>',
    hero_lead: "A bootable and installable Linux distribution based on CachyOS and KDE Plasma: 23 live themes, frosted glass transparency, animated dock, and blazing out-of-the-box performance.",
    cta_download: "Download v26.5 Free", cta_github: "View on GitHub",
    stat_themes: "Live themes", stat_icons: "Icon variants", stat_walls: "4K wallpapers", stat_license: "Free & Open",
    themes_title: "Try the colors live", themes_desc: "Pick a palette below: the entire website and desktop preview update instantly, just like CachyMac Settings.",
    feat_title: "Built to look stunning and run fast", feat_desc: "Zero bloat, zero tedious manual tweaking: boot from USB or install to disk.",
    f1_t: "Live Themes", f1_d: "Curated palettes with dynamic Kvantum translucency, 27 WhiteSur icon variants, Dock tinting, and matching Launchpad.",
    f2_t: "Liquid Glass", f2_d: "Rounded top bar that never covers window buttons, deep blur, and rounded corners on KWin.",
    f3_t: "CachyMac Settings", f3_d: "Minimal dedicated app to manage themes, mouse, 4K wallpapers, dock, animations, hot corners, and notifications.",
    f4_t: "Wallpapers & Fonts", f4_d: "12 built-in 4K wallpapers, crisp Inter & JetBrains Mono typography, and translucent Konsole terminal.",
    f5_t: "CachyOS Base", f5_d: "All the responsiveness of the optimized CachyOS kernel and Arch Linux ecosystem with UEFI & BIOS support.",
    f6_t: "100% Free & Open", f6_d: "Free for everyone, open-source on GitHub under GPL-3.0, zero tracking.",
    cmp_title: "Why choose CachyMac?", cmp_desc: "Everything ready on first boot, without spending hours editing config files.",
    cmp_feat: "Feature", c1: "Live themes + translucency", c2: "GUI settings app", c3: "Rounded bar + button guard", c4: "Animated tinted dock", c5: "4K wallpapers & fonts",
    dl_title: "Download and boot in minutes", dl_desc: "The ISO is split into 2 parts (part0 and part1, ~1.2 GB each) for GitHub Releases. Download them with SHA256SUMS.txt and merge:",
    dl_note: "Then flash the ISO to a USB drive with Ventoy, balenaEtcher, or Rufus.",
    dl_btn: "Open Release v26.5", dl_all: "All releases",
    q1: "Can I try it without installing?", q2: "Does dual-boot work?", q3: "Is it really free?", q4: "Do themes and top bar persist after reboot?",
    a1: "Yes! The ISO boots in Live mode straight from a USB drive without touching your current OS.",
    a2: "Yes, full UEFI and BIOS support, compatible with rEFInd, systemd-boot, and GRUB.",
    a3: "Yes, 100% free and open-source (GPL-3.0). Voluntary donations via PayPal help support development.",
    a4: "Yes: v26.5 includes cachymac-ensure-theme.sh to keep colored window buttons and top bar spacing locked on every login.",
    sup_title: "Enjoying CachyMac?", sup_desc: "It's completely free and open-source. If you'd like to support development and future releases, you can donate via PayPal.",
  },
};

const origIT = {};
document.querySelectorAll("[data-i18n]").forEach((el) => { origIT[el.dataset.i18n] = el.innerHTML; });
let lang = "it";
const langBtn = document.getElementById("lang-toggle");
if (langBtn) {
  langBtn.addEventListener("click", () => {
    lang = lang === "it" ? "en" : "it";
    langBtn.textContent = lang === "it" ? "EN" : "IT";
    document.documentElement.lang = lang;
    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const k = el.dataset.i18n;
      el.innerHTML = lang === "en" ? (I18N.en[k] || origIT[k]) : origIT[k];
    });
  });
}

// =========================================================================
// Interactive Mini-OS Desktop (Drag, Traffic Lights, Dock & Mini-Konsole)
// =========================================================================
function makeDraggable(win, handle) {
  if (!win || !handle) return;
  let dragging = false, startX = 0, startY = 0, ox = 0, oy = 0;
  handle.addEventListener("pointerdown", (e) => {
    if (e.target.closest("button") || win.classList.contains("maximized")) return;
    dragging = true;
    startX = e.clientX - ox;
    startY = e.clientY - oy;
    handle.setPointerCapture(e.pointerId);
    win.style.transition = "none";
  });
  handle.addEventListener("pointermove", (e) => {
    if (!dragging) return;
    ox = Math.max(-180, Math.min(180, e.clientX - startX));
    oy = Math.max(-70, Math.min(70, e.clientY - startY));
    win.style.transform = `translate(${ox}px, ${oy}px)`;
  });
  const end = () => {
    if (!dragging) return;
    dragging = false;
    win.style.transition = "";
  };
  handle.addEventListener("pointerup", end);
  handle.addEventListener("pointercancel", end);
}

const mockWin = document.getElementById("mock-window");
const mockTerm = document.getElementById("mock-terminal");
makeDraggable(mockWin, document.getElementById("mock-win-bar"));
makeDraggable(mockTerm, document.getElementById("mock-term-bar"));

function showOnly(target) {
  [mockWin, mockTerm].forEach((w) => {
    if (!w) return;
    if (w === target) {
      w.classList.remove("hidden", "minimized");
    } else {
      w.classList.add("hidden");
    }
  });
}

function wireControls(win, minId, maxId, clsId) {
  const bMin = document.getElementById(minId);
  const bMax = document.getElementById(maxId);
  const bCls = document.getElementById(clsId);
  if (bMin) bMin.addEventListener("click", () => { win.classList.remove("maximized"); win.classList.add("minimized"); });
  if (bMax) bMax.addEventListener("click", () => { win.classList.remove("minimized"); win.classList.toggle("maximized"); });
  if (bCls) bCls.addEventListener("click", () => { win.classList.remove("maximized", "minimized"); win.classList.add("hidden"); });
}
if (mockWin) wireControls(mockWin, "win-min", "win-max", "win-cls");
if (mockTerm) wireControls(mockTerm, "term-min", "term-max", "term-cls");

const dockSettings = document.getElementById("dock-settings");
const dockKonsole = document.getElementById("dock-konsole");
const dockTheme = document.getElementById("dock-theme");
const termIn = document.getElementById("mini-term-in");
const termOut = document.getElementById("mini-term-out");
const termForm = document.getElementById("mini-term-form");

if (dockSettings) dockSettings.addEventListener("click", () => showOnly(mockWin));
if (dockKonsole) dockKonsole.addEventListener("click", () => { showOnly(mockTerm); if (termIn) setTimeout(() => termIn.focus(), 60); });

const themeOrder = ["ocean", "violet", "emerald", "sunset", "rose", "graphite"];
if (dockTheme) {
  dockTheme.addEventListener("click", () => {
    const cur = document.documentElement.dataset.theme || "ocean";
    const next = themeOrder[(themeOrder.indexOf(cur) + 1) % themeOrder.length];
    document.documentElement.dataset.theme = next;
    document.querySelectorAll("[data-set-theme]").forEach((b) => b.classList.toggle("active", b.dataset.setTheme === next));
    try { localStorage.setItem("cachymac-site-theme", next); } catch (_) {}
  });
}

// Mini-Konsole commands
if (termForm && termIn && termOut) {
  const pushLine = (html) => {
    const div = document.createElement("div");
    div.innerHTML = html;
    termOut.appendChild(div);
    termOut.scrollTop = termOut.scrollHeight;
  };
  termForm.addEventListener("submit", (e) => {
    e.preventDefault();
    const raw = termIn.value.trim();
    if (!raw) return;
    pushLine(`<span class="t-accent">❯</span> ${raw.replace(/</g, "&lt;")}`);
    termIn.value = "";
    const parts = raw.toLowerCase().split(/\s+/);
    const cmd = parts[0];
    if (cmd === "help") {
      pushLine("Comandi: <strong>fastfetch</strong>, <strong>theme &lt;ocean|violet|emerald|sunset|rose|graphite&gt;</strong>, <strong>about</strong>, <strong>date</strong>, <strong>clear</strong>");
    } else if (cmd === "clear") {
      termOut.innerHTML = "";
    } else if (cmd === "date") {
      pushLine(new Date().toLocaleString("it-IT"));
    } else if (cmd === "about") {
      pushLine("CachyMac 26.5 (Liquid Glass) — CachyOS/Arch Linux + KDE Plasma 6.8.4 · GPL-3.0");
    } else if (cmd === "theme") {
      const th = parts[1];
      if (themeOrder.includes(th)) {
        document.documentElement.dataset.theme = th;
        document.querySelectorAll("[data-set-theme]").forEach((b) => b.classList.toggle("active", b.dataset.setTheme === th));
        pushLine(`Tema impostato su <strong>${th}</strong>.`);
      } else {
        pushLine("Temi disponibili: " + themeOrder.join(", "));
      }
    } else if (cmd === "fastfetch") {
      pushLine(
        `<span class="t-key">OS</span>       CachyMac 26.5 (Liquid Glass)\n` +
        `<span class="t-key">Kernel</span>   Darwin 25.2.0 (XNU)\n` +
        `<span class="t-key">Shell</span>    fish 4.9.3\n` +
        `<span class="t-key">DE</span>       Aqua (Plasma 6.8.4)\n` +
        `<span class="t-key">WM</span>       Quartz Compositor (KWin)\n` +
        `<span class="t-key">Theme</span>    WhiteSurLiquidDark [Qt]`
      );
    } else {
      pushLine(`Comando non trovato: ${cmd}. Scrivi <strong>help</strong>.`);
    }
  });
}

// =========================================================================
// Fullscreen Desktop Simulator toggle
// =========================================================================
const mockRoot = document.querySelector(".mockup");
const mockFsBtn = document.getElementById("mock-fs-btn");
if (mockRoot && mockFsBtn) {
  mockFsBtn.addEventListener("click", () => {
    const active = mockRoot.classList.toggle("fs-active");
    mockFsBtn.textContent = active ? "✕ Esci" : "⛶ Fullscreen";
    document.body.style.overflow = active ? "hidden" : "";
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && mockRoot.classList.contains("fs-active")) {
      mockRoot.classList.remove("fs-active");
      mockFsBtn.textContent = "⛶ Fullscreen";
      document.body.style.overflow = "";
    }
  });
}

// =========================================================================
// Interactive Particle Field (reacts to mouse & click + active theme color)
// =========================================================================
(function initParticles() {
  const canvas = document.getElementById("fx-canvas");
  if (!canvas || !canvas.getContext) return;
  const ctx = canvas.getContext("2d");
  let w = 0, h = 0, dpr = Math.min(window.devicePixelRatio || 1, 2);
  const mouse = { x: -9999, y: -9999 };
  const count = window.innerWidth < 700 ? 34 : 64;
  const pts = [];

  function resize() {
    w = window.innerWidth;
    h = window.innerHeight;
    canvas.width = Math.floor(w * dpr);
    canvas.height = Math.floor(h * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  resize();
  window.addEventListener("resize", resize);

  for (let i = 0; i < count; i++) {
    pts.push({
      x: Math.random() * w,
      y: Math.random() * h,
      vx: (Math.random() - 0.5) * 0.45,
      vy: (Math.random() - 0.5) * 0.45,
      r: 1.4 + Math.random() * 1.8,
    });
  }

  window.addEventListener("pointermove", (e) => { mouse.x = e.clientX; mouse.y = e.clientY; }, { passive: true });
  window.addEventListener("pointerleave", () => { mouse.x = -9999; mouse.y = -9999; });
  window.addEventListener("click", (e) => {
    pts.forEach((p) => {
      const dx = p.x - e.clientX, dy = p.y - e.clientY;
      const dist = Math.hypot(dx, dy);
      if (dist < 180 && dist > 1) {
        const push = (1 - dist / 180) * 3.5;
        p.vx += (dx / dist) * push;
        p.vy += (dy / dist) * push;
      }
    });
  });

  function step() {
    ctx.clearRect(0, 0, w, h);
    const accent = getComputedStyle(document.documentElement).getPropertyValue("--accent").trim() || "#38bdf8";
    for (let i = 0; i < pts.length; i++) {
      const p = pts[i];
      p.x += p.vx; p.y += p.vy;
      p.vx *= 0.99; p.vy *= 0.99;
      if (Math.abs(p.vx) < 0.08) p.vx += (Math.random() - 0.5) * 0.12;
      if (Math.abs(p.vy) < 0.08) p.vy += (Math.random() - 0.5) * 0.12;
      if (p.x < 0 || p.x > w) p.vx *= -1;
      if (p.y < 0 || p.y > h) p.vy *= -1;

      const md = Math.hypot(p.x - mouse.x, p.y - mouse.y);
      if (md < 170) {
        ctx.strokeStyle = accent;
        ctx.globalAlpha = (1 - md / 170) * 0.35;
        ctx.lineWidth = 1;
        ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(mouse.x, mouse.y); ctx.stroke();
      }
      for (let j = i + 1; j < pts.length; j++) {
        const q = pts[j];
        const d = Math.hypot(p.x - q.x, p.y - q.y);
        if (d < 120) {
          ctx.strokeStyle = accent;
          ctx.globalAlpha = (1 - d / 120) * 0.16;
          ctx.lineWidth = 0.8;
          ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(q.x, q.y); ctx.stroke();
        }
      }
      ctx.globalAlpha = 0.65;
      ctx.fillStyle = accent;
      ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2); ctx.fill();
    }
    ctx.globalAlpha = 1;
    requestAnimationFrame(step);
  }
  requestAnimationFrame(step);
})();

// =========================================================================
// Smooth Blurred Toast Notifications
// =========================================================================
function toast(msg) {
  const host = document.getElementById("toasts");
  if (!host) return;
  const el = document.createElement("div");
  el.className = "toast";
  el.textContent = msg;
  host.appendChild(el);
  setTimeout(() => {
    el.classList.add("out");
    setTimeout(() => el.remove(), 260);
  }, 2200);
}

// =========================================================================
// Scroll Progress Beam
// =========================================================================
const scrollBar = document.getElementById("scroll-bar");
if (scrollBar) {
  window.addEventListener("scroll", () => {
    const h = document.documentElement.scrollHeight - window.innerHeight;
    scrollBar.style.width = h > 0 ? `${(window.scrollY / h) * 100}%` : "0%";
  }, { passive: true });
}

// =========================================================================
// Mockup Wallpaper Switcher
// =========================================================================
document.querySelectorAll("[data-wall]").forEach((btn) => {
  if (btn.classList.contains("mockup")) return;
  btn.addEventListener("click", () => {
    const wall = btn.dataset.wall;
    if (mockRoot) mockRoot.dataset.wall = wall;
    document.querySelectorAll(".wall-dot").forEach((b) => b.classList.toggle("active", b === btn));
    toast(`Sfondo desktop: ${wall}`);
  });
});

// =========================================================================
// Subtle 3D Glass Tilt on Feature Cards
// =========================================================================
document.querySelectorAll(".glow-card").forEach((card) => {
  card.addEventListener("mousemove", (e) => {
    const r = card.getBoundingClientRect();
    const rx = ((e.clientY - r.top) / r.height - 0.5) * -7;
    const ry = ((e.clientX - r.left) / r.width - 0.5) * 7;
    card.style.transform = `perspective(700px) rotateX(${rx.toFixed(2)}deg) rotateY(${ry.toFixed(2)}deg) translateY(-4px)`;
  });
  card.addEventListener("mouseleave", () => { card.style.transform = ""; });
});

// =========================================================================
// Interactive Spotlight Quick Launcher (Ctrl+K / Cmd+K)
// =========================================================================
const spot = document.getElementById("spotlight");
const spotIn = document.getElementById("spot-in");
const spotList = document.getElementById("spot-list");
const spotBtn = document.getElementById("spot-btn");

const SPOT_ACTIONS = [
  { label: "Apri Desktop Fullscreen", hint: "Simulatore", run: () => { if (mockFsBtn) mockFsBtn.click(); } },
  { label: "Apri Mini-Konsole", hint: "Terminale", run: () => { if (dockKonsole) dockKonsole.click(); } },
  { label: "Vai al Download v26.5", hint: "ISO", run: () => { location.hash = "#download"; } },
  { label: "Vai a Funzionalità", hint: "Sezione", run: () => { location.hash = "#features"; } },
  { label: "Vai a Confronto", hint: "Sezione", run: () => { location.hash = "#compare"; } },
  { label: "Vai a FAQ", hint: "Aiuto", run: () => { location.hash = "#faq"; } },
  { label: "Tema: Ocean", hint: "Colore", run: () => setSiteTheme("ocean") },
  { label: "Tema: Midnight", hint: "Colore", run: () => setSiteTheme("violet") },
  { label: "Tema: Emerald", hint: "Colore", run: () => setSiteTheme("emerald") },
  { label: "Tema: Sunset", hint: "Colore", run: () => setSiteTheme("sunset") },
  { label: "Tema: Rose", hint: "Colore", run: () => setSiteTheme("rose") },
  { label: "Tema: Graphite", hint: "Colore", run: () => setSiteTheme("graphite") },
  { label: "Cambia lingua IT / EN", hint: "Lingua", run: () => { if (langBtn) langBtn.click(); } },
  { label: "Supporta su PayPal", hint: "paypal.me/CachyMac", run: () => window.open("https://paypal.me/CachyMac", "_blank", "noopener") },
];

function setSiteTheme(name) {
  document.documentElement.dataset.theme = name;
  document.querySelectorAll("[data-set-theme]").forEach((b) => b.classList.toggle("active", b.dataset.setTheme === name));
  try { localStorage.setItem("cachymac-site-theme", name); } catch (_) {}
  toast(`Tema attivo: ${name}`);
}

function renderSpot(q = "") {
  if (!spotList) return;
  const f = q.trim().toLowerCase();
  const items = SPOT_ACTIONS.filter((a) => !f || a.label.toLowerCase().includes(f) || a.hint.toLowerCase().includes(f));
  spotList.innerHTML = "";
  items.forEach((a) => {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "spot-item";
    b.innerHTML = `<span>${a.label}</span><small>${a.hint}</small>`;
    b.addEventListener("click", () => { closeSpot(); a.run(); });
    spotList.appendChild(b);
  });
}

function openSpot() {
  if (!spot) return;
  spot.classList.remove("hidden");
  renderSpot("");
  if (spotIn) { spotIn.value = ""; setTimeout(() => spotIn.focus(), 40); }
}
function closeSpot() { if (spot) spot.classList.add("hidden"); }

if (spotBtn) spotBtn.addEventListener("click", openSpot);
if (spot) spot.addEventListener("click", (e) => { if (e.target === spot) closeSpot(); });
if (spotIn) spotIn.addEventListener("input", () => renderSpot(spotIn.value));
document.addEventListener("keydown", (e) => {
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
    e.preventDefault();
    spot && spot.classList.contains("hidden") ? openSpot() : closeSpot();
  } else if (e.key === "Escape") {
    closeSpot();
  }
});
