# Changelog

All notable changes to the **Omnitrix — Ben 10 Pet for AntiGem** repository are
recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

The pet pack version is independent from repository/documentation updates.
The current pack version is **1.0.1**.

## [Unreleased]

## [1.0.1] - 2026-12-27

### Added
- Animated demo GIF (`docs/demo.gif`) showing idle → activation → transformation
  → Heatblast and a random run through all 10 classic aliens.
- Gallery of all 10 classic aliens as individual cards (`docs/aliens/*.png`)
  and a combined grid (`docs/aliens-grid.png`).
- Custom 1280×640 social preview image (`docs/social-preview.png`).
- GitHub Pages landing page in `docs/index.html` with install steps, feature
  overview, alien gallery, FAQ and fan-use notice.
- `tools/validate.py` and GitHub Actions workflow (`.github/workflows/validate.yml`)
  to validate the store index, pack sheets, zip contents, checksums and docs assets.
- `dist/omnitrix.zip.sha256` download checksum.
- `LICENSE-CODE` (MIT) covering original code, tooling, metadata and docs —
  explicitly excluding the official Ben 10 artwork and images containing it.
- README FAQ, screenshot gallery, checksum verification steps and live docs link.

### Changed
- Updated the pet pack author and source metadata to **`RDNRDEV`** and rebuilt
  `dist/omnitrix.zip` (5,552,363 bytes, SHA-256
  `9f85189d6c9a0308c58eee76f8ee3061b9b4241c885c1e15a6a1ce92f6d03459`).
  Artwork and animation data are unchanged.
- Removed the previous v1.0.0 release and zip that contained the earlier
  author metadata, and rebuilt the public Git history so the earlier pack zip
  is no longer present in any commit.
- Renamed the GitHub account to **`RDNRDEV`**; updated repository, Pages,
  store metadata and documentation links to the new handle.
- Expanded `NOTICE.md` with the code/artwork split license explanation.
- Clarified that the artwork remains **fan-use only, not for sale**.

## [1.0.0] - 2026-12-26

### Added
- Initial public release of the classic **Ben 10 Omnitrix** picture pet for AntiGem.
- Official classic Omnitrix artwork (idle, activated, transforming, logo) and the
  10 original classic alien artworks sourced from the Ben 10 Wiki.
- 36 animations / 185 frames: idle, thinking, working, overdrive, juggling,
  sweeping, notification, attention, error, sleeping, waking, moves, reactions,
  `Hero Time!` special montage and `to<Alien>` transformations for all 10 aliens.
- Random alien transformation on tap / tickle (activated watch → transformation
  burst → logo flash → alien emerge/peak/settle) with name bubbles, sparkles and haptics.
- AntiGem Pet Store source (`index.json`), own-store layout, preview image,
  repository README and fan-use `NOTICE.md`.
- Public GitHub release **v1.0.0** with `omnitrix.zip`.

[Unreleased]: https://github.com/RDNRDEV/omnitrix-pet/commits/main
[1.0.1]: https://github.com/RDNRDEV/omnitrix-pet/releases/tag/v1.0.1
