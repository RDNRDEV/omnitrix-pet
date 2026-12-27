<p align="center">
  <img src="docs/banner.png" alt="Omnitrix — the original Ben 10 pet for AntiGem" width="100%">
</p>

<h1 align="center">Omnitrix — Ben 10 Pet for AntiGem</h1>

<p align="center">
  <a href="https://rdnrdev.github.io/omnitrix-pet/"><img src="https://img.shields.io/badge/site-live-9be32e?style=flat-square&labelColor=0b1510" alt="Landing page"></a>
  <a href="https://github.com/RDNRDEV/omnitrix-pet/releases/tag/v1.0.1"><img src="https://img.shields.io/badge/pack-v1.0.1-9be32e?style=flat-square&labelColor=0b1510" alt="Pack version 1.0.1"></a>
  <img src="https://img.shields.io/badge/36%20animations%20%2F%20185%20frames-9be32e?style=flat-square&labelColor=0b1510" alt="36 animations, 185 frames">
  <a href="https://github.com/RDNRDEV/omnitrix-pet/actions/workflows/validate.yml"><img src="https://github.com/RDNRDEV/omnitrix-pet/actions/workflows/validate.yml/badge.svg?branch=main" alt="Validate pet repository"></a>
  <a href="LICENSE-CODE"><img src="https://img.shields.io/badge/code%20license-MIT-9be32e?style=flat-square&labelColor=0b1510" alt="Code license: MIT"></a>
  <img src="https://img.shields.io/badge/artwork-fan--use%20only-ffb86b?style=flat-square&labelColor=0b1510" alt="Artwork: fan use only">
</p>

<p align="center">
  The original 2005 <strong>Ben 10 Omnitrix</strong> as a smooth floating picture pet for <a href="https://github.com/SantoshKurmi/antigem">AntiGem</a>.<br>
  Official classic watch artwork, the official hourglass logo and all <strong>10 classic aliens</strong> — tap the watch and it transforms.<br>
  <a href="https://rdnrdev.github.io/omnitrix-pet/"><strong>Landing page, install guide & gallery →</strong></a>
</p>

---

## Demo

<p align="center">
  <img src="docs/demo.gif" alt="Omnitrix pet demo: idle watch, activation, transforming energy burst, official logo flash, Heatblast and all 10 classic aliens" width="100%">
</p>

<p align="center"><em>Tap → activated watch → transforming burst → Omnitrix logo flash → random classic alien. The demo loops through all 10 aliens.</em></p>

---

## Install in AntiGem

### From the Pet Store (recommended)

1. Open AntiGem → **Settings → Pets → Pet Store**.
2. Tap **Add source** and paste:

   ```
   https://github.com/RDNRDEV/omnitrix-pet
   ```

3. Find **Omnitrix ⌚** in the store and tap **Get**, then **Use**.

AntiGem reads `index.json` from this repository, downloads `dist/omnitrix.zip`, and checks its SHA-256 before installing. If the source list is empty after reinstalling AntiGem, just add the source again.

### Manually / offline backup

1. Download [`dist/omnitrix.zip`](dist/omnitrix.zip) (or from the [v1.0.1 release](https://github.com/RDNRDEV/omnitrix-pet/releases/download/v1.0.1/omnitrix.zip)).
2. Open **Settings → Pets → Import a pack** and select the zip.
3. Pick **Omnitrix** under **Settings → Pets**.

The zip contains `pack.json` and its 36 sheets at the top level, so it also imports into any AntiGem or dsh-Go picture-pet setup. Keep a copy of `omnitrix.zip` on your phone, pendrive or cloud storage — it is the complete pet and restores offline even if GitHub is unavailable.

> **“Another pet with this id is installed”** means Omnitrix (`omnitrix`) is already installed. Open **Settings → Pets** and select it, or delete the existing copy first if you want to reinstall.

### Verify the download

The SHA-256 of **v1.0.1** `omnitrix.zip` is:

```text
9f85189d6c9a0308c58eee76f8ee3061b9b4241c885c1e15a6a1ce92f6d03459
```

A matching checksum file is published at [`dist/omnitrix.zip.sha256`](dist/omnitrix.zip.sha256) and attached to the release. To verify on Linux/macOS/WSL:

```bash
cd dist
sha256sum -c omnitrix.zip.sha256
# omnitrix.zip: OK
```

---

## What it does

| | |
|---|---|
| **Idle / normal** | Official classic Omnitrix front artwork (smooth, not pixel art) |
| **Thinking** | Official watch with a soft green energy pulse |
| **Working / activated** | Official activated Omnitrix artwork |
| **Overdrive / juggling / sweeping** | Official transforming artwork with the green particle cloud |
| **Notification / attention** | Official green hourglass Omnitrix logo |
| **Error / sleeping / waking** | Shake, dimmed breathing, and wake-up pop of the official watch |
| **Tap left / right / tickle** | Random alien transformation |
| **Hero Time!** | Special move that cycles through all 10 classic aliens |
| **Other moves** | Dance, wave, hop, spin, look, love, happy, surprised, dizzy, angry, eat, yawn |
| **Reactions** | Annoyed and drag animations; soft bob/breathe/glow motion |

### Tap transformation

Every tap left, right or tickle picks one of the 10 aliens at random:

1. Activated watch
2. Official transforming artwork (green particle burst)
3. Official Omnitrix logo flash
4. The real classic alien appears with a green aura and its **name bubble + sparkles + haptics**

### The 10 classic aliens

<p align="center">
  <img src="docs/aliens-grid.png" alt="All 10 classic Ben 10 aliens: Heatblast, Wildmutt, Diamondhead, XLR8, Grey Matter, Four Arms, Stinkfly, Ripjaws, Upgrade, Ghostfreak" width="100%">
</p>

<p align="center">
  <a href="docs/aliens/heatblast.png">Heatblast</a> ·
  <a href="docs/aliens/wildmutt.png">Wildmutt</a> ·
  <a href="docs/aliens/diamondhead.png">Diamondhead</a> ·
  <a href="docs/aliens/xlr8.png">XLR8</a> ·
  <a href="docs/aliens/greymatter.png">Grey Matter</a> ·
  <a href="docs/aliens/fourarms.png">Four Arms</a> ·
  <a href="docs/aliens/stinkfly.png">Stinkfly</a> ·
  <a href="docs/aliens/ripjaws.png">Ripjaws</a> ·
  <a href="docs/aliens/upgrade.png">Upgrade</a> ·
  <a href="docs/aliens/ghostfreak.png">Ghostfreak</a>
</p>

All ten are the official classic-series character artworks from the Ben 10 Wiki, placed in original frames with glow, sparkles and motion — not redrawn approximations.

### Pack details

- Smooth picture pet, 200 × 200 art canvas, **36 animations**, **185 frames**
- ~8.1 MB decoded memory, zero warnings from AntiGem's pet tooling
- Text bubbles and haptics only — AntiGem picture pets do not support custom audio/voice
- `pack.json` schema 1 + `antigem` block; ten `to<Alien>` transformations + `special` Hero Time! montage
- Preview: [`pets/omnitrix/preview.png`](pets/omnitrix/preview.png)

---

## FAQ

**Is Omnitrix in the official AntiGem Pet Store?**
No. The official `antigem/antigem_pets` store requires original characters/artwork with no existing brands, so a Ben 10 fan pet can’t be listed there. It is hosted here as a public community source: add `https://github.com/RDNRDEV/omnitrix-pet` via **Pet Store → Add source** and install it with the same **Get** flow.

**I got “Another pet with this id is installed” — what now?**
That means Omnitrix is already installed. Open **Settings → Pets** and select it, or delete the existing copy first if you want to reinstall from the source.

**Does the pet have sound?**
No. AntiGem picture pets don’t support custom audio or voices. The Omnitrix uses artwork, motion, green glow, sparkles, text speech bubbles (`Heatblast!`, `It's Hero Time!` …) and haptic feedback only.

**How do I back it up or restore it after reinstalling AntiGem?**
Keep `omnitrix.zip` in Downloads, on a pendrive or in cloud storage. To restore: **Settings → Pets → Import a pack** → choose the zip → select **Omnitrix**. If GitHub is reachable, adding the source link again also works.

**What version of AntiGem do I need?**
Any AntiGem build whose Pets settings include **Pet Store → Add source** and **Import a pack** and that supports picture pets (pack schema 1). If those buttons are missing, update AntiGem first.

**Why is the license split between MIT and fan-use?**
The original code, tooling, store metadata and docs are MIT-licensed ([`LICENSE-CODE`](LICENSE-CODE)); the official Ben 10 artwork, logo, characters and names remain © Cartoon Network / Turner Broadcasting System / Warner Bros. Discovery and are shared for non-commercial fan use only. See [Licensing](#licensing) below.

**Can I use it over other apps / home screen?**
The pet runs inside AntiGem. For floating over other apps, enable AntiGem’s overlay option (for example **Show over other apps**) in AntiGem settings; the pack itself does not require extra permissions.

**Can I edit or reuse parts of the repository?**
Yes — scripts, validation tooling, site code and docs are MIT; reuse them freely. If you redistribute artwork or images containing it, keep the fan-use notice and credits, don’t sell them, and don’t claim ownership.

---

## Repository layout

```text
index.json                         AntiGem Pet Store source index
dist/omnitrix.zip                  downloadable pet pack (pack.json + 36 PNG sheets)
dist/omnitrix.zip.sha256           SHA-256 checksum for the pack
pets/omnitrix/store.json           store listing
pets/omnitrix/preview.png          store preview (official watch)
pets/omnitrix/pack/                unpacked pack (pack.json + 36 sheets)
docs/index.html                    GitHub Pages landing page (install, features, gallery, FAQ)
docs/demo.gif                      animated demo (all 10 aliens)
docs/banner.png                     README cover (1280×520)
docs/social-preview.png            1280×640 social card
docs/aliens-grid.png               gallery grid of all 10 aliens
docs/aliens/<slug>.png             individual alien cards (10)
docs/favicon.svg                   landing page favicon
tools/validate.py                  validates store index, pack, zip, checksum and docs
.github/workflows/validate.yml     CI validation on every push / PR
LICENSE-CODE                       MIT license for original code, tooling and docs
NOTICE.md                          credits + fan-use terms for official artwork
CHANGELOG.md                       release notes and repository changes
```

### Validation

Every push and pull request runs `python3 tools/validate.py` via GitHub Actions. It checks:

- `index.json` and `store.json` metadata agree, and hashes/sizes match the actual files
- all 36 animations / 185 frames, sheet dimensions, states, reactions, ten alien transformations and the `special` move
- `dist/omnitrix.zip` contents match `pets/omnitrix/pack/` and contain no unsafe paths
- `dist/omnitrix.zip.sha256` matches the zip
- docs assets exist, have valid PNG/GIF signatures, and the social preview is under 1 MB

Run it locally from the repo root:

```bash
python3 tools/validate.py
```

---

## Licensing

This repository uses two layers:

- **Original code, tooling, metadata and documentation — MIT.** See [`LICENSE-CODE`](LICENSE-CODE). This covers the validation/build scripts, landing page code, store metadata, README and changelog.
- **Official Ben 10 artwork, characters, names and logos — fan use only.** Everything © Cartoon Network / Turner Broadcasting System / Warner Bros. Discovery. Not covered by MIT; not for sale. This includes the pet pack, preview, demo GIF, banner, social preview and alien cards.
- There is **no root `LICENSE` file** claiming an open-source license over the whole repository for this reason.

This is an **unofficial, non-commercial fan-made pet** and is not affiliated with, sponsored by or endorsed by Cartoon Network, Warner Bros. Discovery, the Ben 10 Wiki, or the AntiGem team. It is intentionally **not listed in the official `antigem/antigem_pets` store**; it uses AntiGem's **Pet Store → Add source** community source feature instead. If you are a rights holder and would like this fan pack removed, please open an issue and it will be taken down.

Full image credits and terms: [`NOTICE.md`](NOTICE.md).

---

## Changelog & version

- **1.0.1** — pack metadata update: author and source links now use **RDNRDEV**; `omnitrix.zip` rebuilt (SHA-256 `9f85189d6c9a0308c58eee76f8ee3061b9b4241c885c1e15a6a1ce92f6d03459`). Artwork and animation data are unchanged.
- **1.0.0** — initial public release: official classic Omnitrix artwork, official logo, all 10 classic aliens, random tap transformations, Hero Time! montage, full state and move set.
- Repository polish (demo GIF, alien gallery, landing page, checksum, CI validation, code-only MIT license) is tracked in [`CHANGELOG.md`](CHANGELOG.md).

<p align="center"><strong>It's Hero Time!</strong> ⌚</p>
