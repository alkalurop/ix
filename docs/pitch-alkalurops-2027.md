# Alkalurops Pitch 2027 — slide copy (canonical)

Edit here or in Figma; deck file: Alkalurops Pitch 2027 (Figma Slides).  
Figma AI does not sync with Cursor — paste from this file or use per-slide **speaker notes** in the deck.

---

## Slide 1 — Title

**Title:** Alkalurops  
**Subtitle:** Real-time visual instruments for live music

---

## Slide 2 — The gap

**H2:** Live rooms run on glue work  
**H3:** Libraries, stems, and lighting still don't talk to each other

- Promoters and production juggle Apple Music, Traktor, Rekordbox, stem files, and PARs / DMX — mostly by hand, mostly overnight.
- No single overnight pass: playlists drift, stems lag the crate, lights don't track energy and tempo the way the room feels it.
- We're building the automation layer — tested on working DJ setups, aimed at bigger stages and house systems.

---

## Slide 3 — BABYLON

**H2:** BABYLON  
**H3:** One overnight run for a library that's ready to play

- BABYLON is the macro: library hygiene, daily CRATER, optional STEMIT stem batches — one screen, decks close safely when configured.
- Less time renaming, relinking, and rebuilding playlists before the gig.
- Same engine scales toward venue libraries and touring crates — batch jobs, reports, status.

---

## Slide 4 — Shipped today

**H2:** Shipped on GitHub today  
**H3:** ix + stems — the spine venues and artists can inspect and extend

- CRATER — daily library sync across Music, Traktor, Rekordbox; genre playlists, acapellas, capture hygiene.
- STEMIT — overnight stem factory → `.stem.m4a` and deck-ready vocal/instrumental siblings.
- crate — one audio tree and shared path rules; CRATER and STEMIT use the same spine.

---

## Slide 5 — Open core, small apps

**H2:** Open core, small apps  
**H3:** Free pipeline on GitHub · Mac helpers under $10 one-time, to start

- Operators buy thin apps (folder drop, queue stems, trigger BABYLON) — not monthly SaaS.
- Developers keep the Apache stack for custom venue workflows.
- Next: STEMIT Droplet — drop a folder, queue stems, walk away.
- More batch tools as venues adopt the spine.

---

## Slide 6 — emc²

**H2:** emc²  
**H3:** Vibe lighting prototype — wedge on the crate, target the room

- emc² turns what's playing into light: audio from the rig → USB DMX / PAR control.
- Emc2Panel (Xcode) is the operator surface for live looks without a full lighting desk every night.
- Prototyped on club and mobile rigs; direction is house lighting and larger canvases via ix Floor.

---

## Slide 7 — OSC

**H2:** OSC — music talks to lights and visuals  
**H3:** Open Sound Control · simple messages on your show laptop

- OSC = lightweight UDP messages (tempo, energy, color, beat phase) — MIDI's flexible cousin for show tech.
- Bound to `127.0.0.1`: no cloud, fits FOH and backstage networks you control.
- Lighting, panels, and future Floor visuals subscribe to the same bus — one music truth, many outputs.

---

## Slide 8 — Roadmap

**H2:** Vibe lighting roadmap  
**H3:** Today's PARs → tomorrow's Floor

- Lighting now — mixer / BlackHole audio → emc² → DMX (room-sized looks first).
- Vibe app (Xcode) — color and mood driven by the set in Emc2Panel.
- ARKit — crowd mood → RGB on the same OSC stream; ix Floor scales to large stages and Sphere-class canvases.

---

## Slide 9 — Close

**H2:** Alkalurops  
**H3:** Library automation · vibe lighting · open core

- Built: BABYLON · CRATER · STEMIT · emc² · Emc2Panel — GitHub and real sets.
- Prove on working crates and club rigs; deploy to venues and large-scale visuals on OSC + ix Floor.
- alkalurops.org · ixamal on GitHub