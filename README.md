# CachyMac 26.2 (Liquid Glass)

Bootable CachyOS / Arch Linux Live ISO pre-configured with a complete **macOS Tahoe (Liquid Glass)** desktop experience on KDE Plasma 6 (Wayland).

## Included Customizations
- **Theme & Glass:** `WhiteSurLiquid-dark`, `Kvantum` (`WhiteSurLiquidDark`), and `KDE-Rounded-Corners` (`14px` on all 4 window corners + glass rim).
- **Dock & Menu Bar:** Animated macOS Dock (`plasma-macos-dock` with `1.65x` parabolic zoom), Launchpad, Trash, and floating Liquid Glass Top Bar (`Panel Colorizer`) with Apple logo, Global Menu, and Spotlight (`Super + Space`).
- **Animations & Hot Corners:** Magic Lamp (`magiclamp`), Scale, Maximize, Slide (3 Spaces), Sheet, Blur, Translucency, Shake Cursor, and 3 Hot Corners (Exposé, Mission Control, Show Desktop).
- **Typography & Apps:** `Inter 4.1`, `JetBrains Mono`, `WhiteSur-dark` icons, `WhiteSur-cursors`, SDDM `WhiteSur` login screen, `fastfetch` (`CachyMac 26.2`), Dolphin (Finder), and Konsole (`macOS-Dark`).
- **Clean Live Environment:** No personal user data or third-party user apps included.
  - **Live user:** `live` / **Password:** `live`

## How to Assemble the `.iso`
Because GitHub Releases has a 2 GB per-file limit, the ISO is split into 2 parts (`part0` + `part1`). Download both parts from the **Releases** page and merge them:

### Linux / macOS
```bash
cat CachyMac-26.2-x86_64.iso.part0 CachyMac-26.2-x86_64.iso.part1 > CachyMac-26.2-x86_64.iso
sha256sum -c SHA256SUMS.txt
```

### Windows (CMD)
```cmd
copy /b CachyMac-26.2-x86_64.iso.part0 + CachyMac-26.2-x86_64.iso.part1 CachyMac-26.2-x86_64.iso
```
