# Kilo starter prompt — MUME avatars

Paste the prompt below into Kilo while working in a local clone of `https://github.com/Sunnyl75/Character-Tokens-v3.0`. It authorises local preparation and checks. Paid image calls require a configured provider and an explicit image budget; neither is supplied by this prompt.

---

You are helping me complete the MMapper avatar set in this repository:
https://github.com/Sunnyl75/Character-Tokens-v3.0

Work on my Intel MacBook Pro. Conserve credits, preserve the original artwork, and keep my computer usable. Your first task is to prepare a cheap, resumable workflow and a three-image pilot. Complete the independent local work before asking about missing provider or budget information.

## Start here

1. Check the repository, current branch, working-tree changes and any AGENTS.md instructions. If a clone is already available, use it. Otherwise clone into `~/Projects/Character-Tokens-v3.0` after checking that the destination is unused. Do not overwrite unrelated work or reset a dirty checkout. Use a dedicated working branch when making changes.
2. Read these files under `Mume Avatars 1.0/`:
   - `AVATAR-STANDARD.md` — the authoritative visual and crop requirements.
   - `README.md`.
   - `MOUNT-NAMING.md` when processing mounts: game descriptor first, coat colour/pattern only when none exists, never Generic.
   - `For Review/README.md` and `For Review/review-candidates.csv`.
   - `prompts/STYLE-PROMPT.md`.
   - `prompts/mume-subrace-prompts.csv` and `prompts/mume-subrace-plan.json`.
   - `prompts/FIREBEARD-GENERATION-LOG.md`.
3. View `images/Dwarf-F-Firebeard.png`, the approved crop reference, and appropriate existing portraits in `../Tokens/` relative to the avatar folder. Do not spend tokens reviewing every image repeatedly. The existing research is the starting point; do not restart the race research.

## Non-negotiable visual requirements

- Square, tight head-and-shoulders portraits with a large face/head, crown near the top, shoulders filling the lower corners, and very little chest. Long beard/braid ends may extend beyond the bottom crop. Never shrink the face to fit the entire beard.
- Genuine alpha transparency; no painted checkerboard or solid background.
- Match the existing richly shaded, full-colour inked fantasy-comic style. Use the approved Firebeard for composition and appropriate existing portraits for rendering and anatomy.
- Typical adult adventurers in practical clothing, with minimal class-specific props. Comparable clothing coverage and confidence for male and female portraits.
- Every female dwarf needs a full, beautifully cared-for, elaborately braided beard.
- Correct Noldor defaults to dark brown or black hair. Use Morruhk, not Mohruuk, in new output filenames.
- Preserve the approved Firebeard and all original assets. Never regenerate an approved image merely to crop, rename or resize it.

## Cost strategy

Use local scripts for inventory, copying, naming, deterministic crop/resize/export, alpha checks, contact sheets, hashing and bookkeeping. Use a masked local colour adjustment for Noldor hair if a suitable mask is available; avoid a global hue shift that changes skin or clothes. If a mask is missing, record the needed input and continue independent work.

Use cloud rendering only for genuinely new drawings or substantive image edits. Do not install large diffusion models or attempt local model training on this Intel Mac as the default. Do not buy hardware, rent a GPU, subscribe to a service, or install a large model as part of this task.

Kilo should prepare and launch a script-driven queue, rather than conduct an ongoing agent conversation for each image. Use the installed image tool if it supports reference images, saving to explicit paths, transparent output and adequate cost controls; otherwise prepare a provider adapter. Check current official documentation and the installed Kilo version before choosing model IDs or configuration options. Do not assume old image-model examples remain available, or that an inexpensive coding model can itself render images.

Do not make paid image calls until a provider and an explicit budget are configured. Do not ask me to paste secrets into chat. Use credentials stored locally or environment variables. Keep keys out of prompts, logs and Git. If an existing credential is present, report only that it is configured, never its value.

## Build the small local workflow

Inspect the existing `tools/` scripts before adding more. Prefer a small Python command-line tool, a JSON/CSV queue and a readable Markdown status file. Do not build a web application or database.

The workflow should:

1. Merge the research rows with the current review manifest. There are 42 character slots; the research originally marked 9 Reuse, 23 Adapt and 10 New. The approved generated female Firebeard now fulfils one Adapt slot, leaving 22 other adaptations and 10 New slots before further review. Two reusable bear forms are additional. Derive the working queue from actual files and statuses, and do not queue the beardless alternative instead of the approved Firebeard.
2. Separate unchanged/reusable files, local processing, cloud edits, new generations and items awaiting review. A copied filename does not mean that its required edits are complete.
3. Use `Race-Gender-Subrace.png`, following the current `For Review` conventions. Keep original generation masters. Write proposed outputs to a new staging folder, not over `Tokens/`, the approved images or the original review copies.
4. Record job ID, canonical race/subrace, sex, source and style references, prompt, intended filename, state, attempts, chosen provider/model/settings, returned usage and costs when available, and hashes.
5. Support dry-run and resume. Skip completed or approved jobs. Never regenerate on a rerun without an explicit instruction. Do not launch parallel agents. Run local processing at low priority, for example `nice -n 10`, with conservative worker/thread limits; the batch itself should continue without a live Kilo conversation.
6. Check that exports are square RGBA PNGs with actual transparent pixels. Alpha presence alone is insufficient: create review previews over light and dark backgrounds, and inspect small-token readability. Preserve source alpha during deterministic processing.
7. Make 256 × 256 delivery copies while preserving native-resolution masters. Use explicit crop coordinates or reviewed presets; do not crop blindly to the full-body alpha bounding box. Record crop settings and never silently cut off essential facial features.

## Individual character variation

Use the current assembled subrace prompts and `prompts/character-personality.json`. Carry each slot’s personality subtext, expression, posture and gaze into the job; do not impose a shared calm/alert expression or fixed front-facing pose on the batch. Keep head scale and the approved tight crop consistent. Male/female counterparts have independent cues with comparable agency. These cues are art direction, not universal racial temperament. Do not queue existing reuses or the approved Firebeard solely to change their expression. Mob images retain the separate full-body standard.

## Prepare a three-image pilot

Choose one new human/Half-elven portrait, one new female dwarf requiring elaborate beard work, and one existing-image edit. Use the approved Firebeard and relevant original portraits as references. Save the proposed pilot jobs and complete prompts before making requests.

The first paid run, once authorised and configured, should produce one attempt per job, with a maximum of three image calls. Log failures for review rather than silently retrying. Use a conservative preflight cost estimate and provider-side spending controls where available. Treat delayed usage accounting honestly; do not claim that a local estimate is a guaranteed billing cap.

Use the pilot to measure cost per accepted image, including input-reference charges, rendering and retries. Do not automatically process the full set after the pilot. Compare the results at 256, 64 and 32 pixels before deciding which settings are worth paying for. Any provider batch discount must be verified for the chosen endpoint/model.

## Finish this first task

Run the no-cost preparation and validation. Save the queue, pilot specifications, usage instructions and a concise status/handoff under `Mume Avatars 1.0/`. Report:

- What is reusable, requires local processing, requires cloud edits, or needs new generation.
- The three pilot choices and their reference images.
- The exact command for a no-charge dry run and a later budgeted pilot.
- Any missing provider/budget/mask input, bundled into one short question after the independent work is complete.

Keep commentary brief. Make routine reversible decisions yourself. Do not overwrite original artwork, invoke paid generation without a configured budget, force-push, or publish generated results without my instruction.

---

## Short launcher prompt

If this file is already in your clone, this shorter instruction is sufficient:

> Read `Mume Avatars 1.0/KILO-STARTER.md` and carry out its first task: prepare the local avatar workflow, validate the current files, and save a three-image pilot queue. Follow `AVATAR-STANDARD.md`, preserve all originals and the approved Firebeard, use low-priority processing on my Intel Mac, and complete no-cost preparation before asking about provider or budget. Make no paid image calls yet.
