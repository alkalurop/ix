# Alkalurops — Licensed Libraries and Build

*Workspace source for pitch / compliance. ix repo implements BABYLON; this doc names what we depend on and how we build.*

---

## What BABYLON is

**BABYLON** = optional library hygiene → optional **STEMIT** stem budget → **CRATER** daily pass. Not one library; three pipelines orchestrated by `ix_crate babylon` / `crater`.

---

## Licensed & external libraries (by pipeline)

### CRATER — identity, playlists, decks (no stem ML)

| Source | Use |
| --- | --- |
| **Filename + file tags** | First identity pass |
| **mutagen** (GPL-2.0+) | Tag read/write on `.mp3` / `.m4a`; not `.stem.m4a` |
| **Music.app + iTunes library XML** | Crate of record, GENRES playlists |
| **iTunes Search + Deezer** | Catalog match (title + duration) in `music-fix` |
| **MusicBrainz** | Recording metadata; acapella follow-up; API rate limits |
| **AcoustID / Chromaprint (`fpcalc`)** | Audio fingerprint before/alongside Shazam |
| **Shazam** | `shazamio` / optional `songrec` (opt-in; unofficial API); product path **ShazamKit** (Apple) for App Store |
| **Ollama** (`qwen2.5:7b`, loopback) | Last-resort tagging / play patterns; optional CRATER `FOLLOW` |
| **Mixed In Key** (`Collection11.mikdb`) | Read-only; cues, energy, key → Rekordbox / Traktor |
| **Traktor NML + Rekordbox XML** | Playlist bridge, STEMIT crates, MiK mirror, xml-prune |
| **AppleScript** | Music.app genre/playlist writes |

**License posture (apps):** AcoustID, MusicBrainz, and Shazam lookup features are **non-commercial / restricted** in our bizdev notes — **Crate ID–style identify stays free**; paid Mac apps are **convenience wrappers** (Droplet, CRATER runner), not resale of lookup data.

### STEMIT — separation (only when BABYLON `BUDGET > 0`)

| Source | Use |
| --- | --- |
| **[python-audio-separator](https://github.com/nomadkaraoke/python-audio-separator)** | CLI orchestration |
| **PyTorch** (MPS on Apple Silicon) | Inference |
| **Mel-Band-RoFormer** (Kimberley Jensen) | Vocal/instrumental pair — `mel_vocals_bs_others` |
| **BS-RoFormer** (ZFTurbo checkpoint) | Four-stem `.stem.m4a` (drums/bass/other/vocals) |
| **MP4Box / gpac** | NI-style stem container mux |
| **NUO-STEMS** (Alex / DJ NUO) | **Licensed reference product** on our Mac — algorithm/workflow benchmark, **not** a runtime dependency |

**Parked:** MDX23C / DrumSep BS-RoFormer kit split (second pass on drums) — TODO, not default BABYLON.

### Not part of BABYLON

Unreal, ComfyUI, Sphere-scale gfx, emc² DMX, ARKit — separate product lines.

### Our open repos (platform)

| Repo | License | Role |
| --- | --- | --- |
| **ixamal/ix** | Apache-2.0 | CRATER, BABYLON, crate toolkit |
| **ixamal/stems** | Apache-2.0 | STEMIT factory |
| **ixamal/grid**, **blackhole**, **emc2**, etc. | per repo | Adjacent rigs |

---

## How we build (AI-assisted development)

We use commercial AI coding tools **as assistants** on a **human-owned codebase**. Commits are authored by David; agents do not ship to production without review.

| Tool | Role |
| --- | --- |
| **Cursor** | Primary IDE; repo-aware edits; MCP to Figma, Google Docs, ComfyUI, git; local scripts run on the Mac (`127.0.0.1` only for services). |
| **Grok** (in Cursor) | Fast iteration, search, and copy passes; paired with project rules in `.cursor/rules`. |
| **Claude Opus** (in Cursor) | Deeper refactors, multi-repo tasks, subagent review when requested. |

**What AI does not replace:** live booth testing, Traktor/Rekordbox reload discipline, stem quality judgment vs NUO reference, Apple notarization, and venue-scale gfx ops.

**Secrets:** No API keys, MCP configs, or absolute home paths in git (`docs/security.md`).

---

## Slide summary — Licensed stack & build

*Paste this block on one slide or in speaker notes.*

- **BABYLON** = nightly **CRATER** (library + decks) + optional **STEMIT** (stems).
- **CRATER IDs:** Music.app, Traktor, Rekordbox, MiK, **MusicBrainz, AcoustID, Shazam** (opt-in).
- **STEMIT models:** **Mel-RoFormer + BS-RoFormer** via **audio-separator** on **PyTorch MPS**; **NUO** = reference, not our engine.
- **Open core:** **Apache** on GitHub (**ix**, **stems**); paid **Mac apps** = batch convenience.
- **Built with:** **Cursor**, **Grok**, **Claude Opus** — human-reviewed; local-first, no cloud crate upload.

---

*Last updated: 2026-12-10. Canonical copy also on Alkalurops Workspace (Licensed Libraries and Build).*