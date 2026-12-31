<p align="center">
  <img src="./assets/cachymac-banner.png" alt="CachyMac 26.4 Banner" width="100%" />
</p>

# CachyMac 26.4 (Liquid Glass)

Bootable CachyOS / Arch Linux Live ISO pre-configured with a complete **Liquid Glass** desktop experience on KDE Plasma 6 (Wayland), featuring CachyMac's own minimalist vector branding.

## Included Customizations
- **Original Branding:** Custom CachyMac vector logo (`assets/cachymac-logo.svg` in the top bar) and banner (`assets/cachymac-banner.png`).
- **Theme & Glass:** `WhiteSurLiquid-dark`, `Kvantum` (`WhiteSurLiquidDark`), and `KDE-Rounded-Corners` (`14px` on all 4 window corners + glass rim).
- **23 Live Themes & Tinted Icons:** Instant theme switching with dynamic `CachyMacActive.colors`, dynamic Kvantum translucency, **27 `WhiteSur` icon variants**, `GE.Colorize` tinted Dock icons, and dynamic tinted Launchpad SVG.
- **Dock & Menu Bar:** Animated Dock (`plasma-macos-dock` with parabolic zoom & elevation), Launchpad, Trash, and floating Liquid Glass Top Bar (`Panel Colorizer` + `python-dbus`) with CachyMac logo, Global Menu, and Spotlight (`Super + Space`).
- **Animations & Hot Corners:** Magic Lamp (`magiclamp`, `330ms`), Scale (`260ms`), Maximize (`250ms`), Slide (`280ms`, 3 Spaces), Slideback, Sheet, Blur (`15`), Vibrancy (`Saturation 1.32`), Translucency, Shake Cursor, and 3 Hot Corners (Exposé, Mission Control, Show Desktop).
- **Typography, Cursors & Wallpapers:** `Inter 4.1`, `JetBrains Mono`, `apple_cursor` (`macOS`), **12 4K wallpapers**, SDDM `WhiteSur` login screen, and `fastfetch` (`CachyMac 26.4 (Liquid Glass)`).
- **CachyMac Settings App (`cachymac-settings/`):** Pure-black minimal PySide6/Qt6 settings app with **9 sections (23 Themes + 75+ live controls)**, live app theming, Mouse settings, persistent state (`~/.config/cachymac-settings.json`), `Ripristina default`, and `reset-failed` Plasma restart fix.
- **Clean Live Environment:** No personal user data or third-party user apps included.
  - **Live user:** `live` / **Password:** `live`

## Install `CachyMac Settings` Manually
Requires `pyside6` and `python-dbus` (on Arch/CachyOS: `sudo pacman -S pyside6 python-dbus`):
```bash
install -Dm755 cachymac-settings/cachymac-settings.py ~/.local/bin/cachymac-settings.py
install -Dm644 cachymac-settings/cachymac-settings.desktop ~/.local/share/applications/cachymac-settings.desktop
sed -i "s|Exec=cachymac-settings.py|Exec=$HOME/.local/bin/cachymac-settings.py|" ~/.local/share/applications/cachymac-settings.desktop
update-desktop-database ~/.local/share/applications/
```

## How to Assemble the `.iso`
Because GitHub Releases has a 2 GB per-file limit, the ISO is split into 2 parts (`part0` + `part1`). Download **both** parts (and `SHA256SUMS.txt`) from the **Releases** page into the same folder, open a terminal **inside that folder**, and merge them:

### Linux / macOS
```bash
cd ~/Downloads   # or ~/Scaricati
cat CachyMac-26.4-x86_64.iso.part0 CachyMac-26.4-x86_64.iso.part1 > CachyMac-26.4-x86_64.iso
sha256sum -c SHA256SUMS.txt
```

### Windows (CMD)
```cmd
cd %USERPROFILE%\Downloads
copy /b CachyMac-26.4-x86_64.iso.part0 + CachyMac-26.4-x86_64.iso.part1 CachyMac-26.4-x86_64.iso
```

### Windows (PowerShell)
```powershell
cd $HOME\Downloads
cmd /c "copy /b CachyMac-26.4-x86_64.iso.part0 + CachyMac-26.4-x86_64.iso.part1 CachyMac-26.4-x86_64.iso"
```

## Legal & Trademarks
- **Disclaimer:** **CachyMac** is an unofficial, independent open-source Linux spin and is **not affiliated with, endorsed by, or sponsored by Apple Inc. or the CachyOS team**.
- **No Proprietary Software:** Contains no proprietary Apple software or macOS binaries; it runs Linux + KDE Plasma 6 with open-source theming (`WhiteSur`, `KDE-Rounded-Corners`, `Panel Colorizer`, `plasma-macos-dock`, `Inter`, `JetBrains Mono`).
- See [LEGAL.md](./LEGAL.md) and [LICENSE](./LICENSE) for full trademark notices, third-party credits, and GPL-3.0 license details.

## Supporta il progetto / Support

CachyMac is completely free and open-source (GPL-3.0). If you enjoy it and want to support development, you can leave a voluntary donation via PayPal:

[![Donate with PayPal](https://img.shields.io/badge/Donate-PayPal-0070ba?style=for-the-badge&logo=paypal&logoColor=white)](https://www.paypal.com/donate/?business=ilprogamer1233dd%40gmail.com&no_recurring=0&currency_code=EUR)
