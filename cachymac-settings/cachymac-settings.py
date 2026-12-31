#!/usr/bin/env python3
"""
CachyMac Settings — Pannello completo nero minimal per CachyOS KDE Plasma 6.
"""
import json
import os
import re
import subprocess
import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QComboBox,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QSlider,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

HOME = os.path.expanduser("~")
KONSOLE_SCHEME = os.path.join(HOME, ".local/share/konsole/macOS-Dark.colorscheme")
KONSOLE_PROFILE = os.path.join(HOME, ".local/share/konsole/macOS-Dark.profile")
WALLPAPERS_DIR = os.path.join(HOME, ".local/share/wallpapers/macOS-4K")
STATE_FILE = os.path.join(HOME, ".config/cachymac-settings.json")


def load_state() -> dict:
    try:
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def save_state(data: dict):
    try:
        with open(STATE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
    except Exception:
        pass


def kread(filename, groups, key, default=""):
    if isinstance(groups, str):
        groups = [groups]
    cmd = ["kreadconfig6", "--file", filename]
    for g in groups:
        cmd.extend(["--group", g])
    cmd.extend(["--key", key])
    try:
        out = subprocess.check_output(cmd, text=True, stderr=subprocess.DEVNULL).strip()
        return out if out != "" else default
    except Exception:
        return default


def kwrite(filename, groups, key, value):
    if isinstance(groups, str):
        groups = [groups]
    cmd = ["kwriteconfig6", "--file", filename]
    for g in groups:
        cmd.extend(["--group", g])
    cmd.extend(["--key", key, str(value)])
    subprocess.run(cmd, check=False)


def kread_int(filename, groups, key, default):
    try:
        return int(round(float(kread(filename, groups, key, str(default)))))
    except Exception:
        return default


def kread_bool(filename, groups, key, default=False):
    val = kread(filename, groups, key, "true" if default else "false").lower()
    return val in ("true", "1", "yes")


def qdbus_env():
    env = os.environ.copy()
    uid = os.getuid()
    env.setdefault("XDG_RUNTIME_DIR", f"/run/user/{uid}")
    env.setdefault("DBUS_SESSION_BUS_ADDRESS", f"unix:path=/run/user/{uid}/bus")
    return env


def eval_plasma_js(js: str):
    subprocess.run(
        [
            "qdbus6",
            "org.kde.plasmashell",
            "/PlasmaShell",
            "org.kde.PlasmaShell.evaluateScript",
            js,
        ],
        env=qdbus_env(),
        check=False,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def read_konsole_opacity() -> float:
    try:
        with open(KONSOLE_SCHEME, "r", encoding="utf-8") as f:
            m = re.search(r"^Opacity=([0-9.]+)", f.read(), re.M)
            if m:
                return float(m.group(1))
    except Exception:
        pass
    return 0.72


def write_konsole_opacity(val: float):
    if not os.path.exists(KONSOLE_SCHEME):
        return
    with open(KONSOLE_SCHEME, "r", encoding="utf-8") as f:
        txt = f.read()
    txt = re.sub(r"^Opacity=.*", f"Opacity={val:.2f}", txt, flags=re.M)
    with open(KONSOLE_SCHEME, "w", encoding="utf-8") as f:
        f.write(txt)


STYLE_SHEET = """
QMainWindow, QWidget#root {
    background-color: #050505;
    color: #f5f5f7;
    font-family: "Inter", sans-serif;
}
QListWidget#sidebar {
    background-color: #0a0a0a;
    border: none;
    border-right: 1px solid #1c1c1e;
    padding: 14px 10px;
    outline: none;
    font-size: 13px;
}
QListWidget#sidebar::item {
    padding: 8px 12px;
    border-radius: 7px;
    color: #8e8e93;
    margin-bottom: 2px;
}
QListWidget#sidebar::item:selected {
    background-color: #1c1c1e;
    color: #ffffff;
    font-weight: 500;
}
QListWidget#sidebar::item:hover:!selected {
    background-color: #121214;
    color: #d1d1d6;
}
QScrollArea, QScrollArea > QWidget > QWidget {
    background: transparent;
    border: none;
}
QScrollBar:vertical {
    background: transparent;
    width: 6px;
}
QScrollBar::handle:vertical {
    background: #2c2c2e;
    border-radius: 3px;
    min-height: 24px;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0;
}
QFrame.card {
    background-color: #0d0d0f;
    border: 1px solid #1f1f22;
    border-radius: 10px;
}
QLabel.pageTitle {
    font-size: 18px;
    font-weight: 600;
    color: #ffffff;
    margin-bottom: 4px;
}
QLabel.sectionLabel {
    font-size: 11px;
    font-weight: 600;
    color: #636366;
    text-transform: uppercase;
    margin-top: 6px;
    margin-bottom: 2px;
}
QLabel.rowLabel {
    font-size: 13px;
    color: #d1d1d6;
}
QLabel.valueBadge {
    font-size: 12px;
    color: #8e8e93;
    font-weight: 500;
    min-width: 58px;
}
QSlider::groove:horizontal {
    height: 3px;
    background: #2c2c2e;
    border-radius: 2px;
}
QSlider::sub-page:horizontal {
    background: #ffffff;
    border-radius: 2px;
}
QSlider::handle:horizontal {
    width: 14px;
    height: 14px;
    margin: -6px 0;
    border-radius: 7px;
    background: #ffffff;
    border: 1px solid #000000;
}
QCheckBox {
    font-size: 13px;
    color: #d1d1d6;
    spacing: 10px;
}
QCheckBox::indicator {
    width: 15px;
    height: 15px;
    border-radius: 4px;
    border: 1px solid #3a3a3c;
    background: #141416;
}
QCheckBox::indicator:checked {
    background: #ffffff;
    border-color: #ffffff;
}
QComboBox {
    background-color: #141416;
    border: 1px solid #2c2c2e;
    border-radius: 7px;
    padding: 5px 10px;
    color: #f5f5f7;
    font-size: 13px;
    min-width: 170px;
}
QPushButton {
    background-color: #141416;
    border: 1px solid #2c2c2e;
    border-radius: 7px;
    padding: 7px 14px;
    color: #e5e5ea;
    font-size: 13px;
    font-weight: 500;
}
QPushButton:hover {
    background-color: #1f1f22;
}
QPushButton#primaryBtn {
    background-color: #ffffff;
    border: 1px solid #ffffff;
    color: #000000;
    font-weight: 600;
}
QPushButton#primaryBtn:hover {
    background-color: #e5e5ea;
}
"""


class SliderRow(QWidget):
    def __init__(self, label: str, min_v: int, max_v: int, val: int, fmt=lambda v: str(v)):
        super().__init__()
        self.fmt = fmt
        lay = QHBoxLayout(self)
        lay.setContentsMargins(0, 2, 0, 2)
        lbl = QLabel(label)
        lbl.setProperty("class", "rowLabel")
        lbl.setMinimumWidth(210)
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(min_v, max_v)
        self.slider.setValue(max(min_v, min(max_v, val)))
        self.badge = QLabel(self.fmt(self.slider.value()))
        self.badge.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.badge.setProperty("class", "valueBadge")
        self.slider.valueChanged.connect(lambda v: self.badge.setText(self.fmt(v)))
        lay.addWidget(lbl)
        lay.addWidget(self.slider, 1)
        lay.addWidget(self.badge)

    def value(self) -> int:
        return self.slider.value()

    def setValue(self, v: int):
        self.slider.setValue(v)


class ComboRow(QWidget):
    def __init__(self, label: str, items: list, current: str = ""):
        super().__init__()
        lay = QHBoxLayout(self)
        lay.setContentsMargins(0, 2, 0, 2)
        lbl = QLabel(label)
        lbl.setProperty("class", "rowLabel")
        lbl.setMinimumWidth(210)
        self.combo = QComboBox()
        for display, value in items:
            self.combo.addItem(display, value)
        if current:
            idx = self.combo.findData(current)
            if idx >= 0:
                self.combo.setCurrentIndex(idx)
        lay.addWidget(lbl)
        lay.addStretch(1)
        lay.addWidget(self.combo)

    def data(self):
        return self.combo.currentData()

    def setData(self, val):
        idx = self.combo.findData(val)
        if idx >= 0:
            self.combo.setCurrentIndex(idx)


def make_card(*widgets) -> QFrame:
    card = QFrame()
    card.setProperty("class", "card")
    lay = QVBoxLayout(card)
    lay.setContentsMargins(16, 12, 16, 12)
    lay.setSpacing(8)
    for w in widgets:
        lay.addWidget(w)
    return card


def section_label(text: str) -> QLabel:
    lbl = QLabel(text)
    lbl.setProperty("class", "sectionLabel")
    return lbl


def scrollable_page(title: str, *widgets) -> QScrollArea:
    area = QScrollArea()
    area.setWidgetResizable(True)
    inner = QWidget()
    lay = QVBoxLayout(inner)
    lay.setContentsMargins(0, 0, 8, 12)
    lay.setSpacing(10)
    t = QLabel(title)
    t.setProperty("class", "pageTitle")
    lay.addWidget(t)
    for w in widgets:
        lay.addWidget(w)
    lay.addStretch(1)
    area.setWidget(inner)
    return area


class CachyMacSettings(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CachyMac Settings")
        self.resize(840, 600)
        self.setStyleSheet(STYLE_SHEET)

        root = QWidget()
        root.setObjectName("root")
        self.setCentralWidget(root)
        main_lay = QHBoxLayout(root)
        main_lay.setContentsMargins(0, 0, 0, 0)
        main_lay.setSpacing(0)

        self.sidebar = QListWidget()
        self.sidebar.setObjectName("sidebar")
        self.sidebar.setFixedWidth(195)
        for text in [
            "Temi (23)",
            "Animazioni",
            "Finestre e Vetro",
            "Dock",
            "Barra Superiore",
            "Angoli e Desktop",
            "Spotlight e Notifiche",
            "App e Comportamento",
            "Terminale, Mouse e Sfondi",
        ]:
            QListWidgetItem(text, self.sidebar)
        main_lay.addWidget(self.sidebar)

        right = QVBoxLayout()
        right.setContentsMargins(22, 18, 16, 14)
        right.setSpacing(10)
        main_lay.addLayout(right, 1)

        self.stack = QStackedWidget()
        right.addWidget(self.stack, 1)
        self._build_pages()

        footer = QHBoxLayout()
        self.status_lbl = QLabel("")
        self.status_lbl.setStyleSheet("color: #636366; font-size: 12px;")
        footer.addWidget(self.status_lbl, 1)

        btn_reset = QPushButton("Ripristina default")
        btn_reset.clicked.connect(self.reset_defaults)
        footer.addWidget(btn_reset)

        btn_reload_shell = QPushButton("Riavvia Plasma")
        btn_reload_shell.clicked.connect(self.restart_plasmashell)
        footer.addWidget(btn_reload_shell)

        btn_apply = QPushButton("Applica tutto")
        btn_apply.setObjectName("primaryBtn")
        btn_apply.clicked.connect(self.apply_all)
        footer.addWidget(btn_apply)
        right.addLayout(footer)

        self.sidebar.currentRowChanged.connect(self.stack.setCurrentIndex)
        self.sidebar.setCurrentRow(0)

    def _build_pages(self):
        # 0: Temi (20 preset cliccabili)
        self.THEMES = [
            ("Liquid Glass Dark",   "#121216", "#14141c", "#66ffffff", 36, 38, "WhiteSurLiquidDark", "WhiteSurLiquid-dark", "Sonoma-dark.jpg", 120, 15, 72),
            ("Liquid Glass Light",  "#e8eaf0", "#e2e5ed", "#88000000", 58, 52, "WhiteSurLiquid",     "WhiteSurLiquid",      "Sonoma-light.jpg", 90, 14, 88),
            ("Midnight OLED",       "#000000", "#050507", "#50ffffff", 72, 65, "WhiteSurLiquidDark", "WhiteSurLiquid-dark", "Monterey-dark.jpg", 95, 12, 65),
            ("Sonoma Dark",         "#141820", "#141820", "#60ffffff", 42, 42, "WhiteSurDark",       "WhiteSur-dark",       "Sonoma-dark.jpg", 115, 15, 74),
            ("Sonoma Light",        "#edf0f5", "#e8ebf2", "#66000000", 60, 54, "WhiteSur",           "WhiteSur",            "Sonoma-light.jpg", 85, 13, 88),
            ("Ventura Sunset",      "#1c1412", "#1e1512", "#66ffd9b8", 44, 42, "WhiteSurLiquidDark", "WhiteSurLiquid-dark", "Ventura-dark.jpg", 120, 15, 74),
            ("Ventura Light",       "#f4eee8", "#f0e8e0", "#66403020", 60, 54, "WhiteSur",           "WhiteSur",            "Ventura-light.jpg", 85, 13, 88),
            ("Monterey Deep",       "#161324", "#181428", "#66cbb8ff", 44, 42, "WhiteSurLiquidDark", "WhiteSurLiquid-dark", "Monterey-dark.jpg", 125, 15, 74),
            ("Monterey Morning",    "#241d33", "#261e36", "#66e2d4ff", 46, 44, "WhiteSurDark",       "WhiteSur-dark",       "Monterey-morning.jpg", 110, 14, 78),
            ("Big Sur Dark",        "#101726", "#121a2b", "#66a8c8ff", 44, 42, "WhiteSurDark",       "WhiteSur-dark",       "WhiteSur-dark.jpg", 120, 15, 75),
            ("Big Sur Morning",     "#1a2333", "#1c2638", "#66d0e4ff", 44, 42, "WhiteSurLiquidDark", "WhiteSurLiquid-dark", "WhiteSur-morning.jpg", 115, 14, 78),
            ("Big Sur Light",       "#ebf0f7", "#e6ecf5", "#66000000", 62, 56, "WhiteSur",           "WhiteSur",            "WhiteSur-light.jpg", 80, 12, 88),
            ("Nord Frost",          "#1e2430", "#202736", "#6688c0d0", 48, 46, "WhiteSurLiquidDark", "WhiteSurLiquid-dark", "Monterey-dark.jpg", 110, 14, 78),
            ("Catppuccin Mocha",    "#1e1e2e", "#181825", "#66cba6f7", 52, 48, "WhiteSurLiquidDark", "WhiteSurLiquid-dark", "Monterey-dark.jpg", 115, 14, 78),
            ("Tokyo Night",         "#1a1b26", "#16161e", "#667aa2f7", 50, 46, "WhiteSurLiquidDark", "WhiteSurLiquid-dark", "Sonoma-dark.jpg", 118, 15, 76),
            ("Dracula",             "#1e1b29", "#191622", "#66bd93f9", 50, 46, "WhiteSurLiquidDark", "WhiteSurLiquid-dark", "Monterey-dark.jpg", 115, 14, 76),
            ("Rose Pine",           "#191724", "#1f1d2e", "#66ebbcba", 48, 46, "WhiteSurDark",       "WhiteSur-dark",       "Ventura-dark.jpg", 115, 14, 78),
            ("Emerald Glass",       "#0d1d17", "#0f221b", "#666ee7b7", 48, 44, "WhiteSurLiquidDark", "WhiteSurLiquid-dark", "Sonoma-dark.jpg", 120, 15, 74),
            ("Crimson Dark",        "#201014", "#241116", "#66ff6b81", 48, 44, "WhiteSurLiquidDark", "WhiteSurLiquid-dark", "Ventura-dark.jpg", 120, 15, 74),
            ("Graphite Pro",        "#1c1c1e", "#1c1c1e", "#58ffffff", 52, 48, "WhiteSurDark",       "WhiteSur-dark",       "WhiteSur-dark.jpg", 95, 13, 80),
            ("Cyberpunk Neon",      "#140b24", "#190d2e", "#70ff00aa", 46, 44, "WhiteSurLiquidDark", "WhiteSurLiquid-dark", "Monterey-dark.jpg", 135, 15, 72),
            ("Liquid Amber",        "#1b160c", "#211b0f", "#70f5b041", 46, 44, "WhiteSurLiquidDark", "WhiteSurLiquid-dark", "Ventura-dark.jpg", 125, 15, 74),
            ("Arctic Obsidian",     "#0c141a", "#0f1921", "#7038bdf8", 46, 44, "WhiteSurLiquidDark", "WhiteSurLiquid-dark", "WhiteSur-dark.jpg", 130, 15, 74),
        ]

        theme_grid_wrap = QWidget()
        grid = QGridLayout(theme_grid_wrap)
        grid.setContentsMargins(0, 0, 0, 0)
        grid.setSpacing(8)
        for idx, t in enumerate(self.THEMES):
            name, bar_hex = t[0], t[1]
            btn = QPushButton(f"  {name}")
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet(
                f"QPushButton {{ text-align: left; padding: 10px 14px; border-left: 4px solid {bar_hex}; "
                f"background-color: #0d0d0f; border-top: 1px solid #1f1f22; border-right: 1px solid #1f1f22; "
                f"border-bottom: 1px solid #1f1f22; border-radius: 8px; font-size: 13px; color: #f5f5f7; }}"
                f"QPushButton:hover {{ background-color: #18181c; border-color: #3a3a3c; border-left: 4px solid {bar_hex}; }}"
            )
            btn.clicked.connect(lambda checked=False, theme=t: self.apply_theme_preset(theme))
            grid.addWidget(btn, idx // 2, idx % 2)

        self.stack.addWidget(scrollable_page(
            "Temi (23)",
            section_label("Scegli un tema — applica barra, dock, vetro, colori e sfondo"),
            theme_grid_wrap,
        ))

        # 1: Animazioni
        self.anim_factor = SliderRow(
            "Velocità globale", 50, 150,
            int(round(float(kread("kdeglobals", "KDE", "AnimationDurationFactor", "0.96")) * 100)),
            lambda v: f"{v/100:.2f}x",
        )
        self.ml_dur = SliderRow("Lampada Magica (minimizza)", 120, 700, kread_int("kwinrc", "Effect-magiclamp", "AnimationDuration", 330), lambda v: f"{v} ms")
        self.sc_dur = SliderRow("Apertura / Chiusura (scale)", 100, 600, kread_int("kwinrc", "Effect-scale", "Duration", 260), lambda v: f"{v} ms")
        self.sc_in = SliderRow("Scala apertura", 50, 95, int(round(float(kread("kwinrc", "Effect-scale", "InScale", "0.75")) * 100)), lambda v: f"{v/100:.2f}")
        self.sc_out = SliderRow("Scala chiusura", 50, 95, int(round(float(kread("kwinrc", "Effect-scale", "OutScale", "0.75")) * 100)), lambda v: f"{v/100:.2f}")
        self.sl_dur = SliderRow("Cambio Desktop (slide)", 100, 600, kread_int("kwinrc", "Effect-slide", "Duration", 280), lambda v: f"{v} ms")
        self.sl_gap = SliderRow("Distanza tra desktop", 0, 120, kread_int("kwinrc", "Effect-slide", "HorizontalGap", 45), lambda v: f"{v} px")
        self.mx_dur = SliderRow("Massimizzazione", 100, 500, kread_int("kwinrc", "Effect-maximize", "Duration", 250), lambda v: f"{v} ms")
        self.sh_dur = SliderRow("Finestre modali (sheet)", 100, 500, kread_int("kwinrc", "Effect-sheet", "AnimationTime", 280), lambda v: f"{v} ms")
        self.pop_in = SliderRow("Entrata popup", 80, 450, kread_int("kwinrc", "Effect-slidingpopups", "SlideInTime", 220), lambda v: f"{v} ms")
        self.pop_out = SliderRow("Uscita popup", 80, 450, kread_int("kwinrc", "Effect-slidingpopups", "SlideOutTime", 180), lambda v: f"{v} ms")

        self.cb_magiclamp = QCheckBox("Lampada Magica (minimizzazione stile macOS)")
        self.cb_magiclamp.setChecked(kread_bool("kwinrc", "Plugins", "magiclampEnabled", True))
        self.cb_scale = QCheckBox("Animazione Apertura / Chiusura (scale)")
        self.cb_scale.setChecked(kread_bool("kwinrc", "Plugins", "scaleEnabled", True))
        self.cb_maximize = QCheckBox("Animazione Massimizzazione (maximize)")
        self.cb_maximize.setChecked(kread_bool("kwinrc", "Plugins", "maximizeEnabled", True))
        self.cb_slide = QCheckBox("Scorrimento Desktop virtuali (slide)")
        self.cb_slide.setChecked(kread_bool("kwinrc", "Plugins", "slideEnabled", True))
        self.cb_slideback = QCheckBox("Scorrimento finestre sovrapposte (slideback)")
        self.cb_slideback.setChecked(kread_bool("kwinrc", "Plugins", "slidebackEnabled", True))
        self.cb_sheet = QCheckBox("Finestre di dialogo a tendina (sheet)")
        self.cb_sheet.setChecked(kread_bool("kwinrc", "Plugins", "sheetEnabled", True))
        self.cb_shake = QCheckBox("Scuoti cursore per ingrandirlo (shakecursor)")
        self.cb_shake.setChecked(kread_bool("kwinrc", "Plugins", "shakecursorEnabled", True))
        self.cb_overview = QCheckBox("Mission Control (overview)")
        self.cb_overview.setChecked(kread_bool("kwinrc", "Plugins", "overviewEnabled", True))
        self.cb_windowview = QCheckBox("Exposé (windowview)")
        self.cb_windowview.setChecked(kread_bool("kwinrc", "Plugins", "windowviewEnabled", True))
        self.cb_overview_blur = QCheckBox("Sfoca sfondo in Mission Control")
        self.cb_overview_blur.setChecked(kread_bool("kwinrc", "Effect-overview", "BlurBackground", True))

        self.stack.addWidget(scrollable_page(
            "Animazioni",
            section_label("Durate"),
            make_card(self.anim_factor, self.ml_dur, self.sc_dur, self.sc_in, self.sc_out, self.sl_dur, self.sl_gap, self.mx_dur, self.sh_dur, self.pop_in, self.pop_out),
            section_label("Effetti attivi"),
            make_card(self.cb_magiclamp, self.cb_scale, self.cb_maximize, self.cb_slide, self.cb_slideback, self.cb_sheet, self.cb_shake, self.cb_overview, self.cb_windowview, self.cb_overview_blur),
        ))

        # 1: Finestre e Vetro
        self.cb_corners = QCheckBox("Angoli arrotondati su tutte le app (KDE-Rounded-Corners)")
        self.cb_corners.setChecked(kread_bool("kwinrc", "Plugins", "kwin4_effect_shapecornersEnabled", True))
        self.cb_no_round_max = QCheckBox("Disattiva angoli quando massimizzata")
        self.cb_no_round_max.setChecked(kread_bool("kwinrc", "Round-Corners", "DisableRoundMaximize", True))
        self.cb_no_round_tile = QCheckBox("Disattiva angoli quando affiancata")
        self.cb_no_round_tile.setChecked(kread_bool("kwinrc", "Round-Corners", "DisableRoundTile", True))
        self.rc_size = SliderRow("Raggio angoli finestre", 0, 24, kread_int("kwinrc", "Round-Corners", "Size", 14), lambda v: f"{v} px")
        self.rc_alpha = SliderRow("Bordo vetro finestra attiva", 0, 255, kread_int("kwinrc", "Round-Corners", "ActiveOutlineAlpha", 120))
        self.rc_ialpha = SliderRow("Bordo vetro finestra inattiva", 0, 255, kread_int("kwinrc", "Round-Corners", "InactiveOutlineAlpha", 45))
        self.rc_thick = SliderRow("Spessore bordo vetro", 0, 4, kread_int("kwinrc", "Round-Corners", "OutlineThickness", 1), lambda v: f"{v} px")

        self.cb_blur = QCheckBox("Sfocatura vetro (blur)")
        self.cb_blur.setChecked(kread_bool("kwinrc", "Plugins", "blurEnabled", True))
        self.blur_str = SliderRow("Forza sfocatura", 1, 15, kread_int("kwinrc", "Effect-blur", "BlurStrength", 15))
        self.noise_str = SliderRow("Grana vetro (noise)", 0, 10, kread_int("kwinrc", "Effect-blur", "NoiseStrength", 2))
        self.cb_contrast = QCheckBox("Vibrancy dietro il vetro (contrast)")
        self.cb_contrast.setChecked(kread_bool("kwinrc", "Plugins", "contrastEnabled", True))
        self.ct_sat = SliderRow("Saturazione vibrancy", 50, 200, int(round(float(kread("kwinrc", "Effect-contrast", "Saturation", "1.32")) * 100)), lambda v: f"{v/100:.2f}")
        self.ct_con = SliderRow("Contrasto vibrancy", 50, 180, int(round(float(kread("kwinrc", "Effect-contrast", "Contrast", "1.18")) * 100)), lambda v: f"{v/100:.2f}")
        self.ct_int = SliderRow("Intensità vibrancy", 50, 180, int(round(float(kread("kwinrc", "Effect-contrast", "Intensity", "1.12")) * 100)), lambda v: f"{v/100:.2f}")

        self.cb_translucency = QCheckBox("Traslucenza finestre in movimento")
        self.cb_translucency.setChecked(kread_bool("kwinrc", "Plugins", "translucencyEnabled", True))
        self.tr_move = SliderRow("Opacità durante spostamento", 50, 100, kread_int("kwinrc", "Effect-translucency", "MoveResize", 92), lambda v: f"{v}%")
        self.tr_inact = SliderRow("Opacità finestre inattive", 60, 100, kread_int("kwinrc", "Effect-translucency", "Inactive", 96), lambda v: f"{v}%")

        self.btn_side = ComboRow(
            "Posizione pulsanti finestra",
            [("Destra (IAX)", "right"), ("Sinistra macOS (XIA)", "left")],
            "left" if kread("kwinrc", "org.kde.kdecoration2", "ButtonsOnLeft", "") else "right",
        )
        self.win_place = ComboRow(
            "Apertura nuove finestre",
            [("Centrate", "Centered"), ("Intelligente", "Smart"), ("Zero sovrapposizione", "ZeroCornered")],
            kread("kwinrc", "Windows", "Placement", "Centered"),
        )
        self.tabbox_layout = ComboRow(
            "Stile Alt + Tab",
            [("Icone grandi", "big_icons"), ("Griglia anteprime", "thumbnail_grid"), ("Compatto", "compact"), ("Barra laterale", "sidebar")],
            kread("kwinrc", "TabBox", "LayoutName", "big_icons"),
        )
        self.snap_border = SliderRow("Aggancio ai bordi", 0, 32, kread_int("kwinrc", "Windows", "BorderSnapZone", 12), lambda v: f"{v} px")
        self.snap_win = SliderRow("Aggancio tra finestre", 0, 32, kread_int("kwinrc", "Windows", "WindowSnapZone", 12), lambda v: f"{v} px")

        self.stack.addWidget(scrollable_page(
            "Finestre e Vetro",
            section_label("Angoli e bordo vetro"),
            make_card(self.cb_corners, self.cb_no_round_max, self.cb_no_round_tile, self.rc_size, self.rc_alpha, self.rc_ialpha, self.rc_thick),
            section_label("Sfocatura e vibrancy"),
            make_card(self.cb_blur, self.blur_str, self.noise_str, self.cb_contrast, self.ct_sat, self.ct_con, self.ct_int),
            section_label("Traslucenza"),
            make_card(self.cb_translucency, self.tr_move, self.tr_inact),
            section_label("Layout finestre"),
            make_card(self.btn_side, self.win_place, self.tabbox_layout, self.snap_border, self.snap_win),
        ))

        # 2: Dock
        st = load_state()
        self.cb_dock_zoom = QCheckBox("Abilita animazione zoom parabolico")
        self.cb_dock_zoom.setChecked(st.get("dock_zoom_enabled", True))
        self.dock_zoom = SliderRow("Moltiplicatore zoom", 100, 220, st.get("dock_zoom", 172), lambda v: f"{v/100:.2f}x")
        self.dock_blast = SliderRow("Ampiezza onda icone", 1, 5, st.get("dock_blast", 3))
        self.dock_size = SliderRow("Dimensione icone", 36, 64, st.get("dock_size", 48), lambda v: f"{v} px")
        self.dock_spacing = SliderRow("Spaziatura icone", 2, 16, st.get("dock_spacing", 8), lambda v: f"{v} px")
        self.dock_pad = SliderRow("Padding laterale Dock", 4, 24, st.get("dock_pad", 12), lambda v: f"{v} px")
        self.dock_elev = SliderRow("Sollevamento hover", 0, 16, st.get("dock_elev", 8), lambda v: f"{v} px")
        self.dock_height = SliderRow("Altezza area Dock", 72, 116, st.get("dock_height", 92), lambda v: f"{v} px")
        self.dock_blur_op = SliderRow("Opacità vetro Dock", 10, 90, st.get("dock_blur_op", 38), lambda v: f"{v}%")
        self.dock_blur_sat = SliderRow("Saturazione vetro Dock", 100, 220, st.get("dock_blur_sat", 170), lambda v: f"{v/100:.2f}")
        self.dock_hiding = ComboRow(
            "Visibilità Dock",
            [("Dodge Windows", "dodgewindows"), ("Sempre visibile", "none"), ("Nascondi auto", "autohide")],
            st.get("dock_hiding", "dodgewindows"),
        )
        self.cb_dock_audio = QCheckBox("Indicatori audio sulle icone")
        self.cb_dock_audio.setChecked(st.get("dock_audio", True))
        self.cb_dock_tint = QCheckBox("Icone tinte stile macOS Tahoe / iOS 18 (segue il tema)")
        self.cb_dock_tint.setChecked(st.get("dock_tint", True))

        self.stack.addWidget(scrollable_page(
            "Dock",
            section_label("Animazione e icone"),
            make_card(self.cb_dock_zoom, self.dock_zoom, self.dock_blast, self.dock_size, self.dock_spacing, self.dock_pad, self.dock_elev, self.dock_height),
            section_label("Aspetto e comportamento"),
            make_card(self.dock_blur_op, self.dock_blur_sat, self.dock_hiding, self.cb_dock_audio, self.cb_dock_tint),
        ))

        # 3: Barra Superiore
        self.cb_top_float = QCheckBox("Barra flottante staccata dai bordi")
        self.cb_top_float.setChecked(st.get("top_float", True))
        self.top_height = SliderRow("Altezza barra", 26, 42, st.get("top_height", 34), lambda v: f"{v} px")
        self.top_alpha = SliderRow("Opacità vetro", 10, 90, st.get("top_alpha", 36), lambda v: f"{v}%")
        self.top_radius = SliderRow("Raggio angoli barra", 0, 22, st.get("top_radius", 16), lambda v: f"{v} px")
        self.top_border = SliderRow("Luminosità bordo vetro", 0, 80, st.get("top_border", 32), lambda v: f"{v}%")
        self.top_shadow = SliderRow("Ombra barra", 0, 36, st.get("top_shadow", 20), lambda v: f"{v} px")
        self.top_hover = SliderRow("Opacità pillola hover", 5, 50, st.get("top_hover", 22), lambda v: f"{v}%")
        self.cb_top_date = QCheckBox("Mostra data accanto all'orologio")
        self.cb_top_date.setChecked(st.get("top_date", True))
        self.cb_top_24h = QCheckBox("Formato ora 24h")
        self.cb_top_24h.setChecked(st.get("top_24h", True))

        self.stack.addWidget(scrollable_page(
            "Barra Superiore",
            section_label("Vetro e geometria"),
            make_card(self.cb_top_float, self.top_height, self.top_alpha, self.top_radius, self.top_border, self.top_shadow, self.top_hover),
            section_label("Orologio"),
            make_card(self.cb_top_date, self.cb_top_24h),
        ))

        # 4: Angoli e Desktop
        hc_opts = [("Nessuno", "None"), ("Mission Control", "Overview"), ("Exposé", "WindowView"), ("Mostra Desktop", "ShowDesktop")]
        self.hc_tl = ComboRow("Alto a sinistra", hc_opts, kread("kwinrc", "ElectricBorders", "TopLeft", "WindowView"))
        self.hc_tr = ComboRow("Alto a destra", hc_opts, kread("kwinrc", "ElectricBorders", "TopRight", "Overview"))
        self.hc_bl = ComboRow("Basso a sinistra", hc_opts, kread("kwinrc", "ElectricBorders", "BottomLeft", "None"))
        self.hc_br = ComboRow("Basso a destra", hc_opts, kread("kwinrc", "ElectricBorders", "BottomRight", "ShowDesktop"))
        self.hc_delay = SliderRow("Ritardo attivazione angoli", 0, 500, kread_int("kwinrc", "Windows", "ElectricBorderDelay", 150), lambda v: f"{v} ms")
        self.desk_num = SliderRow("Numero desktop (Spaces)", 1, 6, kread_int("kwinrc", "Desktops", "Number", 3))
        self.cb_rollover = QCheckBox("Cambio desktop ciclico")
        self.cb_rollover.setChecked(kread_bool("kwinrc", "Windows", "RollOverDesktops", True))
        self.cb_borderless_max = QCheckBox("Nascondi barra titolo quando massimizzata")
        self.cb_borderless_max.setChecked(kread_bool("kwinrc", "Windows", "BorderlessMaximizedWindows", False))

        self.stack.addWidget(scrollable_page(
            "Angoli e Desktop",
            section_label("Angoli attivi (Hot Corners)"),
            make_card(self.hc_tl, self.hc_tr, self.hc_bl, self.hc_br, self.hc_delay),
            section_label("Desktop virtuali"),
            make_card(self.desk_num, self.cb_rollover, self.cb_borderless_max),
        ))

        # 5: Spotlight e Notifiche
        self.cb_kr_float = QCheckBox("Spotlight flottante al centro")
        self.cb_kr_float.setChecked(kread_bool("krunnerrc", "General", "FreeFloating", True))
        self.cb_kr_retain = QCheckBox("Mantieni ultima ricerca")
        self.cb_kr_retain.setChecked(kread_bool("krunnerrc", "General", "RetainPriorSearch", False))
        self.cb_kr_calc = QCheckBox("Calcolatrice in Spotlight")
        self.cb_kr_calc.setChecked(kread_bool("krunnerrc", "Plugins", "calculatorEnabled", True))
        self.cb_kr_conv = QCheckBox("Convertitore unità e valute")
        self.cb_kr_conv.setChecked(kread_bool("krunnerrc", "Plugins", "converterEnabled", True))
        self.cb_kr_places = QCheckBox("Posizioni e cartelle")
        self.cb_kr_places.setChecked(kread_bool("krunnerrc", "Plugins", "placesEnabled", True))
        self.cb_kr_recent = QCheckBox("Documenti recenti")
        self.cb_kr_recent.setChecked(kread_bool("krunnerrc", "Plugins", "recentdocumentsEnabled", True))

        self.notif_pos = ComboRow(
            "Posizione notifiche",
            [("Alto a destra", "TopRight"), ("Alto a sinistra", "TopLeft"), ("Basso a destra", "BottomRight"), ("Basso a sinistra", "BottomLeft")],
            kread("plasmanotifyrc", "Notifications", "PopupPosition", "TopRight"),
        )
        self.notif_timeout = SliderRow("Durata notifiche", 1, 15, max(1, kread_int("plasmanotifyrc", "Notifications", "PopupTimeout", 4000) // 1000), lambda v: f"{v} s")
        self.lock_timeout = SliderRow("Blocco schermo automatico", 1, 60, kread_int("kscreenlockerrc", "Daemon", "Timeout", 10), lambda v: f"{v} min")

        self.stack.addWidget(scrollable_page(
            "Spotlight e Notifiche",
            section_label("Spotlight (KRunner)"),
            make_card(self.cb_kr_float, self.cb_kr_retain, self.cb_kr_calc, self.cb_kr_conv, self.cb_kr_places, self.cb_kr_recent),
            section_label("Notifiche e sicurezza"),
            make_card(self.notif_pos, self.notif_timeout, self.lock_timeout),
        ))

        # 6: App e Comportamento
        self.cb_double_click = QCheckBox("Doppio clic per aprire file e cartelle")
        self.cb_double_click.setChecked(not kread_bool("kdeglobals", "KDE", "SingleClick", False))
        self.cb_btn_icons = QCheckBox("Mostra icone sui pulsanti OK / Annulla")
        self.cb_btn_icons.setChecked(kread_bool("kdeglobals", "KDE", "ShowIconsOnPushButtons", False))
        self.cb_sb_jump = QCheckBox("Clic su scrollbar salta direttamente alla posizione")
        self.cb_sb_jump.setChecked(not kread_bool("kdeglobals", "KDE", "ScrollbarLeftClickNavigatesByPage", False))
        self.cb_gtk_overlay = QCheckBox("Scrollbar a scomparsa su app GTK / Firefox")
        self.cb_gtk_overlay.setChecked(kread_bool(os.path.join(HOME, ".config/gtk-3.0/settings.ini"), "Settings", "gtk-overlay-scrolling", True))

        self.dolphin_icon = SliderRow("Dimensione icone Dolphin", 32, 128, kread_int("dolphinrc", "IconsMode", "IconSize", 68), lambda v: f"{v} px")
        self.cb_d_folders = QCheckBox("Cartelle sempre in cima")
        self.cb_d_folders.setChecked(kread_bool("dolphinrc", "DetailsMode", "FoldersFirst", True))
        self.cb_d_tabs = QCheckBox("Ripristina schede aperte")
        self.cb_d_tabs.setChecked(kread_bool("dolphinrc", "General", "RememberOpenedTabs", True))
        self.cb_d_menubar = QCheckBox("Nascondi barra menu interna (usa barra sopra)")
        self.cb_d_menubar.setChecked(kread("dolphinrc", "MainWindow", "MenuBar", "Disabled") == "Disabled")

        self.cb_sp_clip = QCheckBox("Spectacle: copia screenshot negli appunti")
        self.cb_sp_clip.setChecked(kread_bool("spectaclerc", "General", "copyImageToClipboard", True))
        self.cb_sp_save = QCheckBox("Spectacle: salvataggio automatico")
        self.cb_sp_save.setChecked(kread_bool("spectaclerc", "General", "autoSaveImage", True))

        self.stack.addWidget(scrollable_page(
            "App e Comportamento",
            section_label("Sistema"),
            make_card(self.cb_double_click, self.cb_btn_icons, self.cb_sb_jump, self.cb_gtk_overlay),
            section_label("Dolphin (Finder)"),
            make_card(self.dolphin_icon, self.cb_d_folders, self.cb_d_tabs, self.cb_d_menubar),
            section_label("Screenshot"),
            make_card(self.cb_sp_clip, self.cb_sp_save),
        ))

        # 7: Terminale, Mouse e Sfondi
        self.kon_opacity = SliderRow("Opacità Terminale (Konsole)", 40, 100, int(round(read_konsole_opacity() * 100)), lambda v: f"{v}%")
        self.kon_margin = SliderRow("Margine interno Terminale", 0, 24, kread_int(KONSOLE_PROFILE, "General", "TerminalMargin", 12), lambda v: f"{v} px")
        self.kon_cursor = ComboRow(
            "Forma cursore Terminale",
            [("Blocco", "0"), ("Sottolineato", "1"), ("Barra verticale (macOS)", "2")],
            kread(KONSOLE_PROFILE, "Cursor Options", "CursorShape", "2"),
        )
        self.cb_kon_blink = QCheckBox("Cursore lampeggiante")
        self.cb_kon_blink.setChecked(kread_bool(KONSOLE_PROFILE, "Cursor Options", "BlinkingCursorEnabled", True))

        self.cursor_theme = ComboRow(
            "Tema puntatore mouse",
            [
                ("macOS (apple_cursor)", "macOS"),
                ("WhiteSur Cursors", "WhiteSur-cursors"),
                ("Breeze Dark", "breeze_cursors"),
                ("Breeze Light", "Breeze_Light"),
                ("Capitaine", "capitaine-cursors"),
            ],
            kread("kcminputrc", "Mouse", "cursorTheme", "macOS"),
        )
        self.cursor_size = SliderRow("Dimensione puntatore mouse", 20, 48, kread_int("kcminputrc", "Mouse", "cursorSize", 24), lambda v: f"{v} px")
        self.mouse_accel = SliderRow(
            "Velocità puntatore", -100, 100,
            int(round(float(kread("kcminputrc", "Mouse", "XLbInptPointerAcceleration", "0.0")) * 100)),
            lambda v: f"{v/100:+.2f}",
        )
        self.cb_natural_scroll = QCheckBox("Scorrimento naturale (stile macOS)")
        self.cb_natural_scroll.setChecked(kread_bool("kcminputrc", "Mouse", "XLbInptNaturalScroll", True))
        self.cb_flat_accel = QCheckBox("Profilo accelerazione piatto (disattiva accelerazione macOS)")
        self.cb_flat_accel.setChecked(kread_bool("kcminputrc", "Mouse", "XLbInptAccelProfileFlat", False))
        self.cb_left_handed = QCheckBox("Modalità mancino (inverti tasti destro/sinistro)")
        self.cb_left_handed.setChecked(kread_bool("kcminputrc", "Mouse", "XLbInptLeftHanded", False))

        wp_row = QHBoxLayout()
        wp_lbl = QLabel("Sfondo macOS 4K")
        wp_lbl.setProperty("class", "rowLabel")
        self.wp_combo = QComboBox()
        wps = []
        if os.path.isdir(WALLPAPERS_DIR):
            wps = sorted(f for f in os.listdir(WALLPAPERS_DIR) if f.endswith((".jpg", ".png")))
        self.wp_combo.addItems(wps if wps else ["Sonoma-dark.jpg"])
        btn_wp = QPushButton("Applica sfondo")
        btn_wp.clicked.connect(self.apply_wallpaper)
        wp_row.addWidget(wp_lbl)
        wp_row.addWidget(self.wp_combo, 1)
        wp_row.addWidget(btn_wp)
        wp_wrap = QWidget()
        wp_wrap.setLayout(wp_row)

        self.stack.addWidget(scrollable_page(
            "Terminale, Mouse e Sfondi",
            section_label("Mouse e puntatore"),
            make_card(self.cursor_theme, self.cursor_size, self.mouse_accel, self.cb_natural_scroll, self.cb_flat_accel, self.cb_left_handed),
            section_label("Sfondi macOS 4K"),
            make_card(wp_wrap),
            section_label("Konsole"),
            make_card(self.kon_opacity, self.kon_margin, self.kon_cursor, self.cb_kon_blink),
        ))

    def apply_theme_preset(self, theme):
        name, bar_hex, dock_hex, border_hex, top_alpha, dock_op, color_scheme, plasma_theme, wp_file, rim_alpha, blur_str, kon_op = theme
        env = qdbus_env()

        # Sync UI controls to reflect chosen theme
        self.top_alpha.setValue(top_alpha)
        self.dock_blur_op.setValue(dock_op)
        self.rc_alpha.setValue(rim_alpha)
        self.blur_str.setValue(blur_str)
        self.kon_opacity.setValue(kon_op)

        # Generate a real KDE color scheme matching the chosen theme so ALL apps change color live!
        is_dark = "Dark" in color_scheme
        def hex_to_rgb_str(h):
            h = h.lstrip("#")
            return f"{int(h[0:2],16)},{int(h[2:4],16)},{int(h[4:6],16)}"

        accent_hex = border_hex[3:] if len(border_hex) == 9 else "0a84ff"
        if accent_hex.lower() in ("ffffff", "000000"):
            accent_hex = "0a84ff"
        bg_rgb = hex_to_rgb_str(bar_hex)
        alt_rgb = hex_to_rgb_str(dock_hex)
        fg_rgb = "245,245,247" if is_dark else "17,17,20"
        acc_rgb = hex_to_rgb_str(accent_hex)
        cs_dir = os.path.join(HOME, ".local/share/color-schemes")
        os.makedirs(cs_dir, exist_ok=True)
        cs_path = os.path.join(cs_dir, "CachyMacActive.colors")
        with open(cs_path, "w", encoding="utf-8") as f:
            f.write(f"""[ColorEffects:Disabled]
Color=56,56,56
ColorAmount=0
ColorEffect=0
ContrastAmount=0.65
ContrastEffect=1
IntensityAmount=0.1
IntensityEffect=2

[Colors:Button]
BackgroundAlternate={alt_rgb}
BackgroundNormal={alt_rgb}
DecorationFocus={acc_rgb}
DecorationHover={acc_rgb}
ForegroundNormal={fg_rgb}

[Colors:Selection]
BackgroundNormal={acc_rgb}
ForegroundNormal=255,255,255

[Colors:Tooltip]
BackgroundNormal={alt_rgb}
ForegroundNormal={fg_rgb}

[Colors:View]
BackgroundAlternate={alt_rgb}
BackgroundNormal={bg_rgb}
DecorationFocus={acc_rgb}
DecorationHover={acc_rgb}
ForegroundNormal={fg_rgb}

[Colors:Window]
BackgroundAlternate={alt_rgb}
BackgroundNormal={bg_rgb}
DecorationFocus={acc_rgb}
DecorationHover={acc_rgb}
ForegroundNormal={fg_rgb}

[General]
ColorScheme=CachyMacActive
Name=CachyMac Active ({name})
shadeSortColumn=true

[WM]
activeBackground={bg_rgb}
activeForeground={fg_rgb}
inactiveBackground={alt_rgb}
inactiveForeground=150,150,160
""")

        # Apply KDE color scheme (flip via Breeze temporarily so Plasma detects the file change live)
        subprocess.run(["plasma-apply-colorscheme", "BreezeDark" if is_dark else "BreezeLight"], env=env, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["plasma-apply-colorscheme", "CachyMacActive"], env=env, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["plasma-apply-desktoptheme", plasma_theme], env=env, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        # Map theme names to matched WhiteSur icon color variants
        icon_map = {
            "Graphite Pro": "WhiteSur-grey-dark",
            "Emerald Glass": "WhiteSur-green-dark",
            "Crimson Dark": "WhiteSur-red-dark",
            "Dracula": "WhiteSur-purple-dark",
            "Monterey Deep": "WhiteSur-purple-dark",
            "Monterey Morning": "WhiteSur-purple-dark",
            "Rose Pine": "WhiteSur-pink-dark",
            "Ventura Sunset": "WhiteSur-orange-dark",
            "Ventura Light": "WhiteSur-orange-light",
            "Nord Frost": "WhiteSur-nord-dark",
            "Tokyo Night": "WhiteSur-nord-dark",
            "Catppuccin Mocha": "WhiteSur-nord-dark",
            "Cyberpunk Neon": "WhiteSur-pink-dark",
            "Liquid Amber": "WhiteSur-yellow-dark",
            "Arctic Obsidian": "WhiteSur-nord-dark",
        }
        icon_theme = icon_map.get(name, "WhiteSur-dark" if is_dark else "WhiteSur-light")
        kwrite("kdeglobals", "KDE", "widgetStyle", "kvantum-dark" if is_dark else "kvantum")
        kwrite("kdeglobals", "Icons", "Theme", icon_theme)

        # Tune Kvantum translucency dynamically for the selected theme
        kv_file = os.path.join(HOME, ".config/Kvantum/WhiteSurLiquidDark/WhiteSurLiquidDark.kvconfig")
        if os.path.exists(kv_file):
            win_red = max(15, min(48, 86 - dock_op))
            with open(kv_file, "r", encoding="utf-8") as f:
                kv_txt = f.read()
            kv_txt = re.sub(r"^translucent_windows=.*", "translucent_windows=true", kv_txt, flags=re.M)
            kv_txt = re.sub(r"^blurring=.*", "blurring=true", kv_txt, flags=re.M)
            kv_txt = re.sub(r"^popup_blurring=.*", "popup_blurring=true", kv_txt, flags=re.M)
            kv_txt = re.sub(r"^reduce_window_opacity=.*", f"reduce_window_opacity={win_red}", kv_txt, flags=re.M)
            kv_txt = re.sub(r"^reduce_menu_opacity=.*", f"reduce_menu_opacity={win_red}", kv_txt, flags=re.M)
            with open(kv_file, "w", encoding="utf-8") as f:
                f.write(kv_txt)
        for f in [os.path.join(HOME, ".config/gtk-3.0/settings.ini"), os.path.join(HOME, ".config/gtk-4.0/settings.ini")]:
            kwrite(f, "Settings", "gtk-icon-theme-name", icon_theme)
            kwrite(f, "Settings", "gtk-theme-name", "WhiteSur-Dark" if is_dark else "WhiteSur-Light")
            kwrite(f, "Settings", "gtk-application-prefer-dark-theme", 1 if is_dark else 0)
        subprocess.run(["gsettings", "set", "org.gnome.desktop.interface", "icon-theme", icon_theme], env=env, check=False)
        subprocess.run(["gsettings", "set", "org.gnome.desktop.interface", "color-scheme", "prefer-dark" if is_dark else "prefer-light"], env=env, check=False)
        cache_file = os.path.join(HOME, ".cache/icon-cache.kcache")
        if os.path.exists(cache_file):
            try:
                os.remove(cache_file)
            except Exception:
                pass
        subprocess.Popen(["kbuildsycoca6", "--noincremental"], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        kwrite("kwinrc", "Round-Corners", "ActiveOutlineAlpha", rim_alpha)
        kwrite("kwinrc", "Effect-blur", "BlurStrength", blur_str)
        write_konsole_opacity(kon_op / 100.0)

        # Apply matched 4K wallpaper to Desktop + Lock Screen
        wp_path = os.path.join(WALLPAPERS_DIR, wp_file)
        if os.path.exists(wp_path):
            subprocess.run(["plasma-apply-wallpaperimage", wp_path], env=env, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            kwrite("kscreenlockerrc", ["Greeter", "Wallpaper", "org.kde.image", "General"], "Image", f"file://{wp_path}")

        # Update Top Bar & Dock glass colors
        is_dark = "Dark" in color_scheme
        fg_hex = "#ffffff" if is_dark else "#111114"
        hover_hex = "#ffffff" if is_dark else "#000000"
        top_settings = json.dumps({
            "nativePanel": {
                "background": {"enabled": False, "opacity": 1.0, "shadow": False},
                "floatingDialogs": self.cb_top_float.isChecked(),
                "fillAreaOnDeFloat": False,
                "screenEdgeMargin": 6 if self.cb_top_float.isChecked() else 0,
            },
            "panel": {
                "normal": {
                    "enabled": True,
                    "blurBehind": True,
                    "backgroundColor": {"enabled": True, "sourceType": 0, "custom": bar_hex, "alpha": round(top_alpha / 100.0, 2)},
                    "foregroundColor": {"enabled": True, "sourceType": 0, "custom": fg_hex, "alpha": 1.0},
                    "radius": {"enabled": self.top_radius.value() > 0, "corner": {"topLeft": self.top_radius.value(), "topRight": self.top_radius.value(), "bottomLeft": self.top_radius.value(), "bottomRight": self.top_radius.value()}},
                    "margin": {"enabled": self.cb_top_float.isChecked(), "side": {"left": 10, "right": 10, "top": 6, "bottom": 0}},
                    "padding": {"enabled": True, "side": {"left": 12, "right": 12, "top": 0, "bottom": 0}},
                    "border": {"enabled": self.top_border.value() > 0, "width": 1, "color": {"enabled": True, "sourceType": 0, "custom": hover_hex, "alpha": round(self.top_border.value() / 100.0, 2)}},
                    "shadow": {"background": {"enabled": self.top_shadow.value() > 0, "size": self.top_shadow.value(), "xOffset": 0, "yOffset": 4, "color": {"enabled": True, "sourceType": 0, "custom": "#000000", "alpha": 0.45}}},
                }
            },
            "widgets": {
                "hovered": {
                    "enabled": True,
                    "backgroundColor": {"enabled": True, "sourceType": 0, "custom": hover_hex, "alpha": round(self.top_hover.value() / 100.0, 2)},
                    "radius": {"enabled": True, "corner": {"topLeft": 8, "topRight": 8, "bottomLeft": 8, "bottomRight": 8}},
                }
            },
            "trayWidgets": {"customCellSizeEnabled": False},
        })
        # Tinted Dock icon colors per theme (macOS Tahoe / iOS 18 style)
        tint_map = {
            "Liquid Glass Dark":   ("#0a84ff", False),
            "Liquid Glass Light":  ("#0a84ff", False),
            "Midnight OLED":       ("#8e8e93", True),
            "Sonoma Dark":         ("#3b82f6", True),
            "Sonoma Light":        ("#3b82f6", False),
            "Ventura Sunset":      ("#ff9f43", True),
            "Ventura Light":       ("#ff9f43", False),
            "Monterey Deep":       ("#a855f7", True),
            "Monterey Morning":    ("#c084fc", True),
            "Big Sur Dark":        ("#2563eb", True),
            "Big Sur Morning":     ("#60a5fa", True),
            "Big Sur Light":       ("#2563eb", False),
            "Nord Frost":          ("#88c0d0", True),
            "Catppuccin Mocha":    ("#cba6f7", True),
            "Tokyo Night":         ("#7aa2f7", True),
            "Dracula":             ("#bd93f9", True),
            "Rose Pine":           ("#ebbcba", True),
            "Emerald Glass":       ("#10b981", True),
            "Crimson Dark":        ("#ff4757", True),
            "Graphite Pro":        ("#808080", True),
            "Cyberpunk Neon":      ("#ff00aa", True),
            "Liquid Amber":        ("#f5b041", True),
            "Arctic Obsidian":     ("#38bdf8", True),
        }
        tint_hex, default_tint = tint_map.get(name, ("#0a84ff", False))
        tint_on = self.cb_dock_tint.isChecked() and default_tint

        # Generate dynamic tinted Launchpad icon SVG matching the chosen theme!
        lp_dir = os.path.join(HOME, ".local/share/icons")
        os.makedirs(lp_dir, exist_ok=True)
        lp_bg = dock_hex if is_dark else "#f2f2f7"
        lp_path = os.path.join(lp_dir, f"launchpad-theme-{tint_hex.lstrip('#')}.svg")
        with open(lp_path, "w", encoding="utf-8") as f:
            f.write(f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">
  <rect x="4" y="4" width="56" height="56" rx="14" fill="{lp_bg}" fill-opacity="0.92" stroke="{tint_hex}" stroke-width="2.5"/>
  <rect x="14" y="14" width="10" height="10" rx="3" fill="{tint_hex}"/>
  <rect x="27" y="14" width="10" height="10" rx="3" fill="{tint_hex}" opacity="0.85"/>
  <rect x="40" y="14" width="10" height="10" rx="3" fill="{tint_hex}" opacity="0.70"/>
  <rect x="14" y="27" width="10" height="10" rx="3" fill="{tint_hex}" opacity="0.85"/>
  <rect x="27" y="27" width="10" height="10" rx="3" fill="{tint_hex}"/>
  <rect x="40" y="27" width="10" height="10" rx="3" fill="{tint_hex}" opacity="0.85"/>
  <rect x="14" y="40" width="10" height="10" rx="3" fill="{tint_hex}" opacity="0.70"/>
  <rect x="27" y="40" width="10" height="10" rx="3" fill="{tint_hex}" opacity="0.85"/>
  <rect x="40" y="40" width="10" height="10" rx="3" fill="{tint_hex}"/>
</svg>""")

        js = f"""
        var p = panels();
        for (var i = 0; i < p.length; i++) {{
            var w = p[i].widgets();
            if (p[i].location == "top") {{
                for (var j = 0; j < w.length; j++) {{
                    if (w[j].type == "luisbocanegra.panel.colorizer") {{
                        w[j].currentConfigGroup = ["General"];
                        w[j].writeConfig("globalSettings", {json.dumps(top_settings)});
                    }}
                }}
            }}
            if (p[i].location == "bottom") {{
                for (var j = 0; j < w.length; j++) {{
                    if (w[j].type == "org.kde.plasma.kickerdash") {{
                        w[j].currentConfigGroup = ["General"];
                        w[j].writeConfig("icon", {json.dumps(lp_path)});
                    }}
                    if (w[j].type == "com.github.mattanis.macosdock") {{
                        w[j].currentConfigGroup = ["General"];
                        w[j].writeConfig("containerBackgroundColor", {json.dumps(dock_hex)});
                        w[j].writeConfig("containerBorderColor", {json.dumps(border_hex)});
                        w[j].writeConfig("blurOpacity", {dock_op / 100.0:.2f});
                        w[j].writeConfig("iconTintEnabled", {str(tint_on).lower()});
                        w[j].writeConfig("iconTintColor", {json.dumps(tint_hex)});
                    }}
                }}
            }}
        }}
        """
        # Update CachyMac Settings' own colors live to match the selected theme
        self.apply_app_theme(bar_hex, dock_hex, is_dark)

        eval_plasma_js(js)
        subprocess.run(["qdbus6", "org.kde.KWin", "/KWin", "reconfigure"], env=env, check=False)
        self.status_lbl.setText(f"Tema applicato: {name}")

    def apply_app_theme(self, bar_hex: str, dock_hex: str, is_dark: bool):
        if is_dark:
            bg = bar_hex
            side = dock_hex
            card = "#16161b" if bar_hex in ("#000000", "#050507") else bar_hex
            border = "rgba(255, 255, 255, 0.14)"
            sel = "rgba(255, 255, 255, 0.14)"
            hover = "rgba(255, 255, 255, 0.07)"
            fg = "#f5f5f7"
            muted = "#98989f"
            track = "rgba(255, 255, 255, 0.18)"
            p_bg = "#ffffff"
            p_fg = "#000000"
        else:
            bg = bar_hex
            side = dock_hex
            card = "#ffffff"
            border = "rgba(0, 0, 0, 0.12)"
            sel = "rgba(0, 0, 0, 0.10)"
            hover = "rgba(0, 0, 0, 0.05)"
            fg = "#111114"
            muted = "#55555c"
            track = "rgba(0, 0, 0, 0.16)"
            p_bg = "#111114"
            p_fg = "#ffffff"

        self.setStyleSheet(f"""
        QMainWindow, QWidget#root {{
            background-color: {bg};
            color: {fg};
            font-family: "Inter", sans-serif;
        }}
        QListWidget#sidebar {{
            background-color: {side};
            border: none;
            border-right: 1px solid {border};
            padding: 14px 10px;
            outline: none;
            font-size: 13px;
        }}
        QListWidget#sidebar::item {{
            padding: 8px 12px;
            border-radius: 7px;
            color: {muted};
            margin-bottom: 2px;
        }}
        QListWidget#sidebar::item:selected {{
            background-color: {sel};
            color: {fg};
            font-weight: 600;
        }}
        QListWidget#sidebar::item:hover:!selected {{
            background-color: {hover};
            color: {fg};
        }}
        QScrollArea, QScrollArea > QWidget > QWidget {{
            background: transparent;
            border: none;
        }}
        QScrollBar:vertical {{ background: transparent; width: 6px; }}
        QScrollBar::handle:vertical {{ background: {track}; border-radius: 3px; min-height: 24px; }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0; }}
        QFrame.card {{
            background-color: {card};
            border: 1px solid {border};
            border-radius: 10px;
        }}
        QLabel.pageTitle {{ font-size: 18px; font-weight: 600; color: {fg}; margin-bottom: 4px; }}
        QLabel.sectionLabel {{ font-size: 11px; font-weight: 600; color: {muted}; text-transform: uppercase; margin-top: 6px; margin-bottom: 2px; }}
        QLabel.rowLabel {{ font-size: 13px; color: {fg}; }}
        QLabel.valueBadge {{ font-size: 12px; color: {muted}; font-weight: 500; min-width: 58px; }}
        QSlider::groove:horizontal {{ height: 3px; background: {track}; border-radius: 2px; }}
        QSlider::sub-page:horizontal {{ background: {fg}; border-radius: 2px; }}
        QSlider::handle:horizontal {{ width: 14px; height: 14px; margin: -6px 0; border-radius: 7px; background: {fg}; border: 1px solid {bg}; }}
        QCheckBox {{ font-size: 13px; color: {fg}; spacing: 10px; }}
        QCheckBox::indicator {{ width: 15px; height: 15px; border-radius: 4px; border: 1px solid {border}; background: {hover}; }}
        QCheckBox::indicator:checked {{ background: {fg}; border-color: {fg}; }}
        QComboBox {{ background-color: {hover}; border: 1px solid {border}; border-radius: 7px; padding: 5px 10px; color: {fg}; font-size: 13px; min-width: 170px; }}
        QPushButton {{ background-color: {hover}; border: 1px solid {border}; border-radius: 7px; padding: 7px 14px; color: {fg}; font-size: 13px; font-weight: 500; }}
        QPushButton:hover {{ background-color: {sel}; }}
        QPushButton#primaryBtn {{ background-color: {p_bg}; border: 1px solid {p_bg}; color: {p_fg}; font-weight: 600; }}
        QPushButton#primaryBtn:hover {{ opacity: 0.9; }}
        """)

    def apply_wallpaper(self):
        name = self.wp_combo.currentText()
        path = os.path.join(WALLPAPERS_DIR, name)
        if not os.path.exists(path):
            QMessageBox.warning(self, "Sfondo", f"File non trovato: {path}")
            return
        env = qdbus_env()
        subprocess.run(["plasma-apply-wallpaperimage", path], env=env, check=False)
        kwrite("kscreenlockerrc", ["Greeter", "Wallpaper", "org.kde.image", "General"], "Image", f"file://{path}")
        self.status_lbl.setText(f"Sfondo applicato: {name}")

    def apply_all(self):
        env = qdbus_env()
        # Animazioni
        kwrite("kdeglobals", "KDE", "AnimationDurationFactor", f"{self.anim_factor.value()/100:.2f}")
        kwrite("kwinrc", "Effect-magiclamp", "AnimationDuration", self.ml_dur.value())
        kwrite("kwinrc", "Effect-scale", "Duration", self.sc_dur.value())
        kwrite("kwinrc", "Effect-scale", "InScale", f"{self.sc_in.value()/100:.2f}")
        kwrite("kwinrc", "Effect-scale", "OutScale", f"{self.sc_out.value()/100:.2f}")
        kwrite("kwinrc", "Effect-slide", "Duration", self.sl_dur.value())
        kwrite("kwinrc", "Effect-slide", "HorizontalGap", self.sl_gap.value())
        kwrite("kwinrc", "Effect-maximize", "Duration", self.mx_dur.value())
        kwrite("kwinrc", "Effect-sheet", "AnimationTime", self.sh_dur.value())
        kwrite("kwinrc", "Effect-slidingpopups", "SlideInTime", self.pop_in.value())
        kwrite("kwinrc", "Effect-slidingpopups", "SlideOutTime", self.pop_out.value())
        kwrite("kwinrc", "Effect-overview", "BlurBackground", str(self.cb_overview_blur.isChecked()).lower())

        for key, cb in [
            ("magiclampEnabled", self.cb_magiclamp),
            ("scaleEnabled", self.cb_scale),
            ("maximizeEnabled", self.cb_maximize),
            ("slideEnabled", self.cb_slide),
            ("slidebackEnabled", self.cb_slideback),
            ("sheetEnabled", self.cb_sheet),
            ("shakecursorEnabled", self.cb_shake),
            ("overviewEnabled", self.cb_overview),
            ("windowviewEnabled", self.cb_windowview),
            ("blurEnabled", self.cb_blur),
            ("contrastEnabled", self.cb_contrast),
            ("translucencyEnabled", self.cb_translucency),
            ("kwin4_effect_shapecornersEnabled", self.cb_corners),
        ]:
            kwrite("kwinrc", "Plugins", key, str(cb.isChecked()).lower())

        # Finestre & Vetro
        kwrite("kwinrc", "Round-Corners", "Size", self.rc_size.value())
        kwrite("kwinrc", "Round-Corners", "InactiveCornerRadius", self.rc_size.value())
        kwrite("kwinrc", "Round-Corners", "ActiveOutlineAlpha", self.rc_alpha.value())
        kwrite("kwinrc", "Round-Corners", "InactiveOutlineAlpha", self.rc_ialpha.value())
        kwrite("kwinrc", "Round-Corners", "OutlineThickness", self.rc_thick.value())
        kwrite("kwinrc", "Round-Corners", "InactiveOutlineThickness", self.rc_thick.value())
        kwrite("kwinrc", "Round-Corners", "DisableRoundMaximize", str(self.cb_no_round_max.isChecked()).lower())
        kwrite("kwinrc", "Round-Corners", "DisableRoundTile", str(self.cb_no_round_tile.isChecked()).lower())
        kwrite("kwinrc", "Effect-blur", "BlurStrength", self.blur_str.value())
        kwrite("kwinrc", "Effect-blur", "NoiseStrength", self.noise_str.value())
        kwrite("kwinrc", "Effect-contrast", "Saturation", f"{self.ct_sat.value()/100:.2f}")
        kwrite("kwinrc", "Effect-contrast", "Contrast", f"{self.ct_con.value()/100:.2f}")
        kwrite("kwinrc", "Effect-contrast", "Intensity", f"{self.ct_int.value()/100:.2f}")
        kwrite("kwinrc", "Effect-translucency", "MoveResize", self.tr_move.value())
        kwrite("kwinrc", "Effect-translucency", "Inactive", self.tr_inact.value())

        if self.btn_side.data() == "left":
            kwrite("kwinrc", "org.kde.kdecoration2", "ButtonsOnLeft", "XIA")
            kwrite("kwinrc", "org.kde.kdecoration2", "ButtonsOnRight", "")
            gtk_layout = "close,minimize,maximize:"
        else:
            kwrite("kwinrc", "org.kde.kdecoration2", "ButtonsOnLeft", "")
            kwrite("kwinrc", "org.kde.kdecoration2", "ButtonsOnRight", "IAX")
            gtk_layout = ":minimize,maximize,close"
        kwrite("kwinrc", "org.kde.kdecoration2", "library", "org.kde.kwin.aurorae")
        kwrite("kwinrc", "org.kde.kdecoration2", "theme", "__aurorae__svg__WhiteSurLiquid-dark")
        kwrite("kwinrc", "Windows", "Placement", self.win_place.data())
        kwrite("kwinrc", "TabBox", "LayoutName", self.tabbox_layout.data())
        kwrite("kwinrc", "Windows", "BorderSnapZone", self.snap_border.value())
        kwrite("kwinrc", "Windows", "WindowSnapZone", self.snap_win.value())

        # Angoli & Desktop
        kwrite("kwinrc", "ElectricBorders", "TopLeft", self.hc_tl.data())
        kwrite("kwinrc", "ElectricBorders", "TopRight", self.hc_tr.data())
        kwrite("kwinrc", "ElectricBorders", "BottomLeft", self.hc_bl.data())
        kwrite("kwinrc", "ElectricBorders", "BottomRight", self.hc_br.data())
        kwrite("kwinrc", "Windows", "ElectricBorderDelay", self.hc_delay.value())
        kwrite("kwinrc", "Desktops", "Number", self.desk_num.value())
        kwrite("kwinrc", "Windows", "RollOverDesktops", str(self.cb_rollover.isChecked()).lower())
        kwrite("kwinrc", "Windows", "BorderlessMaximizedWindows", str(self.cb_borderless_max.isChecked()).lower())

        # Spotlight & Notifiche
        kwrite("krunnerrc", "General", "FreeFloating", str(self.cb_kr_float.isChecked()).lower())
        kwrite("krunnerrc", "General", "RetainPriorSearch", str(self.cb_kr_retain.isChecked()).lower())
        kwrite("krunnerrc", "Plugins", "calculatorEnabled", str(self.cb_kr_calc.isChecked()).lower())
        kwrite("krunnerrc", "Plugins", "converterEnabled", str(self.cb_kr_conv.isChecked()).lower())
        kwrite("krunnerrc", "Plugins", "placesEnabled", str(self.cb_kr_places.isChecked()).lower())
        kwrite("krunnerrc", "Plugins", "recentdocumentsEnabled", str(self.cb_kr_recent.isChecked()).lower())
        kwrite("plasmanotifyrc", "Notifications", "PopupPosition", self.notif_pos.data())
        kwrite("plasmanotifyrc", "Notifications", "PopupTimeout", self.notif_timeout.value() * 1000)
        kwrite("kscreenlockerrc", "Daemon", "Timeout", self.lock_timeout.value())

        # App & Comportamento
        kwrite("kdeglobals", "KDE", "SingleClick", str(not self.cb_double_click.isChecked()).lower())
        kwrite("kdeglobals", "KDE", "ShowIconsOnPushButtons", str(self.cb_btn_icons.isChecked()).lower())
        kwrite("kdeglobals", "KDE", "ScrollbarLeftClickNavigatesByPage", str(not self.cb_sb_jump.isChecked()).lower())
        kwrite("dolphinrc", "IconsMode", "IconSize", self.dolphin_icon.value())
        kwrite("dolphinrc", "IconsMode", "PreviewSize", self.dolphin_icon.value())
        kwrite("dolphinrc", "DetailsMode", "FoldersFirst", str(self.cb_d_folders.isChecked()).lower())
        kwrite("dolphinrc", "General", "RememberOpenedTabs", str(self.cb_d_tabs.isChecked()).lower())
        kwrite("dolphinrc", "MainWindow", "MenuBar", "Disabled" if self.cb_d_menubar.isChecked() else "Enabled")
        kwrite("spectaclerc", "General", "copyImageToClipboard", str(self.cb_sp_clip.isChecked()).lower())
        kwrite("spectaclerc", "General", "autoSaveImage", str(self.cb_sp_save.isChecked()).lower())

        # GTK & Mouse/Cursore
        cur_theme = self.cursor_theme.data()
        cur_size = self.cursor_size.value()
        kwrite("kcminputrc", "Mouse", "cursorTheme", cur_theme)
        kwrite("kcminputrc", "Mouse", "cursorSize", cur_size)
        kwrite("kcminputrc", "Mouse", "XLbInptPointerAcceleration", f"{self.mouse_accel.value()/100:.2f}")
        kwrite("kcminputrc", "Mouse", "XLbInptNaturalScroll", str(self.cb_natural_scroll.isChecked()).lower())
        kwrite("kcminputrc", "Mouse", "XLbInptAccelProfileFlat", str(self.cb_flat_accel.isChecked()).lower())
        kwrite("kcminputrc", "Mouse", "XLbInptLeftHanded", str(self.cb_left_handed.isChecked()).lower())

        for d in [os.path.join(HOME, ".icons/default"), os.path.join(HOME, ".local/share/icons/default")]:
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "index.theme"), "w", encoding="utf-8") as f:
                f.write(f"[Icon Theme]\nName=Default\nComment=Default Cursor Theme\nInherits={cur_theme}\n")
        env_dir = os.path.join(HOME, ".config/plasma-workspace/env")
        os.makedirs(env_dir, exist_ok=True)
        with open(os.path.join(env_dir, "cursor.sh"), "w", encoding="utf-8") as f:
            f.write(f"export XCURSOR_THEME={cur_theme}\nexport XCURSOR_SIZE={cur_size}\n")
        subprocess.run(["plasma-apply-cursortheme", cur_theme, "--size", str(cur_size)], env=env, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        for f in [os.path.join(HOME, ".config/gtk-3.0/settings.ini"), os.path.join(HOME, ".config/gtk-4.0/settings.ini")]:
            kwrite(f, "Settings", "gtk-decoration-layout", gtk_layout)
            kwrite(f, "Settings", "gtk-overlay-scrolling", str(self.cb_gtk_overlay.isChecked()).lower())
            kwrite(f, "Settings", "gtk-cursor-theme-name", cur_theme)
            kwrite(f, "Settings", "gtk-cursor-theme-size", cur_size)
        subprocess.run(["gsettings", "set", "org.gnome.desktop.wm.preferences", "button-layout", gtk_layout], env=env, check=False)
        subprocess.run(["gsettings", "set", "org.gnome.desktop.interface", "cursor-theme", cur_theme], env=env, check=False)
        subprocess.run(["gsettings", "set", "org.gnome.desktop.interface", "cursor-size", str(cur_size)], env=env, check=False)

        # Konsole
        write_konsole_opacity(self.kon_opacity.value() / 100.0)
        kwrite(KONSOLE_PROFILE, "General", "TerminalMargin", self.kon_margin.value())
        kwrite(KONSOLE_PROFILE, "Cursor Options", "CursorShape", self.kon_cursor.data())
        kwrite(KONSOLE_PROFILE, "Cursor Options", "BlinkingCursorEnabled", str(self.cb_kon_blink.isChecked()).lower())

        # Dock & Top Bar
        top_settings = json.dumps({
            "nativePanel": {
                "background": {"enabled": False, "opacity": 1.0, "shadow": False},
                "floatingDialogs": self.cb_top_float.isChecked(),
                "fillAreaOnDeFloat": False,
                "screenEdgeMargin": 6 if self.cb_top_float.isChecked() else 0,
            },
            "panel": {
                "normal": {
                    "enabled": True,
                    "blurBehind": True,
                    "backgroundColor": {"enabled": True, "sourceType": 0, "custom": "#121216", "alpha": round(self.top_alpha.value() / 100.0, 2)},
                    "foregroundColor": {"enabled": True, "sourceType": 0, "custom": "#ffffff", "alpha": 1.0},
                    "radius": {"enabled": self.top_radius.value() > 0, "corner": {"topLeft": self.top_radius.value(), "topRight": self.top_radius.value(), "bottomLeft": self.top_radius.value(), "bottomRight": self.top_radius.value()}},
                    "margin": {"enabled": self.cb_top_float.isChecked(), "side": {"left": 10, "right": 10, "top": 6, "bottom": 0}},
                    "padding": {"enabled": True, "side": {"left": 12, "right": 12, "top": 0, "bottom": 0}},
                    "border": {"enabled": self.top_border.value() > 0, "width": 1, "color": {"enabled": True, "sourceType": 0, "custom": "#ffffff", "alpha": round(self.top_border.value() / 100.0, 2)}},
                    "shadow": {"background": {"enabled": self.top_shadow.value() > 0, "size": self.top_shadow.value(), "xOffset": 0, "yOffset": 4, "color": {"enabled": True, "sourceType": 0, "custom": "#000000", "alpha": 0.50}}},
                }
            },
            "widgets": {
                "hovered": {
                    "enabled": True,
                    "backgroundColor": {"enabled": True, "sourceType": 0, "custom": "#ffffff", "alpha": round(self.top_hover.value() / 100.0, 2)},
                    "radius": {"enabled": True, "corner": {"topLeft": 8, "topRight": 8, "bottomLeft": 8, "bottomRight": 8}},
                }
            },
            "trayWidgets": {"customCellSizeEnabled": False},
        })

        js = f"""
        var p = panels();
        for (var i = 0; i < p.length; i++) {{
            var w = p[i].widgets();
            if (p[i].location == "bottom") {{
                p[i].height = {self.dock_height.value()};
                p[i].hiding = {json.dumps(self.dock_hiding.data())};
                for (var j = 0; j < w.length; j++) {{
                    if (w[j].type == "com.github.mattanis.macosdock") {{
                        w[j].currentConfigGroup = ["General"];
                        w[j].writeConfig("zoomEnabled", {str(self.cb_dock_zoom.isChecked()).lower()});
                        w[j].writeConfig("zoomMultiplier", {self.dock_zoom.value()/100:.2f});
                        w[j].writeConfig("zoomBlastRadius", {self.dock_blast.value()});
                        w[j].writeConfig("iconSize", {self.dock_size.value()});
                        w[j].writeConfig("iconSpacing", {self.dock_spacing.value()});
                        w[j].writeConfig("horizontalPadding", {self.dock_pad.value()});
                        w[j].writeConfig("hoverElevation", {self.dock_elev.value()});
                        w[j].writeConfig("blurOpacity", {self.dock_blur_op.value()/100:.2f});
                        w[j].writeConfig("blurSaturation", {self.dock_blur_sat.value()/100:.2f});
                        w[j].writeConfig("indicateAudioStreams", {str(self.cb_dock_audio.isChecked()).lower()});
                        w[j].writeConfig("iconTintEnabled", {str(self.cb_dock_tint.isChecked()).lower()});
                    }}
                }}
            }}
            if (p[i].location == "top") {{
                p[i].height = {self.top_height.value()};
                p[i].floating = {str(self.cb_top_float.isChecked()).lower()};
                for (var j = 0; j < w.length; j++) {{
                    if (w[j].type == "luisbocanegra.panel.colorizer") {{
                        w[j].currentConfigGroup = ["General"];
                        w[j].writeConfig("globalSettings", {json.dumps(top_settings)});
                    }}
                    if (w[j].type == "org.kde.plasma.digitalclock") {{
                        w[j].currentConfigGroup = ["Appearance"];
                        w[j].writeConfig("showDate", {str(self.cb_top_date.isChecked()).lower()});
                        w[j].writeConfig("use24hFormat", {2 if self.cb_top_24h.isChecked() else 1});
                    }}
                }}
            }}
        }}
        """
        eval_plasma_js(js)

        subprocess.run(["qdbus6", "org.kde.KWin", "/KWin", "reconfigure"], env=env, check=False)
        for eff_name, enabled in [
            ("magiclamp", self.cb_magiclamp.isChecked()),
            ("scale", self.cb_scale.isChecked()),
            ("maximize", self.cb_maximize.isChecked()),
            ("slide", self.cb_slide.isChecked()),
            ("slideback", self.cb_slideback.isChecked()),
            ("sheet", self.cb_sheet.isChecked()),
            ("shakecursor", self.cb_shake.isChecked()),
            ("overview", self.cb_overview.isChecked()),
            ("windowview", self.cb_windowview.isChecked()),
            ("blur", self.cb_blur.isChecked()),
            ("contrast", self.cb_contrast.isChecked()),
            ("translucency", self.cb_translucency.isChecked()),
            ("kwin4_effect_shapecorners", self.cb_corners.isChecked()),
        ]:
            subprocess.run(["qdbus6", "org.kde.KWin", "/Effects", "org.kde.kwin.Effects.unloadEffect", eff_name], env=env, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if enabled:
                subprocess.run(["qdbus6", "org.kde.KWin", "/Effects", "org.kde.kwin.Effects.loadEffect", eff_name], env=env, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        save_state({
            "dock_zoom_enabled": self.cb_dock_zoom.isChecked(),
            "dock_zoom": self.dock_zoom.value(),
            "dock_blast": self.dock_blast.value(),
            "dock_size": self.dock_size.value(),
            "dock_spacing": self.dock_spacing.value(),
            "dock_pad": self.dock_pad.value(),
            "dock_elev": self.dock_elev.value(),
            "dock_height": self.dock_height.value(),
            "dock_blur_op": self.dock_blur_op.value(),
            "dock_blur_sat": self.dock_blur_sat.value(),
            "dock_hiding": self.dock_hiding.data(),
            "dock_audio": self.cb_dock_audio.isChecked(),
            "top_float": self.cb_top_float.isChecked(),
            "top_height": self.top_height.value(),
            "top_alpha": self.top_alpha.value(),
            "top_radius": self.top_radius.value(),
            "top_border": self.top_border.value(),
            "top_shadow": self.top_shadow.value(),
            "top_hover": self.top_hover.value(),
            "top_date": self.cb_top_date.isChecked(),
            "top_24h": self.cb_top_24h.isChecked(),
        })

        self.status_lbl.setText("Applicato.")

    def reset_defaults(self):
        self.anim_factor.setValue(96)
        self.ml_dur.setValue(330)
        self.sc_dur.setValue(260)
        self.sc_in.setValue(75)
        self.sc_out.setValue(75)
        self.sl_dur.setValue(280)
        self.sl_gap.setValue(45)
        self.mx_dur.setValue(250)
        self.sh_dur.setValue(280)
        self.pop_in.setValue(220)
        self.pop_out.setValue(180)
        for cb in [self.cb_magiclamp, self.cb_scale, self.cb_maximize, self.cb_slide, self.cb_slideback, self.cb_sheet, self.cb_shake, self.cb_overview, self.cb_windowview, self.cb_overview_blur]:
            cb.setChecked(True)
        self.cb_corners.setChecked(True)
        self.cb_no_round_max.setChecked(True)
        self.cb_no_round_tile.setChecked(True)
        self.rc_size.setValue(14)
        self.rc_alpha.setValue(120)
        self.rc_ialpha.setValue(45)
        self.rc_thick.setValue(1)
        self.cb_blur.setChecked(True)
        self.blur_str.setValue(15)
        self.noise_str.setValue(2)
        self.cb_contrast.setChecked(True)
        self.ct_sat.setValue(132)
        self.ct_con.setValue(118)
        self.ct_int.setValue(112)
        self.cb_translucency.setChecked(True)
        self.tr_move.setValue(92)
        self.tr_inact.setValue(96)
        self.btn_side.setData("right")
        self.win_place.setData("Centered")
        self.tabbox_layout.setData("big_icons")
        self.snap_border.setValue(12)
        self.snap_win.setValue(12)
        self.cb_dock_zoom.setChecked(True)
        self.dock_zoom.setValue(172)
        self.dock_blast.setValue(3)
        self.dock_size.setValue(48)
        self.dock_spacing.setValue(8)
        self.dock_pad.setValue(12)
        self.dock_elev.setValue(8)
        self.dock_height.setValue(92)
        self.dock_blur_op.setValue(38)
        self.dock_blur_sat.setValue(170)
        self.dock_hiding.setData("dodgewindows")
        self.cb_dock_audio.setChecked(True)
        self.cb_top_float.setChecked(True)
        self.top_height.setValue(34)
        self.top_alpha.setValue(36)
        self.top_radius.setValue(16)
        self.top_border.setValue(32)
        self.top_shadow.setValue(20)
        self.top_hover.setValue(22)
        self.cb_top_date.setChecked(True)
        self.cb_top_24h.setChecked(True)
        self.hc_tl.setData("WindowView")
        self.hc_tr.setData("Overview")
        self.hc_bl.setData("None")
        self.hc_br.setData("ShowDesktop")
        self.hc_delay.setValue(150)
        self.desk_num.setValue(3)
        self.cb_rollover.setChecked(True)
        self.cb_borderless_max.setChecked(False)
        self.cb_kr_float.setChecked(True)
        self.cb_kr_retain.setChecked(False)
        self.cb_kr_calc.setChecked(True)
        self.cb_kr_conv.setChecked(True)
        self.cb_kr_places.setChecked(True)
        self.cb_kr_recent.setChecked(True)
        self.notif_pos.setData("TopRight")
        self.notif_timeout.setValue(4)
        self.lock_timeout.setValue(10)
        self.cb_double_click.setChecked(True)
        self.cb_btn_icons.setChecked(False)
        self.cb_sb_jump.setChecked(True)
        self.cb_gtk_overlay.setChecked(True)
        self.dolphin_icon.setValue(68)
        self.cb_d_folders.setChecked(True)
        self.cb_d_tabs.setChecked(True)
        self.cb_d_menubar.setChecked(True)
        self.cb_sp_clip.setChecked(True)
        self.cb_sp_save.setChecked(True)
        self.kon_opacity.setValue(72)
        self.kon_margin.setValue(12)
        self.kon_cursor.setData("2")
        self.cb_kon_blink.setChecked(True)
        self.cursor_theme.setData("macOS")
        self.cursor_size.setValue(24)
        self.mouse_accel.setValue(0)
        self.cb_natural_scroll.setChecked(True)
        self.cb_flat_accel.setChecked(False)
        self.cb_left_handed.setChecked(False)
        self.apply_all()
        self.status_lbl.setText("Default ripristinati.")

    def restart_plasmashell(self):
        env = qdbus_env()
        subprocess.run(["systemctl", "--user", "reset-failed", "plasma-plasmashell.service"], env=env, check=False)
        subprocess.Popen(["systemctl", "--user", "restart", "plasma-plasmashell.service"], env=env)
        self.status_lbl.setText("Riavvio Plasma...")


def main():
    app = QApplication(sys.argv)
    app.setFont(QFont("Inter", 10))
    win = CachyMacSettings()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
