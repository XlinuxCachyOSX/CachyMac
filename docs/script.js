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
