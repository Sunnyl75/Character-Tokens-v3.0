# Mume Avatars 1.0

Research, prompts and image outputs from the MMapper subrace-avatar conversation of 12 December 2026.

**Start with [AVATAR-STANDARD.md](AVATAR-STANDARD.md).** It records the approved tight crop and the requirements for all future character portraits.

## Mount naming and additional options

[Mount naming](MOUNT-NAMING.md) records the confirmed Mount-Species-Variety rule: game descriptor first, visible coat colour/pattern only when no descriptor exists, and no Generic labels. Dales and the other listed filenames are corrected without changing image pixels. [Additional mount artwork options](research/mount-artwork-options.csv) are recorded for future work.

## Companion mobs, pets and quest followers

[Companion mob review](research/COMPANION-MOB-REVIEW.md) records gameplay-log evidence, quest followers and missing individual mobs. [Mob image standard](MOB-IMAGE-STANDARD.md): generate only missing mobs, as full-body images on alpha, from their own MumeDB long descriptions. Existing Mob images stay with their current identities; player portraits and other mobs are not adaptation bases. [Coverage table](research/companion-mob-coverage.csv) and [all 22 existing Mob images](research/mob-image-inventory.csv) distinguish verified use, guide recommendations and unresolved cases. The huge stone giant is held out because sources conflict about its current charmability.

[MumeDB description checks](research/MUMEDB-DESCRIPTION-REVIEW.md) and [four missing-mob prompts](prompts/missing-mob-prompts.csv) record the first exact description matches; other individual descriptions remain pending.

## Candidates ready for review

[For Review](For%20Review/README.md) contains 34 race-gender-subrace named candidates, with source/edit notes and the approved bearded Firebeard as the primary female Firebeard. The older beardless source is retained under Alternatives.

## Mount copies

[For Review / Mounts](For%20Review/Mounts/README.md) contains all 15 mount images with corrected names. The brown-and-white horse uses Skewbald rather than Pinto, and Dales is corrected. Image pixels and alpha are unchanged.

## Existing mob copies

[For Review / Mobs](For%20Review/Mobs/README.md) contains all 22 existing Mob PNGs, with source mappings and hashes. Pixels, dimensions and alpha are preserved. Only the cat filename separators/case and mercenary prefix case are normalised. Existing images remain assigned to their current mobs.

## Approved image

![Approved female Firebeard — tight crop](images/Dwarf-F-Firebeard.png)

[Initial wider version](images/Dwarf-F-Firebeard-initial.png) is kept as an earlier variant. Both are original 1254 × 1254 RGBA outputs with verified alpha transparency.

## Contents

| Path | Contents |
|---|---|
| `AVATAR-STANDARD.md` | Approved crop, style, clothing and confirmed corrections |
| `prompts/STYLE-PROMPT.md` | Current master prompt, exclusions and edit template |
| `prompts/FIREBEARD-GENERATION-LOG.md` | Exact generation and crop-edit instructions for the two images |
| `prompts/mume-subrace-prompts.csv` | 42 copy-ready male/female prompts, candidates and actions |
| `prompts/mume-subrace-plan.json` | Structured research, prompts, source URLs and reuse decisions |
| `research/mume-subrace-portrait-plan.md` | Full research and per-category prompt notes |
| `research/mume-subrace-portrait-review.html` | Self-contained visual report with all 125 original image previews; download and open in a browser |
| `research/mume-token-image-audit.csv` | Dimensions, alpha statistics and hashes for 125 original PNGs |
| `research/contact-sheets/` | Five review contact sheets of the existing images |
| `images/manifest.json` | Generated image provenance, dimensions, alpha checks and hashes |
| `tools/build_report.py` | Rebuilds the research files from the recorded category data |
| `tools/package_outputs.py` | Validates and rebuilds the accompanying ZIP archive |
| `FILE-MANIFEST.json` | SHA-256 and size of current unpacked package files, including For Review |
| `mume-token-research-and-prompts.zip` | Initial conversation-package snapshot; later For Review copies are in the repository separately |

## Character personality

All 42 player portrait prompts now include individual personality subtext, expression, posture and gaze. [Personality cues](prompts/character-personality.json) provide subtle variety within the approved tight crop; the CSV, JSON, Markdown plan and visual report carry the same cues. These are individual art choices informed by cultural context, not claims of uniform racial temperament. Existing and approved images are not queued for regeneration solely for this update.

## Status

The approved female Firebeard is the first generated character in this set. The other category prompts are preparation for later image generation. Current workload: **9 direct reuses, 23 adaptations, 10 new portraits** across 42 slots, plus two existing bear-form reuses.

Noldor dark-hair edits and corrections to the existing Morruhk filenames are recorded requirements, not completed changes to the legacy `Tokens/` assets. No old token is replaced by adding this folder.

Source URLs and reading notes are retained in the research report rather than republishing complete external help pages.

The report and all 42 prompts have been updated to use the approved tighter crop. MUME-specific facts, supplementary Tolkien references and proposed art direction are kept distinct in the dossiers.

## Rebuild

From this folder, run `python3 tools/build_report.py` (requires Pillow), then `python3 tools/package_outputs.py`. The first script reads the original repository tokens from `../Tokens/`, regenerates the research tables and report, and keeps the archived original image audit as input. The second validates all 42 prompts and both images, writes the file manifest, and rebuilds the ZIP.
