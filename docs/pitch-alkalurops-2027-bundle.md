# Alkalurops Pitch 2027 — import bundle

**Use in Figma:** Copy one `--- SLIDE … ---` block at a time into a text box, or paste **Part 1** into Figma AI as the deck skeleton. Pull wording from **Part 2** (your Google Docs), not the other way around.

**Figma deck:** https://www.figma.com/deck/kcjq0XH1aWEel6x4Adl539/Alkalurops-Pitch-2027

**Repo file:** `docs/pitch-alkalurops-2027-bundle.md`  
**GitHub:** https://github.com/ixamal/ix/blob/main/docs/pitch-alkalurops-2027-bundle.md

Generated from Workspace Google Docs (+ links for docs MCP could not read).

---

# PART 1 — Slide skeleton (your outline)

Leave space under each slide for video, icons, stills (GFX).

--- TITLE ---
Alkalurops
Real-Time Visual Instruments

--- SLIDE 1 · BABYLON ---
CRATER
how it sorts and genres

STEMIT
split with known open source — split by new CLI and CI and apps to batch outside Rekordbox or Traktor or NUO-Stems

fuse with CRATER using Shazam API official from Apple and other music identifiers

room: identifiers · stem-split grouping

--- SLIDE 2 · emc² ---
how lights and panels work

OSC
light intensity
RGB driven by vibe test
ARKit vibe driver

videos and icons on slide

--- SLIDE 3 · Unreal ---
performant gfx with emc²

--- SLIDE 4 · Scale ---
escalate from small-scale light kit to Las Vegas Sphere — vibe and big-room GFX for any musical performance

--- SLIDE 5 · Python / ixamal ---
we built with Python in ixamal
example links and ideas, exec level
(github.com/ixamal — ix · stems · emc2 · grid · blackhole)

--- SLIDE 6 · macOS + iOS apps ---
macOS apps and iOS apps
ideation for small one-time exchanges on Apple Store

--- SLIDE 7 · platforms ---
extend to Windows and Mac for DJs and musicians
input vibe: Android or iOS

---

# PART 2 — Source material (Google Docs)

Edit in Workspace; re-export this bundle when docs change (`docs/examples/export-pitch-bundle.sh` if added later).



---

## DMX prototype

Doc: https://docs.google.com/document/d/1bGbIFAIGGIv37YGlm0wGjarBI-5f9RfL6DAz5456obk/edit

Alkalurops - DJ Tools


Alkalurops - DJ Tools

Alkalurops / Ix: the DJ, crate, and booth tools used in ixamal/ix. Started Oct 8, 2026.

New: rbxport

rbxport is a free library manager for rekordbox from TRIODE. It runs on Mac, Windows, and Linux and is built for DJs who play from USB sticks or PRO DJ LINK. It reads your existing rekordbox library, so there's nothing to migrate.

• Speed: it starts in about 1.5 seconds on a 38,000-track library, uses under 200 MB of memory, and can run alongside rekordbox.
• What it does: playlists, tags, cues, beatgrids, track analysis, multi-USB export (with Max Compatibility WAV for older CDJs and Auto Eject), LINK EXPORT over gigabit Ethernet (tested on the CDJ-3000 and XDJ-RX3), and OneLibrary USB exports for newer AlphaTheta hardware.
• Analysis tuned for EDM: it fixes grids that land a beat off, drum & bass read at half tempo, and offsets when the first kick starts the file. It also detects tempo changes mid-track. For key detection it favors minor on ties and checks the first and last 24 bars.
• Extras: waveform zoom, key and tempo preview, a full backup of database, waveforms, analysis, and artwork with a separate restore utility, undo and redo, AppleScript control on macOS, musical key sorting, and an RMS plus peak VU meter.
• What it won't do: performance mode, lighting, a song editor, phrase, vocal, or stem analysis (it only displays what rekordbox already analyzed), and rekordbox Cloud Library Sync. It isn't affiliated with AlphaTheta and doesn't work with USB controllers.

Fit for Ix: David performs on the FLX10 controller in rekordbox Performance mode, so rbxport can't replace rekordbox here. It could still help with fast library prep, fixing beatgrids and keys, full library backups, AppleScript automation next to the crate scripts, and USB or LINK EXPORT for gigs on club CDJs. Test it on a copy or backup before letting it write to the live rekordbox library.

New: iZotope Photon

iZotope Photon is a standalone app and ARA2 plugin for AI stem separation and audio cleanup, launched November 3, 2026. It is the first iZotope product developed with new owner Boris FX. Twelve custom-trained models run locally on the GPU, with no cloud upload, credits, or usage cutoffs. It installs through Boris FX Hub. It is not a conventional real-time VST, AU, or AAX insert.
• What it separates: Music 4 Stems and Music 4 Stems Ultra split a finished song into voice, drums, bass, and other. Drums 5 Stems splits a kit into kick, snare, hi-hat, toms, and cymbals, from a drum bus or a full song. Voice 2 Stems splits voice and music. Cinema 4 Stems splits dialogue, music, sound effects, and other. Voice Separator splits up to six speakers, plus room tone and background.
• Cleanup models: Voice Restore, Indoor, Indoor Noisy, Outdoor, Outdoor Traffic, and Outdoor Wind. These also even out levels and enhance speech. Photon sits beside RX rather than replacing it: Photon for fast drop-and-go work, RX for surgical spectrogram edits.
• Workflow: drop in audio or video, pick a model, click anywhere in the clip to preview in seconds, then export. Audio exports as WAV, FLAC, or MP3. Video can be exported in the source format with the picture left untouched. Supported imports include WAV, MP3, FLAC, AIFF, AAC, M4A, MP4, MKV, MOV, MXF, and MPG. New models arrive through the Model Manager without a reinstall. A purchase or subscription includes 2 activations, and a perpetual license includes 12 months of updates. There is a fully functional 14-day trial with no file or export limits.
• System: macOS 14 or later on Apple silicon only (M1 or later, CoreML). Intel Macs are not supported. Windows 10 64-bit or later, with a GPU of at least 4 GB VRAM. 16 GB RAM recommended, 8 GB minimum. The ARA2 plugin works in Pro Tools, REAPER, Cubase, and other ARA2 hosts, plus Sequoia and Samplitude on Windows.
• Price (checked Nov 19, 2026): $349 perpetual, on sale for $259 on iZotope's deals page. MusicRadar, RedShark News, and DJ Mag report the $259 price runs through December 7, 2026. Those same writeups list subscriptions at $19/month or $119/year (intro $12 first month or $89 first year) and deeper crossgrades from RX. The official blog confirms existing iZotope owners get crossgrade pricing through December 7, 2026. Log in on izotope.com to see the exact offer.
• DJ relevance: iZotope mentions building a DJ edit as a use case. No official page reviewed here documents Traktor or Rekordbox integration, or a batch folder processor. The ARA plugin is not a real-time live insert; it works from the whole clip instead of a real-time buffer. For Ix, this is an offline prep or remix tool, not a booth plugin. Apple silicon and macOS 14 are a fit for the Mac. The 4-stem path overlaps NUO-STEMS, which stays the reference for the stem factory.

Can we get drum separation like this with BS-RoFormer?

Partial. A standard BS-RoFormer or Mel-RoFormer 4-stem model gives vocals, drums, bass, and other. It does not split the kit. Photon's Drums 5 Stems does: kick, snare, hi-hat, toms, and cymbals, and iZotope says it can run on a drum bus or a full song.
Open models can do the same kind of kit split, but they are meant to run on a drums stem, not a full mix. If other instruments are still in the file, the split will not work correctly. The practical path is two stages: get a drums stem first, then run a drumsep model on that stem.
• Quality: on the MVSEP DrumSep 5-stem community leaderboard (SDR, higher is better), BS-RoFormer DrumSep 10 stems ranks first for kick, snare, and toms (about 19.88 / 13.87 / 15.73). jarredou's BS-RoFormer DrumSep 5-stem is close (about 18.16 / 12.81 / 13.52, with hi-hat 4.67 and cymbals 6.66). The listed Photon entry, "iZotope Photon 2027 (drumsep v1.3)", sits eighth (about 17.19 / 12.39 / 12.65, cymbals 7.01). Mel-RoFormer 6-stem is often cited for the best hi-hat and cymbals scores. Hats and cymbals are much harder than kick and snare on every model, Photon included. These are community scores, not an official iZotope benchmark, and listening can disagree with SDR.
• Local models: jarredou's BS-RoFormer 5-stem and the aufr33/jarredou MDX23C 5-stem and 6-stem models (kick, snare, toms, hi-hat, and cymbals, or ride and crash in place of a single cymbals stem) are the practical local options. The MDX23C 6-stem model is in UVR and in python-audio-separator (multi-stem output fixed in 0.39.1). LarsNet also splits kick, snare, toms, hi-hat, and cymbals, but it is older, and its pretrained weights are CC BY-NC 4.0, so not for commercial use. Many community RoFormer checkpoints have unclear licenses; do not treat MIT inference code as a license for the weights.
• Apple Silicon: python-audio-separator runs MDXC / RoFormer checkpoints on PyTorch MPS (macOS 14+, PyTorch 2.13+). That covers a local BS-RoFormer or Mel-RoFormer 4-stem pass and the MDX23C drumsep models. Confirm the specific DrumSep BS-RoFormer weights on MPS before depending on them in the factory.
Fit for Ix: keep the current STEMIT factory path, with NUO-STEMS as the reference for vocal/instrumental pairs and four-deck .stem.m4a files. Do not ship a competing stem app. If we want Photon-style kit parts, add an optional second stage on the drums stem the factory already makes: a DrumSep model (prefer jarredou's BS-RoFormer 5-stem when the weights are usable locally, otherwise the aufr33/jarredou MDX23C 5-stem or 6-stem model already in python-audio-separator and UVR). This stays crate prep, not a live Traktor or Rekordbox feature.
• Decision (Nov 19, 2026): We can use DrumSep, since we already have it through our existing audio-separator tooling, which STEMIT calls via ixamal/stems. The kit-part split (kick, snare, hats, toms, cymbals) is parked as an optional, deferred TODO for STEMIT and CRATER, to revisit later, because we have enough going on now. See TODO 51 in docs/TODO.md; the item lands on main once PR #24 merges.
Sources: iZotope Photon product page (https://www.izotope.com/products/photon), Introducing Photon, Nov 3, 2026 (https://www.izotope.com/community/blog/introducing-photon), iZotope deals (https://www.izotope.com/pages/deals), MusicRadar (https://www.musicradar.com/music-tech/choose-your-model-let-the-magic-happen-export-and-youre-done-izotope-launches-photon-the-companys-first-plugin-developed-with-new-owners-boris-fx), RedShark News (https://www.redsharknews.com/izotope-photon-gpu-stem-separation-denoising), DJ Mag, Nov 17, 2026 (https://djmag.com/tech/izotope-launches-ai-powered-stem-separation-and-audio-enhancement-plug-photon), MVSEP DrumSep (https://mvsep.com/en/algorithms) and 5-stem leaderboard (https://mvsep.com/quality_checker/leaderboard/drumsep5), MSST Bible drumsep (https://msst-bible.pages.dev/drumsep-separating-parts-of-drums), python-audio-separator (https://github.com/nomadkaraoke/python-audio-separator), LarsNet (https://github.com/polimi-ispl/larsnet).

Decks and library of record

• Apple Music / Music.app: the crate of record for identity (artist, album, genre). Beatport and Traxsource purchases get dragged in, Sync Library stays off, and changes are written with AppleScript.
• Traktor (4.5.1): the four-deck STEM player. Its collection is remapped after every file move.
• Rekordbox: the other deck, on the same file paths as Traktor. It holds the vocal and instrumental pairs from the stem factory and imports rekordbox.xml.
• Mixed In Key / ReCK: key, BPM, energy, and cues. These are never overwritten.
• ATGR DJCU2 (atgr.nl): converts Traktor collections and playlists to Rekordbox.

Ix crate toolkit (own repos)

• ix_crate (crate/ in ixamal/ix): music-dupes, music-replicants, music-genre, music-repair, music-reconcile, consolidate, riff-repair, music-cull, music-organize, music-fix, music-playlist, crates (the playlist bridge between Music, NML, and XML), favorites, and CRATER for the daily crate pass.
• STEMIT: takes a Music.app playlist or genre, hardlinks each mix into stems_audio, calls the stem factory, and syncs the Mixes, Stems, Acapellas, Instrumentals, and STEMIT/Genres crates to Traktor and Rekordbox.
• ixamal/stems: the stem factory that makes Mel vocal and instrumental pairs plus four-deck .stem.m4a files. NUO-STEMS is the reference.
• ixamal/music_migration: remaps Traktor NML and Rekordbox XML paths and repairs playlist keys after files move.
• ixamal/blackhole: the S8, S88, and BlackHole audio routing.
• ixamal/ix_bangers: the Bangers MCP catalog, in dry mode.
• Industry Stems: the official 4-WAV pack crate (209 packs) kept in stems_audio/IndustryStems.

Identification and tagging

• Lookup order for a mystery track: filename, then existing tags, then iTunes and Deezer, then MusicBrainz, then AcoustID / fpcalc, then Shazam (shazamio), and finally a local Ollama model (qwen2.5:7b, loopback only). songrec is optional.
• mutagen: writes tags on .mp3 and .m4a only. Never on .m4p, .wav, .aiff, or .stem.m4a.
• ffmpeg: compares decoded audio to tell whether two files are the same record.
• pyrekordbox: reads Rekordbox history to get the track ID for the live feed.
• OneTagger: used once for the big EDM genre strip. Its Beatport source is dead on the current Mac build.
• Refused or kept off: Beets as the library of record, blasting Discogs across the crate, iCloud Sync, and Music.app's "Keep Music Media folder organized."

Hardware and audio routing

• Pioneer DDJ-FLX10: the Rekordbox controller. Its MIDI faders will feed OSC.
• Traktor Kontrol S8: Channel D is routed through BlackHole 16ch, and its RCA is the working feed into FLX10 LINE.
• Native Instruments Maschine and Komplete Kontrol S88: sampling Traktor A, B, and C. S8 pads to S88 slots is on hold.
• BlackHole 16ch (2ch archived): virtual audio routing, and the source of master-audio amplitude and frequency bands.
• Room and booth: Sony STR-AN1000 receiver, KRK Rokit 5 booth monitors, SVS subwoofer, and an iFi iDefender Max.

Live feed to the Floor (Elysium visuals)

• Ableton Live and Ableton Link: Rekordbox and Traktor both join Link, so one bridge gives /rekordbox/bpm and /rekordbox/beat_phase.
• OSC router / param bus (127.0.0.1): fans DJ inputs out to Unreal OSC on 9000, the ComfyUI listener on 8000, and ix_runtime.
• ix_runtime: the loopback OSC runtime and observer.
• Rekordbox MCP (dj-rekordbox): read-only, so Cursor can see the feed. It's not in the live beat loop.
• ComfyUI (Apple Silicon MPS): the generative look layer driven by OSC. SDXL Turbo is proven at about 4 fps at 512x512, and FLUX.1 schnell is next.
• Syphon / NDI, then Unreal Engine 5 or TouchDesigner: Unreal handles Niagara and lighting on the same OSC. On a Mac, Syphon goes to TouchDesigner, and the official NDI-to-Unreal path needs Windows.
• Reaper: listed with Ableton for the Stage hall's OSC allowlist.

SoundSwitch (venue lighting — adjacent to Floor)


SoundSwitch is inMusic lighting automation for DJs: DMX rigs, Philips Hue, and Nanoleaf, with per-track light shows synced to rekordbox. Rekordbox 2.11 adds an official integration (Preferences → Extensions → Lighting); older setups used Ableton Link for tempo only. It is commercial, off-repo software — not part of ix or the loopback OSC param bus.
• What it does: Autoscript analyzes library phrasing and builds track-specific shows; custom fixture scripting; Autoloops for unanalyzed or streaming tracks; static looks for manual cues. Shows follow rekordbox playback and faders on supported hardware.
• Hardware: DMX through Control One or the Micro DMX Interface (up to two universes); Hue and Nanoleaf over Wi‑Fi with no DMX box.
• Requirements: rekordbox Creative or Professional plan, a separate SoundSwitch license, fixtures patched in Edit Mode. FAQ: https://support.soundswitch.com/en/support/solutions/folders/69000645301/page/1 — Rekordbox setup: https://support.soundswitch.com/en/support/solutions/articles/69000881391-soundswitch-getting-started-with-rekordbox
Fit for Ix: runs parallel to Floor / Elysium, not inside it. Floor is ComfyUI → Syphon/NDI → UE (generative projection and in-engine lighting on OSC). SoundSwitch drives room fixtures from rekordbox directly — same set, different output bus. Good for booth accent lighting (Hue) or venue DMX; it does not replace ix_runtime, ComfyUI, or Niagara. The FLX10 Performance path uses Rekordbox-side integration, not PRO DJ LINK Bridge (that path is for CDJ club networks). Treat as optional on the single MacBook rig: another realtime app beside ComfyUI MPS; adopt when Floor Phase 1–2 are boring. Not tracked in git.

Rules that keep the crate sane

• One file tree (Artist / Album / track) that every deck sees at the same path.
• No LLM in the live beat loop.
• Never stem acapellas, never write ID3 tags on WAV files, and never let Beets own the files.
• Every socket binds to 127.0.0.1.

ixamal/grid (beatgrid)

grid is the new ixamal repo for DJ beatgrid and playlist tools, created Oct 8, 2026. Its first tool, beatgrid, takes one playlist from rekordbox.xml or Traktor collection.nml, analyzes each track, and writes a fresh beat grid back into that library. It is a batch alternative to rekordbox's in-app analyze and to fixing grids by ear in the booth. It is licensed GPL-3.0-or-later and kept separate from ix, which is Apache-2.0. ix does not import grid.
• What it does: dry-run is the default and only lists the playlist's tracks. With --execute, each file is decoded and gridded by grid-analyse, a small Rust helper built on rbxport's rbl-analysis engine (high precision, BPM search 70 to 180 unless --min-bpm/--max-bpm say otherwise).
• rekordbox: writes one TEMPO marker per beat into rekordbox.xml (mid-track tempo changes survive, hot cues stay). After a yes/no prompt (or --yes), it also replaces the PQTZ beat grid in each track's ANLZ analysis file and the collection BPM in master.db. Those are what Performance mode and the FLX10 actually load. Tracks rekordbox hasn't analyzed yet are skipped.
• Traktor: writes the opening BPM and one AutoGrid anchor on the first downbeat into the NML (Traktor doesn't store a marker per beat). Hot cues stay.
• Keys are never written. Mixed In Key / rekordbox keys stay as they are, which matches the crate rule that MIK data is never overwritten.
• Safety rails: refuses to run while rekordbox (for XML) or Traktor (for NML) is open, skips Apple DRM .m4p files, saves the previous xml/nml as a sibling *.beatgrid.bak, and snapshots master.db to ~/local_tools/grid/rekordbox-backups (keeps the last 5).
• Status: two commits on Oct 8 (license split, then beatgrid). The 10 Python tests pass. The Rust helper needs Rust 1.89+ and a cargo build --release before the first --execute.
• How it compares: Mixed In Key and ReCK own key, energy, and cues, and grid leaves those alone. rbxport does the same EDM-tuned grid analysis inside its own app. grid reuses that engine headless, one playlist at a time, and writes straight into rekordbox or Traktor, so it fits the crate scripts. rekordbox's own analyze is the baseline it is meant to beat on EDM grids.
• Risks: this writes to the live library. The ANLZ .DAT/.EXT grid files are overwritten in place, and the master.db snapshot doesn't restore them. The *.beatgrid.bak file is replaced on every run, so only the latest previous xml/nml is kept. It also turns on rbxport's unsafe-write override to edit master.db once rekordbox is quit. Run it on a small test playlist first, ear-check on the FLX10, and keep a full rekordbox backup (rbxport's or rekordbox's own) before big batches.
• Links: https://github.com/ixamal/grid, docs/beatgrid.md (https://github.com/ixamal/grid/blob/main/docs/beatgrid.md), and rbl-analysis (https://github.com/chrisle/rbxport/tree/main/crates/rbl-analysis).

What GPL means here

GPL (the GNU General Public License) is a free-software license. In plain terms, anyone can run the code for any purpose, read it, change it, and share it. The catch is copyleft: if you give a modified version to someone else, you have to give it under the GPL too and make the source code available. Using GPL tools for your own crate prep, DJ sets, or shows is fine, and so is changing them for your own use without publishing anything. The rules only kick in when you distribute the software (or a modified version) to others. Music, grids, and other files the tools produce are yours and aren't covered by the GPL.
Why grid is its own repo: grid builds on rbxport's analysis code, which is GPL-2.0-or-later. Mixing that into ix would pull ix under GPL terms, so ix stays Apache-2.0 (a permissive license with no copyleft) and grid is GPL-3.0-or-later on its own.
Licenses of the Ix DJ repos (checked Oct 8, 2026):
• ixamal/grid: GPL-3.0-or-later (copyleft applies).
• rbxport / rbl-analysis (chrisle/rbxport): GPL-2.0-or-later, used by grid under GPL-3.
• ixamal/ix (crate, CRATER, STEMIT): Apache-2.0.
• ixamal/stems, ixamal/blackhole, ixamal/ix_bangers: Apache-2.0.
• ixamal/music_migration: Apache-2.0.
• ixamal/stage (Blender tools, covered in 3D Tools): GPL-3.0-or-later, same split as grid. grid and stage don't depend on each other.

Open-Source Crate Tools: Plan & Backlog (Nov 2026)

Added Nov 17, 2026. Full plan: Alkalurops: Open-Source Tools Plan (https://cursor.com/canvas/store-d67e2145-fc73-41a8-9436-252eaa7aa197/1861b2ec-7b21-45b1-b91c-f67c36ce9e7a). Performance details: ixamal/ix PR #23 (https://github.com/ixamal/ix/pull/23).

Decision: open source first

The earlier plan for small paid apps is retired. The crate tools will be released as free, open-source Mac apps instead.
• Community: free tools that fix real crate pain build an Alkalurops-branded audience of DJs and VJs.
• Good relations with other developers: no competing stem app, so the NUO-STEMS endorsement stays, and Crate Bridge points users to DJCU2 for the formats it doesn't cover.
• Brand toward Sphere-scale visuals: the tools are the community and credibility layer for the real-time Unreal visuals work.
• Epic MegaGrants: grants fund Unreal and open 3D-graphics work, so the application pitches the Floor/UE OSC visuals tool and cites the open-source tools as community proof.

The two tools

• Crate ID (free, ships first): a Shazam-style identify-and-tag tool built from ix_crate (identify.py, lookup.py, acoustid.py, shazam.py, music-fix). Drop a folder, review the proposed tags with source and confidence, then apply with a backup and undo log. It stays free because AcoustID, MusicBrainz, and Shazam all restrict commercial use.
• Crate Bridge (second): playlist sync across Music.app, Traktor NML, and rekordbox.xml (crates.py), a Moved my drive remap (music_migration), and a dupes and repair tab (music-dupes, music-replicants, riff-repair, music-genre). The core is free; an optional signed convenience build can help cover costs. CRATER itself stays my personal nightly orchestration.

Mac app packaging plan

The existing Python and AppleScript crate scripts stay untouched. A parallel packages/ tree in ixamal/ix builds one Mac app per tool, shipped as a signed and notarized DMG. Estimates are rough, for one person working part-time.
• Shared core + CLI: a shared core pulled from ix_crate (no edits to the scripts), one CLI entry per tool. About 1 weekend.
• Drag-and-drop UI: PySide6 window. Drop a folder, preview table, Apply with backup and undo. 1-2 weekends.
• Packaging: PyInstaller, bundled fpcalc (Chromaprint), create-dmg, Developer ID signing and Apple notarization. 2-4 days.
• Apple Developer Program: $99 a year, needed for Developer ID signing and notarization.
• Updates and hosting (optional, after v1): Sparkle for in-app updates, DMGs on GitHub Releases.
• Totals: Crate ID v1 about 2-4 weekends; Crate Bridge about 1-2 more weekends on the same shell and packaging.

Why ours will be easier to install than DJCU

Finding: public sources don't point to Apple notarization as DJCU's problem. No report found that DJCU2 is unsigned or trips Gatekeeper. The friction users describe comes from licensing, the online check at startup, macOS permissions, and the UI.
• DJCU2 getting it: bought on Sellfy (EUR 44.50; EUR 20 upgrade arranged by emailing the developer), download link sent by email. Ours: free DMG on GitHub Releases.
• DJCU2 license: tied to the PayPal email used to pay; ATGR can only look up purchases from the past 2 years. Ours: no license key.
• DJCU2 online check: "The App requires an open internet connection during startup"; users report connection errors and "application not running." Ours: works offline except the lookups the user chooses (AcoustID, MusicBrainz).
• DJCU2 runtime: native on Apple Silicon, but the older DJCU needs Rosetta 2, which Apple stops distributing with macOS 28. Ours: Python bundled inside the app, nothing else to install.
• DJCU2 permissions: needs several macOS permissions, explained in a separate setup tutorial. Ours: only the folders the user drops in; ask for Music.app automation only when a sync needs it, with an in-app explanation.
• DJCU2 UI: long-time users call it "a little confusing"; support is mostly one-to-one email. Ours: one window, drop, preview, apply, undo.
• Signing: no public statement found either way for DJCU2. Ours: Developer ID signed and notarized, so it opens with the standard first-launch prompt.
Keep it collegial: DJCU2 converts far more formats (Serato, Engine, VirtualDJ, djay). Position Crate Bridge as a free, simple tool for Music.app, Traktor, and Rekordbox, and point people to DJCU2 for everything else.
Sources: DJCU2 store page (https://atgr-production-team.sellfy.store/p/dj-conversion-utility-two/), DJCU EOL license and Rosetta notes (https://atgr-production-team.sellfy.store/p/emuy/), DJCU2 product page (https://atgr.cloud/page/djcu2.html), Reddit user reports (https://www.reddit.com/r/DJs/comments/tt2rp9/thoughts_on_djcu_dj_conversion_unit/), Algoriddim community thread (https://community.algoriddim.com/t/djcu-v2-by-mixmasterg-full-tutorial/42880).

Licensing notes

• Shazam (shazamio, songrec): both call a reverse-engineered Shazam endpoint with no public API, which likely breaks Shazam's terms. High risk: opt-in only, off by default. ShazamKit is Apple's sanctioned route.
• AcoustID: free for non-commercial apps with a registered application key, which fits a free tool. Replace the hard-coded public client id with our own key.
• MusicBrainz: core data CC0, supplementary data CC BY-NC-SA. API free for non-commercial use at 1 request per second or less with a real User-Agent (already set).
• Chromaprint / fpcalc: LGPL-2.1. Ship fpcalc as a separate bundled binary with its license.
• mutagen: GPL-2.0-or-later, so release the bundled app under GPL-compatible open-source terms. A paid convenience build would still have to honor the GPL.
• Essentia: AGPL. Not used; keep it out.
• Because AcoustID, MusicBrainz, and Shazam restrict commercial use, Crate ID stays free; only Crate Bridge is a candidate for the optional paid convenience build.

Later / backlog

• ShazamIO: bundles fine with PyInstaller, but it uses Shazam's unofficial API. Keep it for personal use, or ship it as an opt-in setting that is off by default in the public app.
• ShazamKit (official route): confirmed to match audio files. AVAsset, then SHSignatureGenerator.signature(from:), then SHSession.match on a clip of about 10 seconds, through a small Swift helper bundled in the app. Needs the Apple Developer account and ShazamKit enabled on the App ID. Sources: https://apple-docs.everest.mt/docs/shazamkit/shsignaturegenerator/generatesignature(from:completionhandler:)/ and https://developer.apple.com/videos/play/wwdc2023/10051/
• Performance fixes for the current scripts (estimated speedups unless marked measured; details in PR #23, https://github.com/ixamal/ix/pull/23):
• Skip Music.app on full passes: 5-20x
• SQLite cache writes: 10-60x (measured)
• Parse XML once: 2-3x on applies; 5-15x on the CRATER slice
• fpcalc worker pool: 4-8x first run; about 100x on repeats
• Incremental scans: 10-100x on reruns
• Parallel iTunes and Deezer lookups: 2-4x
• Hard limits: MusicBrainz stays at 1 request per second; the Rekordbox database is encrypted

DMX lighting and Unreal previz (Nov 17, 2026)

3dstage's Unreal moving-head assets were useful as visual inspiration, not something to pursue. The path is real DMX fixtures, with Unreal's DMX plugin as previz. Prices below were checked live on Nov 17, 2026 (America/Chicago) and are pre-tax.

Guitar Center fixtures

These are DJ-friendly physical lights in the same roles as a stage beam, wash, and moving bar. Name-brand Chauvet and ADJ pars and movers start well above a $100 test budget.
Moving-head beam:
• CHAUVET DJ Intimidator Beam Q60 — $719.99 — 60W RGBW, 3° beam, continuous pan/tilt. https://www.guitarcenter.com/CHAUVET-DJ/Intim-Beam-MQ60-1500000333535.gc
• CHAUVET DJ Intimidator Beam 360X — $1,449.99 — 110W cool-white, 2° beam, prism and gobos. https://www.guitarcenter.com/CHAUVET-DJ/Intimidator-Beam-360X-1500000387649.gc
• Budget alternative, not a tight beam: CHAUVET DJ Intimidator Spot 160 ILS — $539.99 — 32W, 15° spot. https://www.guitarcenter.com/CHAUVET-DJ/Intimidator-Spot-160-ILS-Moving-Head-Spot-Light-1500000363647.gc
Moving-head wash:
• CHAUVET DJ Sentinel Wash Q7Z ILS — $549.99, on sale from $629.99 — 7x20W RGBW, 5–27° zoom, D-Fi/ILS. https://www.guitarcenter.com/CHAUVET-DJ/Sentinel-Wash-Q7Z-ILS-RGBW-Moving-Head-1500000481836.gc
• CHAUVET DJ Intimidator Wash Zoom 450 IRC — $1,059.99 — 12x15W RGBW. https://www.guitarcenter.com/CHAUVET-DJ/Intimidator-Wash-Zoom-450-IRC-1500000007614.gc
• American DJ Vizi Hex Wash7 — $1,279.99 — RGBAW+UV, 5–55° zoom. https://www.guitarcenter.com/American-DJ/Vizi-Hex-Wash7-RGBAWUV-LED-Moving-Head-Wash-Beam-with-Zoom-1500000052016.gc
Moving LED bar:
• CHAUVET DJ COLORband PiX-M ILS — $539.99 — 245° tilt, 10 RGB pixels. https://www.guitarcenter.com/CHAUVET-DJ/COLORband-PiX-M-ILS-1500000396115.gc
• CHAUVET DJ COLORband Spectra ILS — $589.99 — 180° tilt, 40 RGB+WW pixels. https://www.guitarcenter.com/CHAUVET-DJ/COLORband-Spectra-ILS-LED-Strip-Light-1500000477230.gc
• American DJ Jolt MFX 360 — $1,579.99 — pro dual-sided bar, 360° tilt, native Art-Net/sACN. https://www.guitarcenter.com/American-DJ/Jolt-MFX-360-Hybrid-LED-Bar-1500000478288.gc
Starter all-in-one: CHAUVET DJ GigBAR Bridge Beam ILS — $999.99 — two 5° moving beams, washes, and LED rings on one bar. https://www.guitarcenter.com/CHAUVET-DJ/GigBAR-Bridge-Beam-ILS-3-in-1-Lighting-System-1500000483658.gc
Official caveat: Rekordbox Lighting does not support all-in-one lighting systems (or lasers, fog, and effect lights). A GigBAR is fine as a standalone or ILS rig, but native Lighting may not drive it as expected.

Rekordbox Lighting

Enable Lighting in Preferences, patch fixtures in LIGHTING mode, and play the show in PERFORMANCE mode. Auto looks come from phrase analysis; a track that is not phrase-analyzed will not sync. The fixture library is from AtlaBase. Supported categories are Par, Bar, Moving Head, Strobe, and Spot. Only dimmer, strobe, color, and pan/tilt are controlled. A Venue is one DMX universe (512 channels). Internet is required to download the library and preset scenes.
Official interfaces: RB-DMX1, DDJ-FLX10 (built-in DMX out), and ENTTEC Open DMX, DMX USB Pro, and DMX USB Pro Mk2 (added in rekordbox 7.0.7). Mac needs the FTDI d2xx driver for ENTTEC. Sources: https://rekordbox.com/en/support/faq/lighting-7/ and https://rekordbox.com/en/plan/
Plan tiers, from the live official table: "Edit lighting scenes" is on Core, Creative, and Professional, not Free. ENTTEC interfaces are listed only on Creative and Professional. SoundSwitch needs Creative or Professional, plus a SoundSwitch license, and rekordbox 7.2.19 or later; it does not work on Core. Third-party reporting says the RB-DMX1 is discontinued; Pioneer still lists it. The practical new-buy path is ENTTEC (Creative/Pro) or a DDJ-FLX10.
Rekordbox Lighting does not output Art-Net or sACN. A 2021 official Pioneer forum reply said other protocols need a converter; ENTTEC and the FLX10 have been added since, but there is still no official Art-Net output. https://forums.pioneerdj.com/hc/en-us/community/posts/900001454143-Artnet-Output-from-Rekorbox-Ligtning-to-use-Light-Visualizers-such-as-L8

SoundSwitch, this pass

Covered above under "SoundSwitch (venue lighting — adjacent to Floor)." New detail from this pass: SoundSwitch officially supports Art-Net to third-party visualizers from v2.1 (documented example is Realizzer): https://support.soundswitch.com/en/support/solutions/articles/69000847590-soundswitch-connecting-third-party-visualizers-using-art-net
Unreal is not officially named. Whether one session can output Art-Net and DMX at the same time is likely, but not explicitly quoted from SoundSwitch docs.

Unreal DMX

Unreal's DMX plugin sends and receives Art-Net and sACN over Ethernet. Official use cases include previz of DMX shows and receiving DMX from a lighting desk. USB DMX interfaces are not supported. https://dev.epicgames.com/documentation/en-us/unreal-engine/dmx-overview
Verified paths:
• Rekordbox Lighting → RB-DMX1 / FLX10 / ENTTEC → real fixtures. To reach Unreal, add a DMX-to-Art-Net/sACN converter, or use QLC+ as a software bridge (Art-Net in, USB-DMX out, with universe passthrough): https://docs.qlcplus.org/v5/input-output
• SoundSwitch (Creative/Pro) → its DMX interface to real fixtures, and Art-Net toward a visualizer. Cleanest official Rekordbox path toward Unreal previz, though the Unreal pairing itself is unverified.
• Unreal can also be the console and send Art-Net/sACN to real fixtures or a node.
Unverified: 3dstage assets matching a specific Chauvet or ADJ DMX personality. For accurate previz, patch Unreal fixtures to the same universe, start address, and mode as the real lights.

Traktor note

Traktor has no official lighting or DMX mode. SoundSwitch does not integrate directly; official docs only offer Autoloops, static looks, and MIDI via BPM detection or Ableton Link, with no scripted tracks or fader mixing. https://support.soundswitch.com/en/support/solutions/articles/69000847104-soundswitch-dj-software-compatibility-with-soundswitch
MIDI or OSC can still feed Unreal visuals or a third-party lighting app. That is a custom mapping path, not a phrase-analyzed lighting show.

Small test rigs

About $100 is realistic for QLC+ and Unreal-via-QLC+. It is not realistic for official Rekordbox Lighting plus a fixture, because a genuine ENTTEC Open DMX is $72–$76 before the light. Cheap Amazon fixtures may not be in the AtlaBase library; QLC+ can use a generic personality, and Rekordbox may need a fixture request or DMX Direct Control.
Combo A, $85.98 — QLC+ / Unreal-via-QLC+:
• Betopper 7x8W RGBW mini moving head — $69.99 — https://www.amazon.com/BETOPPER-Activated-Lighting-Parties-Concert/dp/B074FFJ165
• DSD TECH SH-RS09B USB-to-DMX cable (FTDI, 5.9 ft, 3-pin) — $15.99 — https://www.amazon.com/DSD-TECH-Lighting-Equipment-Controller/dp/B07WV6P5W6
• QLC+ is free: https://www.qlcplus.org/download
Tests QLC+ on a real mover. Unreal can send Art-Net to QLC+ and passthrough to the USB cable (QLC+ official; Unreal pairing is community-documented). Not official Rekordbox Lighting. Whether this clone works in Rekordbox is unverified. A cheaper $55.98 color-only variant swaps the mover for a Betopper 54x1.5W RGB par at $39.99: https://www.amazon.com/BETOPPER-Stage-Light-LPC008S-1/dp/B08S3X1KQX
Combo B, $151.99 — official Rekordbox Lighting:
• ENTTEC Open DMX USB + 3-pin/5-pin turnaround bundle — $82.00 — https://www.amazon.com/ENTTEC-Non-Isolated-Interface-DMX3F5M-Turnaround/dp/B0CKWGSRJN
• Same Betopper 7x8W moving head — $69.99
Tests official Rekordbox Lighting on Creative or Professional, and QLC+. Unreal still goes through QLC+ Art-Net passthrough, because Unreal does not speak USB DMX. Standalone ENTTEC Open DMX is $72.00 on Amazon (https://www.amazon.com/Open-DMX-USB-Interface-Controller/dp/B00O9RY664) or $76.00 from ENTTEC (https://www.enttec.com/product/dmx-usb-interfaces/open-dmx-usb/).
Art-Net node option, $142.98 if swapped onto the mover: Pknight CR011R 3-pin 1-universe Art-Net node — $72.99 — https://www.amazon.com/Pknight-CR011R-3pin-ArtNet-DMX512-Lighting/dp/B0B1YRTYB7
Lets Unreal send Art-Net straight to a physical light. Rekordbox still cannot output Art-Net to that node.

LED strips

The short link https://a.co/d/01L0FGZA is an AILBTON 20 ft neon rope, ASIN B0CCBH8R6K, $14.99 (list $19.99). https://www.amazon.com/dp/B0CCBH8R6K
As sold, it is a consumer Bluetooth plus RF kit, not a DMX fixture. Control is the "Lotus Lantern" phone app over Bluetooth and an included RF remote (not IR), with music/mic sync and a timer. Specs: 24V, 24W, 150 LEDs, cuttable at marked points. The box includes the controller, power adapter, rope, remote, and clips.
It is not a WS2812 pixel strip in any official listing. 24V and the Lotus Lantern / ELK-BLEDOM-style controller usually mean analog RGB: the whole rope takes one color at a time, typically four wires (V+, R, G, B). That wiring is likely, but unverified until the controller is opened. SoundSwitch's official smart-light support is Philips Hue and Nanoleaf only, so this rope will not show up there. Out of the box it also will not talk to Rekordbox, QLC+, or Unreal.
Practical ways to drive strips from the same DMX / Art-Net path:
• This AILBTON rope: replace the Bluetooth controller with a 24V 3-channel DMX RGB decoder and keep the 24V supply if it is a standard adapter. It then behaves like a 3-channel par (color and dimmer only). AMKI 3CH DMX decoder, 12–24V — $16.44 — https://www.amazon.com/Controller-DMX-Decoder-DC12V-24V-Channel/dp/B07ZZ4LD2K. QLC+, Rekordbox Lighting, or Unreal (through QLC+ or an Art-Net node) can then drive it. Confirm it is analog RGB before wiring; a mismatch can damage the rope.
• Addressable strips (WS2812, WS2811, SK6812, and similar): use a known pixel strip, not this consumer kit, plus WLED on an ESP32. WLED officially receives Art-Net, E1.31 (sACN), and DDP, and it also supports analog PWM RGB. Docs: https://kno.wled.ge/interfaces/e1.31-dmx/ and https://kno.wled.ge/basics/getting-started/. GLEDOPTO Elite ESP32 WLED controller (Ethernet and Wi-Fi, preinstalled WLED) — $27.99 — https://www.amazon.com/GLEDOPTO-Controller-Ethernet-Network-Addressable/dp/B0GJZYWVQ7. Unreal can send Art-Net or sACN straight to WLED. QLC+ can do the same.
• DMX-to-SPI decoder for a pixel strip from a USB-DMX or Rekordbox/QLC+ universe: ALITOVE SP201E — $33.99 — https://www.amazon.com/ALITOVE-WS2812B-Controller-Decoder-DC5V-24V/dp/B07F2V4WFV. This is DMX in, not Art-Net.
For show use, a known 24V analog or addressable neon/strip plus one of these controllers is more reliable than fighting the included Lotus Lantern box.

Pixel strip test rig

A first addressable-strip kit that pairs with the GLEDOPTO Elite ESP32 WLED controller (GL-C-616WL, $27.99). Official input is DC 5/12/24V on the V+/V- screw terminals or the 5.5 × 2.1 mm barrel jack. Type-C is 5V 3A max and is only for powering the board or flashing firmware — not a 300-LED strip. Total output is 15A max, 10A per channel. The strip voltage must match the supply; the controller does not convert voltages. Official page: https://www.gledopto.com/GL-C-616WL.html Prices below were checked live on Nov 17, 2026 (America/Chicago), pre-tax.
• GLEDOPTO Elite ESP32 WLED, $27.99, in stock: https://www.amazon.com/GLEDOPTO-Controller-Ethernet-Network-Addressable/dp/B0GJZYWVQ7
• BTF-LIGHTING WS2812B ECO, 16.4 ft / 5 m, 60 LEDs/m, 300 pixels, DC 5V, 10 mm IP30 white PCB, $13.99, in stock. JST-SM 3-pin plus separable power wires (no USB). BTF recommends a 5V 10A 50W supply for this length. Color order is often GRB, not RGB. 5V only; 12V or 24V will destroy the strip: https://www.amazon.com/dp/B088FJF9XD
• Aclorol 5V 10A 50W supply, 5.5 × 2.1 mm barrel, $19.99, in stock. Includes a female DC pigtail for screw-terminal wiring: https://www.amazon.com/Aclorol-100V-240V-Switching-Converter-5-5x2-1mm/dp/B07CMM2BBR
• Kit total: $61.97, about two dollars over the $45–60 target, because a better-reviewed 10A supply is $19.99. Plug the barrel into the GLEDOPTO DC jack (typically center-positive) and land the strip’s V+, data, and GND on the GPIO16 Wago terminals. No extra connectors are required.
• Power notes: 300 WS2812B LEDs at full white want about 16–18A, which is more than this 10A supply and more than the controller’s 15A ceiling. In WLED, turn on Automatic brightness limiter and set Maximum PSU Current to about 8000 mA (80% of 10A). Docs: https://kno.wled.ge/features/settings/. On a 5 m 5V run, inject 5V and GND at the far end with the included pigtail to reduce voltage drop. Do not power this strip from Type-C.
• An aluminum channel for the full 16 ft is not cheap enough to keep this kit near $60, so it is left off the starter total. Optional later: Muzata U1SW 5-pack of 3.3 ft channels with milky diffuser, 16.5 ft total, fits strips up to 12 mm, $19.99, in stock: https://www.amazon.com/Muzata-Channel-Aluminum-Diffuser-Installation/dp/B01MXWL3X9 That would bring the full set to $81.96.


Wiring blueprint: moving head over USB-DMX, pixel strip over Art-Net via WLED

Rendering (illustrative, not exact products)

KeoBin L2400-002

KeoBin L2400-002 is a single plug-in RGB laser animation light with 200+ built-in 3D animations, custom text and drawings in the LightElf iOS/Android app over Bluetooth, a 21-key remote, rear-panel control, sound-activated mode, Auto, Master/Slave, and DMX512 (3-pin IN/OUT, addresses 001–512). https://www.keobin.com/products/keobin-l2400-002-app-smart-party-lights
It was $169.99 on the KeoBin site on Dec 6, 2026 (America/Chicago), marked 20% off $211.75, pre-tax. The page does not mention MIDI, OSC, or control from rekordbox or other DJ software, and it does not list wattage (AC 110–240V, indoor use). It is listed as an IEC 60825-1 Class 1 indoor laser; the Rekordbox Lighting caveat earlier in this section says native Lighting may not support lasers.


---

## STEMIT

Doc: https://docs.google.com/document/d/1f5yxygod1ciwsr7FEIk8cf8ifUGLsRs1k0rgbeFH2zY/edit

Alkalurops - STEMIT Droplet


Alkalurops — STEMIT Droplet

Product notes for a small macOS app: drop one folder of mixes, run the same local factory as STEMIT, walk away. Git spec (when pushed): ixamal/stems docs/APP_DEV.md. Nov 2026.

For performers — Prep stems for Traktor remix decks and Rekordbox pairs without living in Terminal.

For developers — Thin shell around py.exec.separate; crate layout and hardlinks stay in ixamal/ix.



Why a standalone app



A standalone droplet answers a narrow job:

• Intent is obvious — "this folder" is the batch; no playlist surgery, no genre budget.
• Safe on a show laptop — one folder, one factory process, logs under stems/log/, same guards as STEMIT (45 min cap, skip DRM, skip existing .stem.m4a).
• Finder-native — matches how you already add music (drag into Music, drag into a playlist). The factory should feel like that, not like ops.
• Does not replace ix — overnight BABYLON 150, CRATER, and phone status stay the macro layer. The app is prep, not hygiene.

We are not building a second NUO or a Traktor plugin. We are building a door into the batch factory you already trust.



Why this isn't "just use Traktor" or "just use NUO"


Traktor Pro 4 (Generate Stems / Native mode)

Traktor is built for performance and browsing, not library manufacturing.

• Generate Stems is per-track, in-session, while the app is open and the collection is loaded.
• Native mode writes linked stem assets (e.g. under Traktor's Stems folder); our crate standard is sibling {name}.stem.m4a next to the mix plus Rekordbox vocals / instrumental pairs — same layout Rekordbox and our stems_audio tree expect.
• You cannot queue hundreds of new Beatport folders and walk away; you are the UI.

Standalone app role: produce files on disk in the shape Traktor and Rekordbox already import. Traktor stays the deck; the app is the batch stem foundry beside it.

NUO-STEMS

NUO is the inspirational licensed reference (Alex / DJ NUO). We matched algorithm mel_vocals_bs_others, Rekordbox pair, and NI .stem.m4a because that product proved the workflow. Site: nuo-stems.com



NUO wins trying one track now. We win finishing a genre overnight without clicking each file.

Standalone app role: give NUO-like simplicity (drop folder → progress → done) without pretending to be NUO's product.



How to see the gap yourself (honest comparison)

Do this once on the same 10-track folder; numbers stick better than architecture slides.

• NUO — Legacy mode, mel_vocals_bs_others, output beside originals. Time yourself: drag 10 files, confirm pairs + .stem.m4a. Note: no queue file, no unattended walk-away.
• Traktor — Generate Stems on the same 10 if they are already in the collection. Note: one-by-one, in-app, different on-disk layout in Native mode.
• STEMIT factory — From stems repo: .venv/bin/python -m py.exec.separate --path "/path/to/10-track-folder" --execute
• Compare outputs (names, Rekordbox pair behavior, mute-mix handling), wall clock, and operator attention (clicks vs none).

You are not asking which is better at separation quality. You are asking which tool owns which job: boutique GUI, deck-native generation, or unattended batch for a working DJ library.



Talking to Alex (NUO) without stepping on his market

Frame: different customer moment, shared respect for the same algorithm story.

What to say

• NUO is the licensed reference on our Mac; we recommend mel_vocals_bs_others in docs and cite NUO-STEMS and Alex by name.
• Our stack is open-source factory + personal crate tooling (Alkalurops / ixamal), not a competing shrink-wrap app for casual producers.
• Audience is working DJs with tens of thousands of owned files, Traktor + Rekordbox, Apple Music as library of record — batch prep and hardlinks, not beat-making in the box.
• We are not reselling separation as a service, not cloning his UI, not undercutting price with a mass-market clone.

What to ask (collaboration-shaped, not extractive)

• Permission to keep naming NUO as reference and documenting the same algorithm preset (already public on his site).
• Whether he sees library-scale DJs as a segment he wants, or happily leaves unattended batch to integrations like ours.
• Optional: a short "compatible with NUO's recommended settings" note on our README (link out, no fork of his binary).

What not to do

• Pitch "we replaced NUO" or share a feature matrix aimed at his retail buyers.
• Ship a polished paid Mac App Store stemmer with his exact UX and our CLI under the hood.
• Use his brand in marketing without a direct okay.

One-line positioning for Alex: We built the overnight conveyor belt for the same stem files your app teaches DJs to want; we send users who want the GUI to you.



How to build it with Xcode (practical ladder)

You do not need a full Swift rewrite of Mel/BS-RoFormer on day one. The factory stays Python in stems/.venv.

Step 1 — Droplet without Xcode (fastest)

Automator → Application → Run Shell Script → receive files and folders → invoke the stems venv py.exec.separate --path "$1" --execute. Save as STEMIT Drop.app under ~/local_tools/stems/ (off-repo).

Step 2 — Xcode as a launcher shell (recommended "real app")

Create a macOS App (Swift + SwiftUI or AppKit):



Do not embed the .venv inside the app bundle in git. Resolve the stems repo at runtime (or a user preference), same as ix stems_path.

Step 3 — Optional polish (later)

• Notarize signed app for Gatekeeper.
• Shortcuts action: "Stem folder" calling the same shell stub.

Step 4 — What Xcode is not for here

• Reimplementing separation (stay on audio-separator in Python).
• Replacing Traktor or NUO features inside the app.
• Network APIs or cloud upload (loopback / local disk only).



Status (implementation)



NUO contrast: GUI, no CLI, no .m3u — this factory is the unattended layer.



Technical appendix


STEMIT baseline

• Full STEMIT: Music.app → hardlink to ~/Music/stems_audio/Artist/Album/ → queue → factory (ix stemit).
• Droplet shortcut: folder → py.exec.separate --path only.
• After batch: ix stemit --sync-playlists, CRATER, etc. (decks quit).

Outputs: {name}.stem.m4a; Rekordbox {name} - vocals.m4a / {name} - instrumental.m4a when Mel finds voice.

Performance (already in code)

Hardlinks; ~3.5–4 min/track on M-series; skip existing stems; 45 min max length; one separate process; RunLogger memory trim; extract --no-gui under batch. Details: ix docs/crate.md, stems docs/35k-stem-throughput.md.

Guards

Local only; never write Apple Music media; one factory at a time; FairPlay skip.

Checklist

• docs/examples/stemit-droplet.sh in ix (shell shim).
• Automator or Xcode app in ~/local_tools/stems/.
• Optional ix_crate stemit-folder for hardlink policy.
• Link from stems RUNBOOK and ix crate.md.

References

• ixamal/stems — py/exec/separate.py, NUO settings notes
• ixamal/ix — STEMIT, BABYLON, CRATER


---

## Bizdev

Doc: https://docs.google.com/document/d/1-fyR1uESAW1EoKdktgz37V_jf8j5xLHTVU18TmqGo8o/edit

Business Development V2


Alkalurops - Business Development

Establishing a formal business identity for Alkalurops requires evaluating the appropriate legal entity structure and completing the necessary state and federal registrations. This document outlines the key regulatory resources provided by the Texas Secretary of State and the Internal Revenue Service (IRS), followed by an analysis of the optimal structure and a step-by-step walkthrough for completing the filing process online.

Key Registration Resources & Forms

The following links and resources provide the foundational legal forms, instructions, and tax guidelines necessary to register and set up the business identity for Alkalurops:
• Texas Secretary of State - Business Organizations Code FormsThe main landing page for all business entity filing forms under the Texas Business Organizations Code (BOC). This resource provides downloadable PDF forms and online filing links for forming corporations, limited liability companies, partnerships, and other legal structures in Texas.
• Certificate of Formation - Professional Corporation (Form 203 Instructions)Instructions for filing Form 203 to incorporate a Professional Corporation (P.C.) in Texas. Professional corporations are specifically designed for licensed professionals (e.g., physicians, attorneys, CPAs) offering specialized professional services.
• Certificate of Formation - Limited Liability Company (Form 205 Instructions)Instructions for filing Form 205 to form a Limited Liability Company (LLC) in Texas. An LLC provides liability protection similar to a corporation with flexible, pass-through taxation options similar to a partnership.
• Form SS-4: Application for Employer Identification Number (EIN)The official IRS paper application form for requesting an Employer Identification Number (EIN). An EIN is a unique nine-digit tax identification number required for opening business bank accounts, hiring employees, and filing federal tax returns.
• IRS - Starting a Business Checklist & GuideAn official federal guidance portal covering basic tax requirements for small business owners, including choosing a business structure, understanding employer tax responsibilities, and maintaining proper accounting records.

Entity Analysis & Strategic Recommendation

When forming Alkalurops, choosing between a Limited Liability Company (LLC) and a Professional Corporation (P.C.) depends on the nature of the business and cost requirements.

1. Limited Liability Company (LLC) + EIN (Recommended Option)

• Cost: $300 state filing fee (Form 205 with the Texas Secretary of State). Obtaining an EIN from the IRS is free via the online application.
• Liability Protection: Protects personal assets (home, savings) from business debts and lawsuits.
• Taxation Flexibility: Default "pass-through" taxation (profits/losses reported on personal tax returns, avoiding double taxation). Can optionally elect S-Corp tax status later if profits grow significantly.
• Admin Burden: Minimal ongoing governance requirements (no mandatory annual board meetings or formal corporate minutes).

2. Professional Corporation (P.C.)

• Cost: $300 state filing fee (Form 203).
• Applicability: Mandatory only if the business renders specific state-licensed professional services (such as doctors, lawyers, certified public accountants, or architects).
• Admin Burden: Higher corporate governance requirements, including formal corporate bylaws, regular board meetings, stock issuance, and detailed meeting minutes.

Conclusion

For most commercial endeavors, forming a Texas LLC paired with a free federal EIN is the most cost-effective, flexible, and protective path forward. Unless Alkalurops provides a state-regulated licensed service requiring a P.C. setup, the LLC structure offers identical liability shielding with significantly lower administrative overhead.

Step-by-Step Walkthrough: Forming Your Texas LLC & Getting an EIN


Part 1: Name Availability Check & Preparation

• Confirm Business Name Availability: Verify that "Alkalurops LLC" (or your preferred variation) is distinguishable from existing Texas registered entities. You can run a search on the Texas SOSDirect portal or Taxable Entity Search.
• Designate a Registered Agent: Choose a Registered Agent with a physical street address in Texas (not a P.O. Box). You or another owner can serve as the registered agent, or you can hire a professional registered agent service.

Part 2: Filing Form 205 via SOSDirect (Texas Secretary of State)

• Log into SOSDirect: Go to the Texas SOSDirect filing portal (SOSDirect Portal) and log in or register a user account.
• Navigate to Business Organizations: Select the Business Organizations tab, then choose Filing Options and select Certificate of Formation - Domestic Limited Liability Company (Form 205).
• Complete Entity Details:
• Entity Name: Enter "Alkalurops LLC" (must contain "Limited Liability Company", "LLC", or "L.L.C.").
• Registered Agent & Office: Enter the name and physical Texas address of your registered agent.
• Governing Authority: Choose whether the LLC will be Member-Managed (managed directly by owners) or Manager-Managed (managed by appointed managers). List the names and addresses of initial members/managers.
• Purpose Statement: State a general legal purpose (e.g., "The purpose for which the company is organized is the transaction of any and all lawful business for which limited liability companies may be organized under the Texas Business Organizations Code.").
• Submit Payment: Pay the **$300** state filing fee (plus standard convenience credit card processing fees).
• Receive Approval: Processing typically takes 2–4 business days electronically (or instantly if expedited online). You will receive an official stamped Certificate of Filing and certified copy.

Part 3: Obtaining Your Federal EIN from the IRS (Free)

• Access Official IRS Portal: Go directly to the official IRS Online EIN Application page (IRS EIN Online Portal). Note: The application is open Monday through Friday, 7:00 a.m. to 10:00 p.m. Eastern Time.
• Select Entity Type: Select Limited Liability Company (LLC) as the structure.
• Provide LLC Information: Specify the number of members (1 for single-member, 2+ for multi-member) and state where the LLC is formed (Texas).
• Identify Responsible Party: Provide the legal name and SSN/ITIN of the principal owner/responsible party.
• Specify Business Details: Enter the primary business location, trade name (if any), and starting date.
• Download Official Confirmation: Select the option to receive your EIN online immediately via PDF (Form CP 575). Download and save this document immediately—you will need it for opening business bank accounts.

Part 4: Post-Formation Checklist

• Draft an Operating Agreement: Create an internal LLC Operating Agreement outlining ownership percentages, profit distribution, and voting rights (not filed with the state, but necessary for bank accounts and clear governance).
• Open a Business Bank Account: Take your stamped Certificate of Formation, approved EIN confirmation letter, and Operating Agreement to your bank to open a dedicated business checking account.
• Register for Texas Taxes: Register with the Texas Comptroller of Public Accounts for Sales Tax Permitting or Franchise Tax reporting if applicable.


---

## Lighting prototype (emc²)

Doc: https://docs.google.com/document/d/1qT0UQWdj_IOSDBoQxaIKBwZbG0ES3TcCnYmNBHQtOPM/edit

Alkalurops - E=mc^2


Alkalurops - E=mc^2

Alkalurops product exploration: emc² — vibe-driven USB lighting and crowd mood color for wedding and small-event DJs. USB DMX on the show Mac, BlackHole audio, and a reality-based facial combo library from iPhone capture (not generative filler). Started November 18, 2026.

What this document is

Product ideation and RP scope for emc². Not a public spec in git yet. Code will live in a future repo (emc2), separate from ix (crate and rehearsal control plane).

Companion context: Alkalurops — DJ Tools (DMX hardware notes, Nov 2026). Alkalurops — 3D Tools (Floor / UE later). ComfyUI stays off the live path for this wedge.

One line

Master audio sets pulse and brightness; collective mood (from real face combos) tints RGB on USB DMX lights.

Why pivot here

• Sound-to-light apps are crowded; crowd-tinted wash plus any deck via BlackHole is a clearer hook.
• Live diffusion (Comfy) is the wrong latency class for a booth.
• A combo library you record yourself is the variability model: FACS as library semantics, not a single smile detector.

POC spine (one show Mac)

BlackHole → audio analyzer → OSC /audio/*
iPhone capture → combo library (target ~10k) → mood RGB → OSC /vibe/*
Light mapper (/audio + /vibe) → USB DMX → kit

DJ laptop Wi‑Fi off is fine. Lights use USB DMX on the show Mac. Guest phones are a later layer on venue LAN—not on the DJ USB audio path.
• Audio: BlackHole master (Rekordbox, Traktor, Music.app, etc.) → RMS, bass, onsets → dimmer, chase, flashes.
• Vibe: Prerecorded combo replay → later live phones on LAN → RGB tint (happy → green, sad → blue, angry → red).
• FACS lib and combo variability

Mood comes from combinations of facial morph weights, not one knob per emotion.

Authoring space: Full morph vocabulary (ARKit live coefficients plus derived combos in our JSON lib). Combos are sparse recipes over that space; many combos can overlap.

RP truth set: Prerecord ~10,000 snapshots from your iPhone—real lighting, real angles, glasses on/off, booth-like expressions. Not random synthesis or LLM guesses.

Storage (concept): combos/manifest.json (version, key order, count); combos/shards/*.json (one line per snapshot: id, timestamp, weight map, optional tag).

Use in software (order): (1) Replayer — pick snapshot id, run mood → RGB, drive DMX. (2) Nearest neighbor when iOS exists. (3) Optional tags only where useful.

What leaves the phone (later): mood scores + confidence—not full vectors to the venue unless debug/pro mode.

Lighting kit (MVP hardware)

• USB DMX dongle (Enttec Open DMX or DMXKing ultraMicro) — Mac → universe.
• One RGB PAR or bar (3–7 channel) — visible proof.
• Optional desk WS2812 + serial — dev without DMX.

Sanity check with Lightkey or QLC+ before custom daemon code.

RP done when: 
• PAR shows solid RGB over DMX.
• BlackHole + music → brightness follows energy.
• Combo replayer shifts tint while audio runs.
• One mapper merges both buses.

Wiring plan (desk rig + audio tap)

• Physical hookup: S88 stays direct to the Mac on its wall wart, S8 stays on the dock, FLX10 stays on its own USB. The FLX10 is not in the DMX path.
• DMX: the ultraDMX MAX goes into a free USB port on the Mac or the UGREEN TB4 dock (USB-C, or USB-A with the included cable). It is not an audio device, so no aggregate changes.
• Chain: dongle → 10 ft 3-pin DMX → PAR 1 DMX In, then PAR 1 DMX Out → PAR 2 → PAR 3 → PAR 4. Four cables total. Optional 3-pin DMX terminator on PAR 4's DMX Out if the cheap fixtures flicker.
• Addresses: PARs in 7-channel DMX mode at 1, 8, 15, and 22. One universe, 28 of 512 channels used.
• Parts (in my Amazon cart, not bought yet): DMXking ultraDMX MAX $110.00. Czgor 36-LED RGB PAR 4-pack $55.96. 4× Chauvet DJ 3-pin DMX cable, 10 ft, $11.99 each ($47.96). Subtotal $213.92 before tax. BlackHole and QLC+ are free.
• Audio tap (Traktor): Internal mode gives one pair each for Master, Monitor, and Record, and Record carries the master mix (NI Traktor Pro 4 manual, Preferences → Output Routing). I don't send master twice. emc² reads the Record tap I already use for 11a.
• Tap settings: Traktor Output Record stays 7 / 8 (Out 6 / Out 7) on Traktor S8 + BlackHole, which is BlackHole 16ch 3–4. The emc² analyzer opens BlackHole 16ch input channels 3–4 at 48 kHz, read-only. Master 1–2, Monitor 3–4, and Input D 11/12 don't change.
• Tap tradeoffs: Record stays connected at 7/8 during a set instead of idling at not connected. Maschine In 2 keeps hearing it with input monitor off, same as 11a today. The analyzer must accept 48 kHz and never set the BlackHole sample rate. If Channel D is up, the analyzer hears it too, because Record is the full master mix.
• Not doing: a Multi-Output or new aggregate (risks the working 16ch graph), Record 5/6 (feedback with D), External mixing mode, or cabling the S8's analog out back in.
• Rekordbox later: parked 11b path, FLX10 PC MASTER OUT + BlackHole 2ch, never 16ch. emc² reads BlackHole 2ch then.
• Don't break the rig: stay off BlackHole 16ch 1–2 (KK and Maschine → Channel D) and leave 5–6 for the FLX10 bridge. No aggregate edits without an Audio MIDI Setup snapshot first. Never edit rekordbox Aggregate Device. Rekordbox stays on DDJ-FLX10. Change one layer at a time and rerun the runbook proof (tone, A stem, S88 on D) after each.

OSC schema (show Mac, loopback)

Bind 127.0.0.1 only (same discipline as ix runtime).

Audio

• /audio/rms — master brightness (0–1)
• /audio/bass — kick weight
• /audio/onset — flash / snap (0/1)
• /audio/bpm — optional, later. 
• Vibe (RGB schema)
• /vibe/r — angry (0–1)
• /vibe/g — happy (0–1)
• /vibe/b — sad (0–1)
• /vibe/confidence — classifier confidence

Light (debug)

• /light/rgb — r, g, b 0–255 after mapper
• /light/dim — final dimmer after audio multiply

Mapper v1: dim = clamp(/audio/rms * gain, 0, 1); R_out = /vibe/r * dim * 255 (same for G, B); onset → brief dim boost or white mix.

Future: wired show laptop reads OSC from a DJ machine; not required for desk RP.

Software modules (emc²)

• capture (iOS, later) — record blend snapshots to JSONL.
• combos (Mac) — load shards, replayer, NN index.
• mood_rgb — vector or match → (r, g, b).
• audio_osc — BlackHole in → /audio/*.
• mapper — audio × vibe → RGB + dim.
• dmx_usb — fixture profile → universe.

POC without Wi‑Fi: phone records at home → Mac replays combo timeline while BlackHole plays a playlist → PAR follows brightness + tint.

Capture ladder

• Stage 0 (50 combos) — DMX + replayer.
• Stage 1 (500) — NN / match feels stable.
• Stage 2 (~10,000) — variability story is empirical.

Recording process (Face Cap → POC)

• Goal: fill the combo library from Stage 0 to Stage 2 with real iPhone capture in Face Cap, landing straight in combos/manifest.json and combos/shards/*.jsonl.
• Tool: Face Cap (Bannaflak) on an iPhone with the TrueDepth camera. It records 52 ARKit/FACS blendshapes (browInnerUp through tongueOut), plus head rotation and eye motion. Free to try, export included; unlock is $8.99/month or $69.99 one-time.
• Path A, preferred (live OSC): Face Cap streams /W [blendshape index, value], /HR (head rotation), /ELR and /ERR (eyes) to the Mac. A small emc² recorder writes JSONL shards directly. No export step.
• Path B, backup (TXT export): export each take as Face Cap's text format, then batch-convert to shards with a converter script.
• Link: iPhone Personal Hotspot over USB with the Mac joined to it. Stable, no venue Wi‑Fi. The recorder listens on its own port, not ix_runtime :9000.
• Take naming is the auto tag: mood_setting_glasses_##, for example happy_kitchen_glasses_01 or sad_booth_noglasses_03. The recorder copies the take name into every snapshot's tag.
• Sampling: ARKit tracks at up to about 60 fps, so neighboring frames are near-duplicates. Keep 2–5 snapshots per second per take, and drop any frame too close to the last kept one.
• Variety per session: 3+ lighting setups (daylight, warm room, dim or colored party light); angles (straight on, about 30° to each side, from below like a phone on a table); glasses on and off; distance (arm's length vs. across a table); moods (happy, neutral, sad, angry, hyped or surprised, singing along).
• Volume plan: Stage 0 (50) is one 10-minute session, hand-picked. Stage 1 (500) is one session across 3 lighting setups. Stage 2 (~10,000) is about 1–2 hours of short 30–60 second takes over several sessions.
• Snapshot line (JSONL): id, ts, take, tag, w (52 blendshape weights 0–1), head (rx, ry, rz), eyes. manifest.json holds version, frozen key order (Face Cap index 0–51), and count.
• Labeling: the take tag is the first-pass mood label. mood_rgb maps blendshape combos to /vibe/r, /vibe/g, /vibe/b, and nearest neighbor matches against the labeled library.
• Diversity: the library starts as my face only. Add a few willing friends and family, with consent, before claiming crowd variability.
• Privacy: turn Face Cap's reference video off for library takes. Weights only, kept local, matching no cloud face storage for v1.
• Done when: the recorder writes valid shards from a live take, and the replayer reads them and shifts PAR tint while BlackHole drives brightness.

Relationship to Alkalurops Floor

• emc² = wedge product (kit + vibe + USB lights).
• ix = crate, schemas, rehearsal UI; may reference OSC patterns, not wedding product marketing.
• Floor / UE / Comfy = subscribe to the same param bus later (/vibe/*, /audio/*); not in v1 live loop.

Security and booth rules

• OSC and control HTTP on 127.0.0.1 on the show Mac.
• No cloud face storage for v1; on-device capture, scores or snapshots exported by you.
• Crowd Wi‑Fi is optional infrastructure (travel router), not required for first RP.

Explicitly later

App Store, pricing, venue tiers. Community outreach. Multi-universe Art-Net, movers, UE previz. Live multi-phone aggregator on LAN.

Open questions

• Freeze morph key list vs 52 live + derived features in JSON.
• Port plan vs ix_runtime on :9000 (router or dedicated emc² port).
• When to create emc2 GitHub remote and first daemon commit.

Revision log

• 2026-11-18 — Initial exploration doc from ix / Alkalurops lighting + vibe pivot.
• 2026-11-18 — Workspace copy; formatting aligned with Alkalurops — DJ Tools.
• 2026-11-19 — Added Recording process (Face Cap → POC) after the Capture ladder.
• 2026-11-19 — Added Wiring plan (desk rig + audio tap).


---

## DJ software setup

Doc: https://docs.google.com/document/d/1q0-lRn4IqbL74T3MG0EB6mLaXQp0yH9sWnuFfq2ywxM/edit

Alkalurops - Technical Architecture


Alkalurops - Technical Architecture

Context & Prompt for Cursor / Grok Development · Supersedes the earlier “Technical Architecture & ComfyUI Pipeline” doc (same core stack; V2 adds business, events, and roadmap).

Executive Summary & Vision

Alkalurops is an open-source research and engineering project (Apache 2.0) bringing real-time, generative AI visuals directly into live DJ/musician booth environments without audio dropouts or performance lag.
We are leveraging a modular, edge-accelerated pipeline connecting local generative models (ComfyUI) with control protocols (OSC/MIDI) and real-time 3D compositing engines (Unreal Engine 5).

Technical Architecture & Stack

[ DAW / DJ Software (e.g., Ableton) ]       │        │ (OSC / MIDI over local network)       ▼[ ComfyUI Node Pipeline ] ◄── Optimized via Apple MPS / TensorRT / LCM / SDXL Turbo       │       │ (Live Video Stream via Syphon / NDI)       ▼[ Unreal Engine 5 / TouchDesigner ] ◄── Real-time 3D Lighting, Particle FX (Niagara)       │       ▼[ Live Stage Output ]

Target Environment & Hardware Constraints

• Platform: macOS (Apple Silicon: M-series Max/Ultra architecture).
• AI Execution: PyTorch with Apple Metal Performance Shaders (MPS) acceleration (--force-fp16).
• Performance Goal: High-fps, ultra-low latency frame generation at lower latent resolutions (e.g., 512x512) streamed out via Syphon/NDI to secondary real-time engines for scaling.

Cursor Workflow Task Requirements

I am building this project inside Cursor IDE on macOS. Help me architect and implement the initial Python/C++ scripts and custom ComfyUI nodes for this pipeline:
• OSC Listener Custom Node for ComfyUI:
• Create a lightweight Python node for ComfyUI that listens on a local UDP port for incoming OSC signals (BPM, frequency bands, stem isolation metrics from Ableton/Traktor).
• Dynamically route these OSC floats into prompt weights, denoise levels, or latent seeds without locking the execution thread.
• Syphon / NDI Frame Exporter Node:
• Implement an output node in ComfyUI that takes generated image tensors directly from memory and streams them out via Syphon (macOS native shared memory) to pass frames instantly to Unreal Engine 5 or TouchDesigner with minimal CPU overhead.
• Optimization Strategy:
• Keep memory overhead minimal to allow simultaneous execution of memory-heavy DAWs and live rendering software on Apple Silicon unified memory.

Instructions for AI Assistant (Grok / Cursor)

• Provide clean, modular, and well-commented Python 3.11 code.
• Use standard PyTorch, python-osc, and native macOS Syphon bindings (syphon / Metal where applicable).
• Focus on deterministic execution, threading isolation for network listeners, and low-latency performance patterns.

Business Strategy, Market Positioning & IP Strategy


1. Market Opportunity & Positioning

While existing tools like Visual Lab Pro (procedural GLSL shader DAW plugins) or traditional VJ setups require heavy manual setups or offer rigid mathematical visuals, Alkalurops sits at the convergence of live audio performance and edge AI. We provide reactive neural intelligence—generating and altering entire artistic worlds in real time based on sound parameters.

2. Open Core Business Model (Apache 2.0)

• Free / Open Source Core: The CLI engine, OSC nodes, and base Python pipeline remain open-source under Apache 2.0 to foster rapid developer and VJ community adoption.
• Commercial Standalone Application: A one-click, GUI-driven desktop application (macOS/Windows) for performing artists who want plug-and-play visual generation without command-line configuration ($20–$50/mo SaaS or $300 license).
• Enterprise & Venue Licensing: Turnkey venue/stage installations, multi-display mapping support, and custom fine-tuned LoRA model training for festivals and production companies.

3. IP Protection & Patent Strategy

The Apache 2.0 license allows filing utility patents on novel architectural breakthroughs (e.g., zero-latency audio-stem tensor modulation, custom GPU memory-paging algorithms for Apple Silicon execution) while maintaining an open-source core. This creates a defensive patent moat while preserving high enterprise acquisition value.

Industry Events, Learning & Networking Strategy


1. Target Conferences & Summits

• MUTEK Montréal (Late August): Primary target event (~$1,200–$1,800 USD total budget). The daytime MUTEK Forum provides high-density networking, TouchDesigner masterclasses, and AI workshops alongside cutting-edge 360° dome performances at the SAT (Société des arts technologiques).
• TouchDesigner Summits & Community Events: Essential for connecting with the real-time visual engineering community and technical VJ leaders.
• ADE (Amsterdam Dance Event): Long-term target for electronic music industry scale and stage tech integration.
• Gray Area Festival (San Francisco, CA): Accessible West Coast hub for creative coding and open-source AI media research.

Long-Term Stretch Goals: TouchDesigner Integration

Derivative's TouchDesigner represents an ecosystem integration opportunity rather than a competitor. Derivative operates on a traditional closed-source B2B license model ($600 Commercial / $2,200 Pro), serving the top 1% of stadium touring acts and visual engineers.
Alkalurops acts as a specialized AI engine plugging natively into TouchDesigner via Spout/Syphon or custom C++/Python nodes. This gives TD artists zero-latency AI visual nodes while capturing the broader 99% market of independent performers running standalone rigs on laptops.

Phased Prototyping Roadmap (Immediate Action Plan)


Phase 1: Local ComfyUI Optimization (MacBook Setup)

• Run ComfyUI natively on Apple Silicon using Python 3.11 with PyTorch MPS acceleration (--force-fp16).
• Configure distilled, ultra-fast models (SDXL Turbo / LCM / Flux.1 [schnell]) for 1–4 step latent generation at 512x512 resolution.
• Integrate a lightweight OSC listener node receiving floating-point variables (audio amplitude, frequency bands) over UDP (127.0.0.1:8000).

Phase 2: High-Speed Texture Passing (ComfyUI ↔ Unreal Engine 5)

• Enable a macOS Syphon / NDI frame exporter node in ComfyUI to pass live tensors directly through unified memory with zero disk I/O latency.
• Configure the NDI / Syphon receiver plugin in Unreal Engine 5 and bind the incoming stream to a Dynamic Material Instance.

Phase 3: Unreal Engine 5 Compositing & Stage Reactivity

• Map live AI diffusion materials onto 3D LED panels, projection meshes, or stage geometry inside UE5.
• Overlay audio-reactive Niagara particle effects and real-time environment lighting driven by the same OSC audio channels.


---

## Who we are

Doc: https://docs.google.com/document/d/1Aba566mpOjB-J9p4gHofwhyOzHnS8Vre7w5jKePxrOs/edit

Alkalurops - Integrated About Us Page


Alkalurops - Integrated About Us Page

Real-Time Generative Visual Infrastructure. Zero Latency. Driven by Edge AI.

What We’re Building

Live music performance has an immense problem: visual production is either rigid and pre-rendered, or expensive and complex enough to require a dedicated VJ setup.
Alkalurops is an open-source research and engineering effort (Apache 2.0) to bring real-time, generative AI visuals directly into the booth. We are developing a lightweight, edge-accelerated pipeline engineered to run alongside memory-heavy DAWs and DJ software on a single laptop—generating dynamic, audio-reactive 3D environments and textures live, without risking audio dropouts or hardware crashes.

The Ethos & Origin


In Frank Herbert’s Dune, Ix is the ninth planet orbiting the star system Alkalurops—a world operating on the razor-edge of technological taboo. In a universe governed by the commandment "Thou shalt not make a machine in the likeness of a human mind," Ix stood out for building the advanced hardware and technology that everyone else depended on, yet feared.

We named this project Alkalurops as an intentional, ironic statement. Modern AI is increasingly surrounded by a similar aura of anxiety, fear, and outlaw-style stigma. We reject the idea that computational models must replace or counterfeit human agency. Instead, Alkalurops reclaims this technology as a real-time, symbiotic instrument—bringing machine execution into direct, harmonious extension of the artist's live performance.


The Technical Architecture

Current generative models are too heavy, too slow, or too reliant on cloud connectivity for live stages. Alkalurops bridges this gap through a modular, edge-AI stack:
• Edge-Optimized Local AI (ComfyUI & PyTorch): Quantized diffusion pipelines (SDXL Turbo / LCM / Flux.1) accelerated via Apple Metal Performance Shaders (MPS) and TensorRT for ultra-low latency frame generation.
• Zero-Latency Audio Modulation (OSC & MIDI): Direct synchronization with live DAW stems, frequency bands, and performance metrics via Open Sound Control (OSC) over local UDP networks.
• Real-Time 3D Compositing (Unreal Engine 5): Live zero-memory-copy frame streaming via Syphon/NDI into Unreal Engine 5, combining generative AI textures with deterministic lighting and Niagara particle dynamics for stage safety.

Commercial Vision & Platform Strategy

Alkalurops operates on an Open Core model designed to democratize high-end production for independent creators while scaling enterprise stage infrastructure:
• Community Core (Apache 2.0): Free, transparent, and extensible pipeline for producers, VJs, audio engineers, and machine learning researchers.
• Commercial Standalone App: A plug-and-play, one-click desktop application giving working performers instant access to local AI visuals without command-line configuration.
• Enterprise & Venue Integration: Turnkey stage solutions and custom node modules for large-scale venues, festivals, and TouchDesigner media servers.

Open Source & Community First

We believe live performance tools should be open, accessible, and resilient. Alkalurops is built transparently under the Apache 2.0 License—inviting artists and developers worldwide to collaborate, contribute, and shape the future of real-time visual art.


---

## Biz competition

*Not exported — MCP account could not read this doc. Open and paste here, or re-run export signed in as david@alkalurops.org.*

Doc: https://docs.google.com/document/d/1fesyFG6p0XEdStoJnJm6ZcphVYaHeY5i6C1h8K7ix0/edit
