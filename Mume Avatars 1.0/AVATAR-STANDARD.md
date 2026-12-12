# MUME avatar standard — version 1.0

Confirmed by Lewis on 12 December 2026. This file is the durable project reference for player character avatars. Companion mobs, including humanoid NPCs, use the separate full-body [mob image standard](MOB-IMAGE-STANDARD.md); only missing mobs need new images.

## Approved crop — applies to every player character avatar

Use [Dwarf-F-Firebeard.png](images/Dwarf-F-Firebeard.png) as the composition reference.

- **Square, tight head-and-shoulders portrait.**
- **Large face and head filling the canvas**, matching the existing character token proportions.
- Crown close to the top edge, with only a narrow transparent margin where available; retain readable hair and ears.
- Shoulders fill the lower corners and may be cropped at the left and right edges.
- Very little chest is visible.
- Long beard and scalp braid ends may continue beyond the bottom edge. **Do not shrink the face to fit all the braids.**
- Use a genuine transparent alpha channel, including empty space around hair and shoulders. No painted black/white backdrop or checkerboard.
- Match this crop consistently across races, subraces and male/female versions.

The initial wider Firebeard image is retained for provenance; it is not the crop standard.

## Illustration style

Detailed full-colour medieval fantasy comic illustration, matching the existing Character-Tokens-v3.0 set: confident near-black contours, finer interior ink lines, restrained hatching, sculpted warm shadow shapes and softly blended colour. Realistic anatomy, expressive faces and textured hair, wool, leather and restrained metal. Earthy browns, muted greens, russet and ochre. The face and silhouette must remain readable when reduced to a small map token.

Use approved existing images as style references and the approved Firebeard image as the crop reference. A written prompt alone is not a guarantee of identical rendering across models.

## Personality, expression and posture

Give every player portrait an individual emotional beat, informed by its people’s background and the category’s art direction. Use the slot-specific subtext, expression, head/shoulder posture and gaze in [character-personality.json](prompts/character-personality.json). Male and female versions share cultural context but have independent personalities with comparable agency. These are examples of individuals, not fixed temperaments shared by an entire race.

Vary small smiles, thoughtful brows, relaxed or intent eyes, chin angle and shoulder balance. Keep each face readable and the approved tight crop, head scale and rendering consistent. Existing and approved images do not need regeneration solely to match a new cue.

## Clothing and sex

Portray typical adult adventurers in practical travelling clothes of their people. Clothing should work across professions. Avoid weapons, quivers, spell effects, staffs, religious badges and costumes that force a class. Give male and female versions comparable clothing coverage, protection and confidence.

## Confirmed corrections

- **Noldor:** correct both existing male and female portraits to dark brown or black hair, retaining their identity, clothing, rendering and composition as far as possible.
- **Morruhk:** use the canonical spelling in output filenames: `Orc-M-Morruhk.png` and `Orc-F-Morruhk.png`. The existing `Mohruuk` names appear only as source provenance in the audit. The legacy files in `../Tokens/` have not yet been renamed or edited.
- **Every female dwarf:** a full, beautifully cared-for, elaborately braided beard is required. Use lustrous healthy hair, precise partings, intricate interwoven plaits and discreet polished braid cuffs. There is no beardless female alternative in this project standard.
- Longbeards: long cascading braids. Firebeards: compact intricate copper-red plaits. Broadbeams: a broad symmetrical arrangement with substantial beard volume. These specific braid designs are art direction rather than established literary uniforms.

## Output and preservation

Keep the original generated PNGs with their true alpha and native resolution. The two current images are 1254 × 1254 RGBA. Existing repository tokens are 256 × 256; a 256 × 256 delivery export can be made when integrating the approved artwork. Neither archived image was rescaled for this package.

Preserve earlier variants and record which crop is approved. Do not overwrite existing `Tokens/` assets during research or planning. The plan covers 21 character categories, each male and female (42 slots), with bear forms separate.

## Future session checklist

1. Read this standard and the category's research/prompt row.
2. View the approved crop reference and the appropriate existing style references.
3. Generate one character with genuine transparent output.
4. Check composition, identity, beard/clothing requirements and actual alpha.
5. Record prompt, source references, generated filename and approval status.
