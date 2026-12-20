# Emberlog

**Stats, drop rates, leveling pace and session history from your Monsters & Memories Ledger.**

**Try it:** https://noodle-face.github.io/emberlog/ (beta)

Emberlog is a single web page. Open it, choose or drag in your game's **Monsters and Memories** folder, and it reads the
Ledger files the game writes. There's nothing to install, and it works on Windows and Linux.

## Your data stays on your computer
Your browser reads the files on your machine. Nothing is uploaded, and Emberlog has no server, accounts or tracking.
It keeps a copy of what you've loaded in your browser, so your history outlasts the game's own cleanup (the game keeps
only about 30 days). Clear it any time from **Data → Clear All Data**.

## Where is my Ledger?
- **Windows:** `C:\Users\<you>\AppData\LocalLow\Niche Worlds Cult\Monsters and Memories`
  (AppData is hidden: paste `%USERPROFILE%\AppData\LocalLow\Niche Worlds Cult` into the folder picker's address bar)
- **Linux (Proton / Wine):** `<wine prefix>/drive_c/users/steamuser/AppData/LocalLow/Niche Worlds Cult/Monsters and Memories`

**Brave users:** the Choose Folder button is turned off in Brave by default. Drag the folder onto the page instead.

## What you get
Overview, leveling (including hell levels), loot and coin, drop rates, farming, items, group play and loot splits,
sessions and a play calendar, a quest timeline from your NPC journals, your character's story and a bestiary, records, a per-character comparison, and a searchable event log.

## Feedback
This is a beta. Bugs, ideas and wrong zone names are all welcome in
[Issues](https://github.com/Noodle-face/emberlog/issues).

## Building
The source is `src/emberlog.html`. Run `python3 build.py` to write `docs/index.html` (the Cinzel font is embedded, so
the page loads nothing from the internet). GitHub Pages serves the `docs/` folder.

---
Fan-made and not affiliated with Niche Worlds Cult. The Cinzel font is licensed under the
[SIL Open Font License](src/fonts/OFL.txt).
