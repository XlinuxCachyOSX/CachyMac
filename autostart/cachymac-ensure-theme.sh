#!/usr/bin/env bash
kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key library org.kde.kwin.aurorae
kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key theme __aurorae__svg__WhiteSurLiquid-dark
kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key BorderSize None
kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key BorderSizeAuto false
kwriteconfig6 --file plasmashellrc --group PlasmaViews --group "Panel 26" --key floating 0
kwriteconfig6 --file plasmashellrc --group PlasmaViews --group "Panel 26" --group Defaults --key thickness 36
qdbus6 org.kde.KWin /KWin reconfigure >/dev/null 2>&1 || true
