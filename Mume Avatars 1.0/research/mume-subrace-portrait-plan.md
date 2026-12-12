# MMapper subrace portrait plan

Reviewed 12 December 2026. Repository: [Sunnyl75/Character-Tokens-v3.0](https://github.com/Sunnyl75/Character-Tokens-v3.0), `main` at `ff1351e0434fff54dcfd47a67f55e25202fb5660`. No source image, filename or repository setting has been changed. The companion avatar folder contains the generated female Firebeard and approved crop; this report covers the research and full prompt plan.

Mount filenames in the current inventory have subsequently been normalised under [MOUNT-NAMING.md](../MOUNT-NAMING.md). The baseline image content is unchanged; the old-to-new filename table preserves provenance.

## Result and scope

The complete working coverage is **21 character portrait categories × two sexes = 42 defaults**, plus **two separate bear-form portraits** already present. This is a coverage catalogue, not a claim that the game has 21 top-level races. It combines actual subraces with stand-alone playable identities that also need a default. In particular, Black Númenóreans and Zaugurz may be handled separately by game/client race fields, Half-elves have no separately enumerated playable subrace here, and bears are transformed Beornings.

The official game help is the authority for MUME membership and game-specific traits. Tolkien Gateway was used as a secondary index to Tolkien’s published descriptions and their book references. Its adaptation sections and artwork are not treated as canon. Cultural clothing, exact palettes and most individual faces below are **proposed art direction**, not assertions that every member looks alike. “All” means all publicly documented playable identities located in the official help and cross-checked against the MUME IX additions; it does not include every NPC people in Middle-earth.

| Group | Required portrait categories | Male/female slots |
|---|---|---:|
| Human peoples | Eriadorian, Dúnadan, Rohirrim, Beorning (human), Black Númenórean | 10 |
| Elves | Noldorin, Sindarin, Silvan | 6 |
| Half-elves | Half-elven | 2 |
| Dwarves | Longbeard, Firebeard, Broadbeam | 6 |
| Hobbits | Harfoot, Stoor, Fallohide | 6 |
| Orc tribes | Tarkhnarb, Morruhk, Zaugurz | 6 |
| Trolls | Cave, Hill, Mountain | 6 |
| Additional form | Bear, separate from Beorning’s human default | 2 |

Not added as selectable subraces: Vanyar, Avari, separate half-elf ancestries, four unimplemented dwarven houses, Dunlendings, Easterlings, Haradrim, Snaga, Forest Trolls or Olog-hai. These may exist as lore or NPC descriptions; their existence does not make them selectable player categories. “Snaga” is an orc label rather than a fourth playable tribe. Verify actual GMCP values before wiring aliases into MMapper; this report proposes artwork coverage and changes no selection logic.

## Repository audit

All **125 PNGs are 256 × 256 RGBA** and every file has fully transparent pixels. Transparent-pixel proportions range from approximately **21.7% to 69.7%**. No byte-identical duplicate images were found by SHA-256. This confirms real alpha, not the quality of every antialiased edge; the whole gallery was visually reviewed on a neutral background. There are 82 race/form-prefixed portraits (including two bears), four named character portraits, and 39 other creature/mount/symbol images.

The README confirms the actual lineage: an earlier Renaissance-painting set was remade as comic portraits. The strongest common visual style is **detailed full-colour inked fantasy illustration with painterly interior modelling**. The reference set is more richly shaded and textured than flat cel art, and cleaner-edged than oil painting. Faces are mostly frontal, tightly framed and strongly outlined. Hair, folds, fur and leather have finer black linework and warm modelling. Many current images are armed or costumed for a class; those are valuable alternatives but should not determine the new neutral defaults.

`Newman.png` is a visibly simpler anime/cartoon outlier and should not be a style anchor. `Sunny.png` is a deliberately comic individual, not a generic anatomical template. `Bladorfat.png` has a character-specific butterfly/staff motif. `Tarannon.png` is a useful mature human reference but already has helmet, quiver and mail. `Mob-Orc-Lithe.png` and `mob-Mercenary.png` are full-body NPC images, unsuitable as direct head-and-shoulders defaults.

### Recommended reference anchors

- **Overall line, colour and crop:** `Elf-M.png`, `Elf-F-Sindar.png`, `Hobbit-M-Adventurer.png`.
- **Rugged skin and leather:** `Orc-M-Snaga.png`, `Orc-F-Snaga.png`.
- **Dwarven hair, cloth and material detail:** `Dwarf-F-Warrior.png`; copy the rendering, not its class equipment or female beard policy.
- **Large creature rendering:** `Troll-M-Hill-1.png`; preserve troll mass, not orc proportions.

Use two or three relevant anchors with each future generation. A stable written prompt improves consistency, but visual references remain necessary; a text prompt or random seed alone cannot guarantee an identical style across model versions. Keep one approved male/female pair as calibration references for subsequent batches.

## Stable generation prompt

This is a new reconstruction of the observed style, not a recovered verbatim historical prompt.

**Proposed workload: 9 direct reuses, 23 adaptations, 10 new portraits across the 42 slots.** The two existing bear forms are additional reuses.

> Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Exclusions:

> No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

### Individual personality and subtle variation

Each of the 42 player portrait prompts includes an individual personality subtext, expression, head/shoulder posture and gaze. The cultural theme draws on the category dossier; the performed emotional beat is proposed illustration direction, not a rule about every member. Male and female subjects have independent cues with comparable agency. Use small believable differences in brow, eyelids, mouth, chin angle and shoulder balance while retaining the approved head scale, crop and rendering.

The data lives in `prompts/character-personality.json`; the CSV exposes each cue in its own column. Existing reuses and the approved Firebeard are not queued for regeneration solely to match a new cue. Companion mobs retain their separate full-body standard.

### Subject and clothing policy

Append the chosen category’s male or female subject description to the master prompt, then append the exclusions. The CSV contains the assembled full prompts so nothing needs to be manually combined. The individual’s sex should change face, hair treatment and subtle anatomy without changing social status, armour coverage, confidence or apparent profession. Troll/orc sex differences are art choices where detailed descriptions are absent. All figures are adults.

A head-and-shoulders crop cannot show absolute height, barefoot hobbit feet, cave-troll feet or actual riding skill. Use shoulders, neck, face proportions and clothing, while acknowledging that closely related subraces will overlap. Do not force the distinction with a weapon or a costume stereotype.

The existing pointed elven ears are retained as this set’s visual convention. Tolkien’s exact ear shape is not settled by the passages used here. Olive-green orc skin is likewise the repository’s convention, not a tribal skin taxonomy.

**Female dwarves — confirmed requirement:** every female dwarf must have a full, beautifully cared-for, elaborately braided beard. Use lustrous healthy hair, precise clean partings, interwoven smaller and larger braids, and discreet polished braid cuffs. Longbeards can have long cascading plaits; Firebeards compact interlaced copper braids; Broadbeams a broad symmetrical fan of braids. These braid arrangements are art direction. They should look deliberately tended and culturally valued, with enough clear structure to read at token size. There is no beardless female alternative in this plan. Both current female dwarf assets (`Dwarf-F-Warrior.png` and `Dwarf-F-Warrior-2.png`) need this correction before being used as defaults.

### Focused edit template

> Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.


## Priority and reuse decisions

**Reuse** means the current image is a defensible individual of that people, with no required pixel change. It need not be an encyclopaedic average. Some retained portraits have modest armour; those are identified openly. **Adapt** means there is a good face/design base but at least one material change is recommended for this neutral-default brief. **New** means no clean distinct ready candidate was found; a source listed there is optional face/style reference, not a verified match.

Direct reuse is a recommendation for review, not a claim about the creator’s original intent. Filename evidence alone is insufficient. Colours, jewellery and faces do not prove subrace identity. More elaborate class portraits remain useful manual choices.

The owner has confirmed the Noldor hair colour was an oversight: correct both `Elf-M-Noldor.png` and `Elf-F-Noldor.png` to dark brown or black while preserving their faces, clothes and composition. These are now required adaptations, rather than direct reuses. Literary golden-haired exceptions remain background context, not the chosen direction for these defaults. The existing Rohirrim pair listed below is defensible but armoured, and its male is older. A matched adult unarmoured pair is optional additional work.

The existing `Orc-M-Mohruuk.png` / `Orc-F-Mohruuk.png` are clearly intended to be the Morruhk pair, but the canonical spelling is **Morruhk**. The owner has confirmed this spelling was an oversight: the corrected outputs must be `Orc-M-Morruhk.png` and `Orc-F-Morruhk.png`. The old filenames appear in the source audit only to identify the existing files; retaining an alias is not a substitute for correcting the names. Their short crest is not the documented tribal distinction: readable ritual scars would improve the default. No exact scar pattern was found; the parallel-cheek design in these briefs is explicitly proposed.

The cave-troll pair already works well as armoured alternatives/defaults. The mountain-troll pair mainly needs weapons and fighting gestures removed. For female Hill Troll, the generic `Troll-F.png` is only an adaptation base and needs hide texture and pose changes.

**First production pass:** make Eriadorian M/F, Dúnadan M/F, Half-elven M/F, Broadbeam M/F, Longbeard F and Stoor F. Then apply the required dark-hair correction to the Noldor pair, correct the Morruhk filenames and give every female dwarf a beautifully cared-for elaborate braided beard. Adapt the other better existing bases after these confirmed corrections.

### Bear forms

`Bear-M.png` and `Bear-F.png` are a matching transparent pair and may be kept immediately. The female has a visible ear hoop, which is an invented visual sex cue and optional to remove. Brown fur matches the current set; Beorn himself is described as a black bear, which does not establish that every MUME Beorning must have identical fur. Neither image supplies the missing human Beorning default.

Optional bear prompt, male: “An immense adult male bear in a head-and-shoulders bust, broad natural head and neck, thick dark brown fur, steady alert eyes, clear inked fantasy-comic contours and warm textured shading matching the attached Bear-M.png; no human clothing, weapon, jewellery or scenery; square transparent PNG.” Female: replace male with female, retain comparable adult scale and the same natural bear anatomy; do not rely on eyelashes, lipstick or an ear hoop to indicate sex. This is an optional art brief, not an additional selectable subrace.

## Production checks for later image generation

1. Generate one portrait per image, with real transparent output explicitly enabled. Work at a supported square generation resolution, then export a clean 256 × 256 RGBA delivery copy matching the repo.
2. Compare one calibration pair to the reference anchors before making a large batch. Preserve similar head scale, shoulder crop, eye placement, ink weight, colour saturation and lighting.
3. Check alpha programmatically: transparent pixels outside the subject; opaque subject interior; smooth partial-alpha edge pixels. Inspect over white, black and map-coloured backgrounds for halos or painted checkerboards. Alpha existence alone does not prove perfect edges.
4. Check the image at 256, 64 and 32 pixels. Face, silhouette and key cultural cue should survive. Do not add tiny symbols merely to make each portrait different.
5. Confirm each category has a male and female entry and that edits have removed class props without unintended clipping of the crown or ears; the shoulders and long braid ends may be intentionally cropped to match the approved framing. Keep original assets; record reuse/alias decisions separately.
6. Keep a manifest with canonical category, sex, output filename, source asset/reference, prompt revision, generation model and date. The suggested CSV filenames are working identifiers, not assertions that MMapper already recognises them.

## Coverage and uncertainty

The official help pages were read directly on the research date where the web search reader returned only a site footer or failed on a singular alias. Successful canonical URLs are listed below. MUME-specific anatomy and lore were prioritised over adaptations and generic fantasy conventions. No source was found giving a complete independent male/female anatomical specification for every tribe or troll type. Such distinctions are labelled as art direction rather than filled in as invented fact. Hair colours and clothing examples describe the proposed individual, not every member of a people.

A few names have plural, singular and adjectival forms (Noldo/Noldor/Noldorin, Sinda/Sindar/Sindarin, Dúnadan/Dúnedain). The research aliases are useful for a later normalisation table, but actual client data should determine which spellings are accepted. The selection and fallback logic is outside this artwork review.

## Exact reuse and gap matrix

| Category | Male | Female |
|---|---|---|
| Eriadorian | **New** — `Human-M-Knight.png` | **New** — `Human-F-Knight-1.png` |
| Dúnadan | **New** — `Tarannon.png` | **New** — no clean candidate |
| Rohirrim | **Reuse** — `Human-M-Rohirrim-Old.png` | **Reuse** — `Human-F-Rohirrim-2.png` |
| Beorning — human form | **Adapt** — `Human-M-Barbarian.png` | **Adapt** — `Human-F-Barbarian.png` |
| Black Númenórean | **Adapt** — `BN-M-Scout.png` | **Adapt** — `BN-F-Scout-2.png` |
| Noldorin Elf | **Adapt** — `Elf-M-Noldor.png` | **Adapt** — `Elf-F-Noldor.png` |
| Sindarin Elf | **Reuse** — `Elf-M.png` | **Reuse** — `Elf-F-Sindar.png` |
| Silvan Elf | **Adapt** — `Elf-M-Warrior-2.png` | **Adapt** — `Elf-F-Scout.png` |
| Half-elven | **New** — `Elf-M.png` | **New** — `Elf-F-Sindar.png` |
| Longbeard | **Adapt** — `Dwarf-M-Mage.png` | **New** — `Dwarf-F-Warrior.png` |
| Firebeard | **Adapt** — `Dwarf-M-Warrior.png` | **Adapt** — `Dwarf-F-Warrior.png` |
| Broadbeam | **New** — `Dwarf-M-Warrior.png` | **New** — `Dwarf-F-Warrior-2.png` |
| Harfoot | **Adapt** — `Hobbit-M-Adventurer.png` | **Adapt** — `Hobbit-F-Cleric.png` |
| Stoor | **Adapt** — `Hobbit-M-Warrior-older.png` | **New** — no clean candidate |
| Fallohide | **Adapt** — `Hobbit-M-Younger-Traveller.png` | **Adapt** — `Hobbit-F-Cleric 2.png` |
| Tarkhnarb | **Reuse** — `Orc-M-Snaga.png` | **Reuse** — `Orc-F-Snaga.png` |
| Morruhk | **Adapt** — `Orc-M-Mohruuk.png` | **Adapt** — `Orc-F-Mohruuk.png` |
| Zaugurz | **Adapt** — `Orc-M-Renegade.png` | **Adapt** — `Orc-F-Scarred.png` |
| Cave Troll | **Reuse** — `Troll-M-Cave-Armoured.png` | **Reuse** — `Troll-F-Cave-Armoured.png` |
| Hill Troll | **Reuse** — `Troll-M-Hill-1.png` | **Adapt** — `Troll-F.png` |
| Mountain Troll | **Adapt** — `Troll-M-Mountain.png` | **Adapt** — `Troll-F-Mountain.png` |

## Research dossiers and complete prompts

Each dossier separates verified MUME description, supplementary literary context and proposed illustration choices. Sources follow each dossier.

### Eriadorian

Family: Human. Names and aliases: Eriadoran; common Man.

**MUME evidence:** The ordinary people of northwestern Middle-earth, especially Bree. Their roots are associated with the Dunlendings. Hospitality and broad practical adaptability are better visual leads than any one profession.

**Literary context:** Bree’s Men offer a useful provincial model, with generally brown hair; that does not establish one appearance for the whole region.

**Proposed art direction:** Unshowy road clothes, a weathered face and plain closures distinguish this category from Númenórean refinement or Rohirric horse decoration. Hair and complexion may vary.

**Avoid / qualifications:** Do not turn the default into a knight, wizard, innkeeper caricature or crowned noble.

**Male — New**; candidate `Human-M-Knight.png`. Closest ordinary male face, but full plate makes this an adaptation source rather than a ready default.

**Individual personality (art direction):** Personality subtext: He has heard many travellers tell tall stories and is enjoying this one without quite believing it. Expression: A small crooked smile and one faintly raised brow. Posture within the tight crop: Head turned slightly left; shoulders relaxed and gently uneven. Gaze: Meeting the viewer with amused attention.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Eriadorian, male: an adult human of ordinary proportions, an open weathered face, chestnut-brown hair, hazel eyes and a lightly sun-weathered complexion. A man in his thirties, broad features, short untidy hair and light stubble. Clothing: a russet wool travelling cloak over a plain undyed linen collar and a worn brown leather vest, fastened with a simple practical clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: Do not turn the default into a knight, wizard, innkeeper caricature or crowned noble. Cultural background for this example: Roadside hospitality, resourcefulness and practical familiarity with travellers. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He has heard many travellers tell tall stories and is enjoying this one without quite believing it. Expression: A small crooked smile and one faintly raised brow. Posture within the tight crop: Head turned slightly left; shoulders relaxed and gently uneven. Gaze: Meeting the viewer with amused attention.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

**Female — New**; candidate `Human-F-Knight-1.png`. A possible adult human face reference; plate and helmet dominate. A fresh neutral portrait will be clearer.

**Individual personality (art direction):** Personality subtext: She is deciding how to solve a small travelling mishap and already has a workable answer. Expression: Thoughtful concentration with the beginning of a reassuring smile. Posture within the tight crop: Almost frontal, chin slightly lowered, shoulders settled. Gaze: Looking just to the right of the viewer.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Eriadorian, female: an adult human of ordinary proportions, an open weathered face, chestnut-brown hair, hazel eyes and a lightly sun-weathered complexion. A woman in her thirties, sturdy features, loosely tied hair and the same practical road clothing. Clothing: a russet wool travelling cloak over a plain undyed linen collar and a worn brown leather vest, fastened with a simple practical clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: Do not turn the default into a knight, wizard, innkeeper caricature or crowned noble. Cultural background for this example: Roadside hospitality, resourcefulness and practical familiarity with travellers. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She is deciding how to solve a small travelling mishap and already has a workable answer. Expression: Thoughtful concentration with the beginning of a reassuring smile. Posture within the tight crop: Almost frontal, chin slightly lowered, shoulders settled. Gaze: Looking just to the right of the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Sources: [MUME Eriadorians](https://mume.org/help/eriadoran); [Tolkien Gateway: Men of Bree](https://tolkiengateway.net/wiki/Bree-men).

### Dúnadan

Family: Human. Names and aliases: Dúnedain; Dunadan; Dunedain.

**MUME evidence:** Descendants of Númenor established Arnor and Gondor. MUME emphasises elven friendship, leadership and tracking, without requiring one class.

**Literary context:** A tall bearing, dark hair and a long-lived, dignified human appearance are useful literary cues. Northern travellers need not look like Aragorn or a king.

**Proposed art direction:** Restrained grey-green layers and unusually fine but worn workmanship. Use the bearing and face, rather than a bow or sword, to convey the heritage.

**Avoid / qualifications:** No royal crown, White Tree uniform, Aragorn likeness or mandatory ranger equipment. Facial hair is a design choice rather than a universal ancestry rule.

**Male — New**; candidate `Tarannon.png`. Useful mature face and cloak reference, but helmet, quiver and mail strongly specify a combat role. No neutral Dúnadan-labelled image exists.

**Individual personality (art direction):** Personality subtext: He has kept a long watch and finds quiet reassurance in a companion arriving safely. Expression: Weariness around the eyes softened by restrained relief. Posture within the tight crop: A modest rightward turn with an upright neck and level shoulders. Gaze: Returning the viewer’s gaze steadily.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Dúnadan, male: a tall-looking adult human with a long dignified face, dark brown hair, clear grey eyes, fair weathered skin and strong but restrained features. A man with shoulder-length hair, mature watchful features and very light stubble. Clothing: a faded charcoal-grey wool cloak over a dark green travelling tunic and a modest fitted leather collar, closed by a small plain silver clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: No royal crown, White Tree uniform, Aragorn likeness or mandatory ranger equipment. Facial hair is a design choice rather than a universal ancestry rule. Cultural background for this example: Long memory, responsibility and patient endurance on the road. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He has kept a long watch and finds quiet reassurance in a companion arriving safely. Expression: Weariness around the eyes softened by restrained relief. Posture within the tight crop: A modest rightward turn with an upright neck and level shoulders. Gaze: Returning the viewer’s gaze steadily.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

**Female — New**. No clean female Dúnadan candidate with dark hair and neutral travel clothes.

**Individual personality (art direction):** Personality subtext: She has made a difficult decision and is ready to carry its responsibility without making a display. Expression: Grave resolve, lips resting naturally, brow unknotted. Posture within the tight crop: Head a little left of centre, chin level, one shoulder slightly forward. Gaze: Focused just beyond the viewer’s left shoulder.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Dúnadan, female: a tall-looking adult human with a long dignified face, dark brown hair, clear grey eyes, fair weathered skin and strong but restrained features. A woman with practical half-tied dark hair, mature watchful features and strong shoulders. Clothing: a faded charcoal-grey wool cloak over a dark green travelling tunic and a modest fitted leather collar, closed by a small plain silver clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: No royal crown, White Tree uniform, Aragorn likeness or mandatory ranger equipment. Facial hair is a design choice rather than a universal ancestry rule. Cultural background for this example: Long memory, responsibility and patient endurance on the road. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She has made a difficult decision and is ready to carry its responsibility without making a display. Expression: Grave resolve, lips resting naturally, brow unknotted. Posture within the tight crop: Head a little left of centre, chin level, one shoulder slightly forward. Gaze: Focused just beyond the viewer’s left shoulder.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Sources: [MUME Dúnedain](https://mume.org/help/dunadan); [Tolkien Gateway: Dúnedain](https://tolkiengateway.net/wiki/D%C3%BAnedain).

### Rohirrim

Family: Human. Names and aliases: Rohir; Eorlingas.

**MUME evidence:** MUME explicitly describes tall, blond-haired, often blue-eyed horse people, stern but generous. Horsemanship is a cultural identity, not a requirement to depict a cavalry soldier.

**Literary context:** Tolkien’s horse culture supports travel-ready wool, leather and simple metal fastenings. Most are fair-haired, with individual exceptions.

**Proposed art direction:** A modest horse-head clasp and wind-weathered hair can carry the cultural cue without a horse, lance or helmet.

**Avoid / qualifications:** Avoid horned helmets, modern Vikings, shieldmaiden poses and full cavalry equipment as the sole cue.

**Male — Reuse**; candidate `Human-M-Rohirrim-Old.png`. A credible older Rohir: weathered face, greying hair, mail and cloak, no raised weapon. Accepts some martial clothing; an unarmoured version is optional.

**Individual personality (art direction):** Personality subtext: He has just recognised an old riding companion across the road. Expression: A restrained welcoming grin that reaches the eyes. Posture within the tight crop: Chin slightly lifted, head turned a little right, shoulders open. Gaze: Looking near the viewer as recognition settles.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Rohirrim, male: an adult human with a tall upright bearing, fair wind-weathered skin, flaxen hair, blue eyes and strong northern features. A man with tied-back flaxen hair and a short fair beard. Clothing: a moss-green wool riding cloak over a cream linen collar and brown travel leather, with a small bronze horse-head clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: Avoid horned helmets, modern Vikings, shieldmaiden poses and full cavalry equipment as the sole cue. Cultural background for this example: Straightforward pride, generosity and an open-air travelling life. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He has just recognised an old riding companion across the road. Expression: A restrained welcoming grin that reaches the eyes. Posture within the tight crop: Chin slightly lifted, head turned a little right, shoulders open. Gaze: Looking near the viewer as recognition settles.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

**Female — Reuse**; candidate `Human-F-Rohirrim-2.png`. Blond hair and mail/helmet suit the people, with no raised weapon. This is the stronger existing female default; unarmoured clothing would make it more neutral.

**Individual personality (art direction):** Personality subtext: She is listening to an uncertain plan and quietly measuring whether it will hold up. Expression: An assessing half-squint with the slightest dry smile. Posture within the tight crop: Head tilted a few degrees left, sturdy shoulders nearly level. Gaze: Direct and candid eye contact.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Rohirrim, female: an adult human with a tall upright bearing, fair wind-weathered skin, flaxen hair, blue eyes and strong northern features. A woman with a simple flaxen braid and the same warm riding layers. Clothing: a moss-green wool riding cloak over a cream linen collar and brown travel leather, with a small bronze horse-head clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: Avoid horned helmets, modern Vikings, shieldmaiden poses and full cavalry equipment as the sole cue. Cultural background for this example: Straightforward pride, generosity and an open-air travelling life. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She is listening to an uncertain plan and quietly measuring whether it will hold up. Expression: An assessing half-squint with the slightest dry smile. Posture within the tight crop: Head tilted a few degrees left, sturdy shoulders nearly level. Gaze: Direct and candid eye contact.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Sources: [MUME Rohirrim](https://mume.org/help/rohirrim); [Tolkien Gateway: Rohirrim](https://tolkiengateway.net/wiki/Rohirrim).

### Beorning — human form

Family: Human. Names and aliases: Beornings; keep Bear form separate.

**MUME evidence:** Fierce people of the northern Anduin Vale. All player-controlled Beornings in MUME can change into bears; their human portrait remains a separate need.

**Literary context:** Beorn is exceptionally strong, black-haired and bearded, in a woollen tunic. Use him as inspiration; the wider people are not all copies of him.

**Proposed art direction:** Large human shoulders, coarse hair and substantial wool give an identity without a berserker costume. Female anatomy is an artistic extrapolation.

**Avoid / qualifications:** No bear ears, bear paws, halfway transformation, horned helmet or fur bikini. Do not require animal hides: wool is a strong alternative.

**Male — Adapt**; candidate `Human-M-Barbarian.png`. The broad dark-haired man is a good starting point, but exposed torso and snarling expression lean strongly toward barbarian.

**Individual personality (art direction):** Personality subtext: He would rather let a visitor finish speaking than waste words interrupting. Expression: Patient interest beneath heavy brows, mouth at ease. Posture within the tight crop: Square shoulders with the head inclined slightly forward. Gaze: A grounded, attentive look towards the viewer.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Beorning — human form, male: a powerfully built adult human with very broad shoulders, thick dark brown hair, a sun-weathered face and steady brown eyes. A man with a thick dark beard, heavy brows and long loosely tied hair. Clothing: a heavy oatmeal wool tunic with a simple laced collar, a dark umber travelling mantle and a broad plain leather shoulder strap. Preserve the facial and body traits of this people in both sexes. Additional direction: No bear ears, bear paws, halfway transformation, horned helmet or fur bikini. Do not require animal hides: wool is a strong alternative. Cultural background for this example: Self-reliance, plain dealing and the assurance of considerable strength. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He would rather let a visitor finish speaking than waste words interrupting. Expression: Patient interest beneath heavy brows, mouth at ease. Posture within the tight crop: Square shoulders with the head inclined slightly forward. Gaze: A grounded, attentive look towards the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Preserve dark hair and robust face; close the mouth, give a steady expression, and cover the torso and both shoulders with heavy wool and a plain mantle.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: He would rather let a visitor finish speaking than waste words interrupting. Expression: Patient interest beneath heavy brows, mouth at ease. Posture within the tight crop: Square shoulders with the head inclined slightly forward. Gaze: A grounded, attentive look towards the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

**Female — Adapt**; candidate `Human-F-Barbarian.png`. Strong face and thick red hair are usable individual choices; sleeveless red costume is not a neutral default.

**Individual personality (art direction):** Personality subtext: She knows she can handle the difficult part of the journey and is quietly amused by the fuss. Expression: A subtle lopsided smile and bright, confident eyes. Posture within the tight crop: Head gently rightward, shoulders settled in a loose asymmetry. Gaze: Glancing back towards the viewer.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Beorning — human form, female: a powerfully built adult human with very broad shoulders, thick dark brown hair, a sun-weathered face and steady brown eyes. A woman with a broad strong face, thick hair in a practical loose braid and equally substantial shoulders. Clothing: a heavy oatmeal wool tunic with a simple laced collar, a dark umber travelling mantle and a broad plain leather shoulder strap. Preserve the facial and body traits of this people in both sexes. Additional direction: No bear ears, bear paws, halfway transformation, horned helmet or fur bikini. Do not require animal hides: wool is a strong alternative. Cultural background for this example: Self-reliance, plain dealing and the assurance of considerable strength. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She knows she can handle the difficult part of the journey and is quietly amused by the fuss. Expression: A subtle lopsided smile and bright, confident eyes. Posture within the tight crop: Head gently rightward, shoulders settled in a loose asymmetry. Gaze: Glancing back towards the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Preserve the strong face and red hair if desired; cover both shoulders with the Beorning wool outfit and soften the fighting expression. Dark hair is an optional representative variant.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: She knows she can handle the difficult part of the journey and is quietly amused by the fuss. Expression: A subtle lopsided smile and bright, confident eyes. Posture within the tight crop: Head gently rightward, shoulders settled in a loose asymmetry. Gaze: Glancing back towards the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

Sources: [MUME Beornings / Bears](https://mume.org/help/bears); [Tolkien Gateway: Beorn](https://tolkiengateway.net/wiki/Beorn); [Tolkien Gateway: Beornings](https://tolkiengateway.net/wiki/Beornings).

### Black Númenórean

Family: Human / Shadow. Names and aliases: BN; Black Numenorean.

**MUME evidence:** MUME describes imposing height and angular human features, southern wanderers with Númenórean heritage. Their history includes mingling with other southern peoples.

**Literary context:** The name concerns history and allegiance, not a mandatory complexion. They should remain recognisably human rather than undead.

**Proposed art direction:** Fine but travel-worn charcoal cloth and a restrained angular clasp distinguish them from ordinary road folk. A controlled expression works across professions.

**Avoid / qualifications:** No corpse face, Nazgûl void, glowing eyes, mandatory black skin, torch or wizard staff.

**Male — Adapt**; candidate `BN-M-Scout.png`. Hood and dark layers work, but quiver and corpse-like snarl make it a weak neutral human default.

**Individual personality (art direction):** Personality subtext: He intends to choose his words carefully before revealing what he wants. Expression: Contained calculation with a faint crease between the brows. Posture within the tight crop: Chin slightly tucked, head turned left, shoulders composed. Gaze: An oblique look held close to the viewer’s direction.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Black Númenórean, male: an imposing adult human with a long angular face, dark hair, deep-set brown eyes, a medium olive complexion and a proud controlled expression. A man with swept-back dark hair, a strong jaw, natural human teeth and a living human complexion. Clothing: a high-collared charcoal travelling tunic, a weathered dark brown mantle and a discreet geometric bronze clasp, with modest leather reinforcement. Preserve the facial and body traits of this people in both sexes. Additional direction: No corpse face, Nazgûl void, glowing eyes, mandatory black skin, torch or wizard staff. Cultural background for this example: Inherited dignity and a guarded traveller’s sense of purpose. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He intends to choose his words carefully before revealing what he wants. Expression: Contained calculation with a faint crease between the brows. Posture within the tight crop: Chin slightly tucked, head turned left, shoulders composed. Gaze: An oblique look held close to the viewer’s direction.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Remove quiver; restore natural living skin and human teeth; close the snarling mouth while preserving angular features and the hooded silhouette.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: He intends to choose his words carefully before revealing what he wants. Expression: Contained calculation with a faint crease between the brows. Posture within the tight crop: Chin slightly tucked, head turned left, shoulders composed. Gaze: An oblique look held close to the viewer’s direction.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

**Female — Adapt**; candidate `BN-F-Scout-2.png`. Excellent angular human face and earthy dark layers; quiver is the main class cue.

**Individual personality (art direction):** Personality subtext: She has noticed an unexpected detail and finds it more interesting than she intends to show. Expression: A tiny lift at one corner of the mouth and a questioning brow. Posture within the tight crop: Near frontal with a slight rightward head tilt and poised shoulders. Gaze: Appraising the viewer with quiet curiosity.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Black Númenórean, female: an imposing adult human with a long angular face, dark hair, deep-set brown eyes, a medium olive complexion and a proud controlled expression. A woman with loosely tied dark hair, a strong angular face and the same restrained travelling layers. Clothing: a high-collared charcoal travelling tunic, a weathered dark brown mantle and a discreet geometric bronze clasp, with modest leather reinforcement. Preserve the facial and body traits of this people in both sexes. Additional direction: No corpse face, Nazgûl void, glowing eyes, mandatory black skin, torch or wizard staff. Cultural background for this example: Inherited dignity and a guarded traveller’s sense of purpose. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She has noticed an unexpected detail and finds it more interesting than she intends to show. Expression: A tiny lift at one corner of the mouth and a questioning brow. Posture within the tight crop: Near frontal with a slight rightward head tilt and poised shoulders. Gaze: Appraising the viewer with quiet curiosity.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Remove quiver and arrows. Preserve the face, hair, hood and dark mantle.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: She has noticed an unexpected detail and finds it more interesting than she intends to show. Expression: A tiny lift at one corner of the mouth and a questioning brow. Posture within the tight crop: Near frontal with a slight rightward head tilt and poised shoulders. Gaze: Appraising the viewer with quiet curiosity.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

Sources: [MUME Black Númenóreans](https://mume.org/help/black_numenoreans); [Tolkien Gateway: Black Númenóreans](https://tolkiengateway.net/wiki/Black_N%C3%BAmen%C3%B3reans).

### Noldorin Elf

Family: Elf. Names and aliases: Noldo; Noldor; Noldorin.

**MUME evidence:** Finwë’s people, associated with deep lore and craftsmanship. MUME’s passive magical sensitivity does not need a magical prop.

**Literary context:** Most Noldor have dark hair; golden-haired individuals, notably Finarfin’s descendants, are valid exceptions. Grey eyes are a useful choice rather than a universal rule.

**Proposed art direction:** Fine blue-grey cloth, a discreet worked-metal clasp and crisp workmanship can distinguish them without court regalia.

**Avoid / qualifications:** Use dark brown or black hair for these defaults, as requested. No blond hair, mage props or royal crown. Ear shape follows the artwork, not a settled Tolkien rule.

**Male — Adapt**; candidate `Elf-M-Noldor.png`. Keep this neutral male portrait, but correct the blond hair to dark brown or black. The owner has confirmed the existing hair colour was an oversight.

**Individual personality (art direction):** Personality subtext: He has just spotted the small detail that makes a difficult problem fit together. Expression: Absorbed satisfaction with a minute, thoughtful smile. Posture within the tight crop: Head angled slightly down and right; shoulders lightly offset. Gaze: Looking just beside the viewer as if considering the answer.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Noldorin Elf, male: an adult Elf with an ageless composed face, strong elegant facial planes, grey eyes, fair skin and dark hair, with the visible pointed-ear convention of this token set. A man with long dark hair loosely bound back and a clean-shaven face. Clothing: a finely made slate-blue travelling cloak over a charcoal tunic, narrow restrained geometric trim and a small worked-silver clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: Use dark brown or black hair for these defaults, as requested. No blond hair, mage props or royal crown. Ear shape follows the artwork, not a settled Tolkien rule. Cultural background for this example: Cultivated curiosity and pride in careful understanding and workmanship. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He has just spotted the small detail that makes a difficult problem fit together. Expression: Absorbed satisfaction with a minute, thoughtful smile. Posture within the tight crop: Head angled slightly down and right; shoulders lightly offset. Gaze: Looking just beside the viewer as if considering the answer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Change the blond hair to rich near-black or very dark brown, preserving visible warm highlights and ink detail. Preserve the face, eyes, expression, green cloak, clasp, framing and true alpha.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: He has just spotted the small detail that makes a difficult problem fit together. Expression: Absorbed satisfaction with a minute, thoughtful smile. Posture within the tight crop: Head angled slightly down and right; shoulders lightly offset. Gaze: Looking just beside the viewer as if considering the answer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

**Female — Adapt**; candidate `Elf-F-Noldor.png`. Keep this neutral female portrait and correct the blond hair to the same dark family as the male.

**Individual personality (art direction):** Personality subtext: She is hearing an unfamiliar account and wants to understand exactly how it happened. Expression: An inquisitive lift of the brow and an attentive, relaxed mouth. Posture within the tight crop: Head tilted a few degrees left with an erect, unforced bearing. Gaze: A clear, intent gaze close to direct eye contact.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Noldorin Elf, female: an adult Elf with an ageless composed face, strong elegant facial planes, grey eyes, fair skin and dark hair, with the visible pointed-ear convention of this token set. A woman with long dark hair loosely bound back and a clean-lined face. Clothing: a finely made slate-blue travelling cloak over a charcoal tunic, narrow restrained geometric trim and a small worked-silver clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: Use dark brown or black hair for these defaults, as requested. No blond hair, mage props or royal crown. Ear shape follows the artwork, not a settled Tolkien rule. Cultural background for this example: Cultivated curiosity and pride in careful understanding and workmanship. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She is hearing an unfamiliar account and wants to understand exactly how it happened. Expression: An inquisitive lift of the brow and an attentive, relaxed mouth. Posture within the tight crop: Head tilted a few degrees left with an erect, unforced bearing. Gaze: A clear, intent gaze close to direct eye contact.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Change the blond hair to rich near-black or very dark brown, preserving visible warm highlights and ink detail. Preserve the face, eyes, expression, green cloak, clasp, framing and true alpha.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: She is hearing an unfamiliar account and wants to understand exactly how it happened. Expression: An inquisitive lift of the brow and an attentive, relaxed mouth. Posture within the tight crop: Head tilted a few degrees left with an erect, unforced bearing. Gaze: A clear, intent gaze close to direct eye contact.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

Sources: [MUME Noldor](https://mume.org/help/noldor); [Tolkien Gateway: Elven characteristics](https://tolkiengateway.net/wiki/Elven_characteristics).

### Sindarin Elf

Family: Elf. Names and aliases: Sinda; Sindar; Sindarin.

**MUME evidence:** Grey Elves of Telerin descent, found from the western Havens to Thranduil’s halls. Craft and leadership features do not impose a profession.

**Literary context:** Usually dark-haired; silver hair is an exception, not what Grey Elf means. Culture overlaps with both woodland and western communities.

**Proposed art direction:** Use softly worked grey-green fabrics and modest leaf-shaped metalwork. These palette choices are artistic organisation, not a racial uniform.

**Avoid / qualifications:** No mandatory silver hair, grey skin, crown, bow or silver plate armour.

**Male — Reuse**; candidate `Elf-M.png`. Neutral chestnut-haired male with green cloak and no profession-defining prop. A good direct Sindarin match.

**Individual personality (art direction):** Personality subtext: He allows a moment of silence before offering an answer that has taken time to consider. Expression: Reflective stillness with a trace of melancholy around the eyes. Posture within the tight crop: A small leftward turn, chin level, shoulders resting evenly. Gaze: Looking a little past the viewer’s right side.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Sindarin Elf, male: an adult Elf with an ageless attentive face, dark chestnut hair, calm grey eyes, fair skin and the token set’s pointed ears. A man with long dark chestnut hair tucked behind the ears and a clean-shaven face. Clothing: a soft grey-green travelling cloak over a plain muted brown tunic, fastened with a modest silver leaf clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: No mandatory silver hair, grey skin, crown, bow or silver plate armour. Cultural background for this example: Composure, attentive fellowship and experience of long journeys. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He allows a moment of silence before offering an answer that has taken time to consider. Expression: Reflective stillness with a trace of melancholy around the eyes. Posture within the tight crop: A small leftward turn, chin level, shoulders resting evenly. Gaze: Looking a little past the viewer’s right side.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

**Female — Reuse**; candidate `Elf-F-Sindar.png`. Neutral dark-haired female with green cloak and simple travel layers. A good direct match.

**Individual personality (art direction):** Personality subtext: She recognises a familiar melody in someone’s words and is privately delighted. Expression: A gentle, knowing smile with softened eyelids. Posture within the tight crop: Almost frontal, head inclined slightly right, one shoulder eased back. Gaze: A warm gaze returning to the viewer.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Sindarin Elf, female: an adult Elf with an ageless attentive face, dark chestnut hair, calm grey eyes, fair skin and the token set’s pointed ears. A woman with long dark chestnut hair, a natural parting and a clean-lined face. Clothing: a soft grey-green travelling cloak over a plain muted brown tunic, fastened with a modest silver leaf clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: No mandatory silver hair, grey skin, crown, bow or silver plate armour. Cultural background for this example: Composure, attentive fellowship and experience of long journeys. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She recognises a familiar melody in someone’s words and is privately delighted. Expression: A gentle, knowing smile with softened eyelids. Posture within the tight crop: Almost frontal, head inclined slightly right, one shoulder eased back. Gaze: A warm gaze returning to the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Sources: [MUME Sindar](https://mume.org/help/sindar); [Tolkien Gateway: Elven characteristics](https://tolkiengateway.net/wiki/Elven_characteristics).

### Silvan Elf

Family: Elf. Names and aliases: Wood Elf; Silvan.

**MUME evidence:** Wood Elves of Lórien and Mirkwood, with a strong affinity for forest movement and tracking. Archery is prominent in MUME, but a default need not carry a bow.

**Literary context:** Nandorin/Silvan traditions support a close relationship to living woods; dark hair is a reasonable representative choice.

**Proposed art direction:** Olive and bark-brown fabric, simple leaf stitching and practical hair distinguish woodland clothing from the more finished Noldorin palette.

**Avoid / qualifications:** No bow, quiver, face paint, antlers, leaves growing from the body or compulsory archer pose.

**Male — Adapt**; candidate `Elf-M-Warrior-2.png`. Dark hair and strong elven face are useful; spear and fitted armour make it a class portrait.

**Individual personality (art direction):** Personality subtext: He has noticed a harmless rustle before anyone else and is deciding whether to mention it. Expression: Quick interest and a restrained hint of amusement. Posture within the tight crop: Head turned a little right; shoulders suggest a lightly paused turn. Gaze: Looking just outside the viewer’s left edge.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Silvan Elf, male: an adult Elf with an ageless keen face, dark brown hair, hazel-grey eyes, a lightly weathered complexion and this set’s pointed ears. A man with practical half-tied dark hair, sharp alert features and a clean-shaven face. Clothing: a bark-brown travel tunic with an olive-green short mantle and hood resting behind the neck, subtle leaf stitching and a simple wooden clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: No bow, quiver, face paint, antlers, leaves growing from the body or compulsory archer pose. Cultural background for this example: Woodland attentiveness, ease of movement and a quick awareness of small changes. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He has noticed a harmless rustle before anyone else and is deciding whether to mention it. Expression: Quick interest and a restrained hint of amusement. Posture within the tight crop: Head turned a little right; shoulders suggest a lightly paused turn. Gaze: Looking just outside the viewer’s left edge.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Remove spear and shoulder armour; replace quilted armour with bark-brown cloth and an olive mantle. Preserve the adult dark-haired face.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: He has noticed a harmless rustle before anyone else and is deciding whether to mention it. Expression: Quick interest and a restrained hint of amusement. Posture within the tight crop: Head turned a little right; shoulders suggest a lightly paused turn. Gaze: Looking just outside the viewer’s left edge.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

**Female — Adapt**; candidate `Elf-F-Scout.png`. Already an excellent woodland figure; bow, arrows and visible hand specify a scout.

**Individual personality (art direction):** Personality subtext: She pauses to listen because the ordinary sounds around her have changed. Expression: Quiet concentration, eyes attentive, lips softly closed. Posture within the tight crop: Chin subtly lowered, slight leftward head tilt, relaxed shoulders. Gaze: A near-frontal gaze aimed just beyond the viewer.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Silvan Elf, female: an adult Elf with an ageless keen face, dark brown hair, hazel-grey eyes, a lightly weathered complexion and this set’s pointed ears. A woman with practical half-tied dark hair, sharp alert features and the same forest travelling clothes. Clothing: a bark-brown travel tunic with an olive-green short mantle and hood resting behind the neck, subtle leaf stitching and a simple wooden clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: No bow, quiver, face paint, antlers, leaves growing from the body or compulsory archer pose. Cultural background for this example: Woodland attentiveness, ease of movement and a quick awareness of small changes. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She pauses to listen because the ordinary sounds around her have changed. Expression: Quiet concentration, eyes attentive, lips softly closed. Posture within the tight crop: Chin subtly lowered, slight leftward head tilt, relaxed shoulders. Gaze: A near-frontal gaze aimed just beyond the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Remove bow, quiver and the weapon-holding hand; retain the hooded woodland silhouette and dark-haired face.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: She pauses to listen because the ordinary sounds around her have changed. Expression: Quiet concentration, eyes attentive, lips softly closed. Posture within the tight crop: Chin subtly lowered, slight leftward head tilt, relaxed shoulders. Gaze: A near-frontal gaze aimed just beyond the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

Sources: [MUME Silvan](https://mume.org/help/silvan); [Tolkien Gateway: Nandor](https://tolkiengateway.net/wiki/Nandor).

### Half-elven

Family: Half-Elf. Names and aliases: Half-Elf; Half-elf; Peredhel; Peredhil.

**MUME evidence:** MUME explicitly says playable Half-elves resemble Men more than Elves and may have Silvan or Sindarin ancestry. It does not enumerate those ancestries as separate selectable subraces.

**Literary context:** Tolkien’s Half-elven are rare family lineages; MUME deliberately broadens the playable idea. Neither film Elrond nor a single royal lineage should define every portrait.

**Proposed art direction:** Human-weight facial proportions, restrained elven refinement and subtle ears are useful. Give these two their own identities instead of relabelling the same elven pair.

**Avoid / qualifications:** No oversized ears, extremely narrow elven face, royal diadem or separate invented Noldorin/Sindarin/Silvan selectable half-elf categories.

**Male — New**; candidate `Elf-M.png`. Can remain a provisional generic fallback; its prominent ears and fully elven face do not meet the stronger MUME human-resemblance brief.

**Individual personality (art direction):** Personality subtext: He is weighing two good suggestions and can see a little wisdom in each. Expression: Thoughtful hesitation with an almost-smile. Posture within the tight crop: Near frontal, head slightly tilted right, shoulders gently uneven. Gaze: Moving his attention back towards the viewer.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Half-elven, male: an adult human-looking Half-elf with balanced natural facial proportions, subtle elven refinement, dark brown hair, grey-green eyes and small gently tapered ears partly hidden by hair. A man with slightly tousled tied-back hair and a mature, thoughtful face; very light stubble is an artistic option. Clothing: a practical smoke-grey wool cloak over a muted brown travelling tunic with a modest leaf-pattern clasp and a plain linen collar. Preserve the facial and body traits of this people in both sexes. Additional direction: No oversized ears, extremely narrow elven face, royal diadem or separate invented Noldorin/Sindarin/Silvan selectable half-elf categories. Cultural background for this example: Ease between different traditions and an individual traveller’s curiosity. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He is weighing two good suggestions and can see a little wisdom in each. Expression: Thoughtful hesitation with an almost-smile. Posture within the tight crop: Near frontal, head slightly tilted right, shoulders gently uneven. Gaze: Moving his attention back towards the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

**Female — New**; candidate `Elf-F-Sindar.png`. Can remain a provisional fallback; make a new human-looking female for a distinct Half-elven default.

**Individual personality (art direction):** Personality subtext: She has found common ground with a stranger and is inviting the conversation to continue. Expression: An easy, direct smile kept small and natural. Posture within the tight crop: Head a little left of centre, shoulders open without a posed stance. Gaze: Engaged eye contact with the viewer.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Half-elven, female: an adult human-looking Half-elf with balanced natural facial proportions, subtle elven refinement, dark brown hair, grey-green eyes and small gently tapered ears partly hidden by hair. A woman with a practical half-braid, a mature thoughtful face and the same cloth weight and shoulder coverage. Clothing: a practical smoke-grey wool cloak over a muted brown travelling tunic with a modest leaf-pattern clasp and a plain linen collar. Preserve the facial and body traits of this people in both sexes. Additional direction: No oversized ears, extremely narrow elven face, royal diadem or separate invented Noldorin/Sindarin/Silvan selectable half-elf categories. Cultural background for this example: Ease between different traditions and an individual traveller’s curiosity. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She has found common ground with a stranger and is inviting the conversation to continue. Expression: An easy, direct smile kept small and natural. Posture within the tight crop: Head a little left of centre, shoulders open without a posed stance. Gaze: Engaged eye contact with the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Sources: [MUME Half-elves](https://mume.org/help/elrond); [Tolkien Gateway: Half-elven](https://tolkiengateway.net/wiki/Half-elven).

### Longbeard

Family: Dwarf. Names and aliases: Longbeards; Durin’s Folk.

**MUME evidence:** Durin’s people, associated with Khazad-dûm and Erebor, resilience, mining and a history of wandering.

**Literary context:** Dwarven stature and beards are important. Tolkien material describes women as closely resembling men, including beards in explicit texts. The owner now requires beautifully cared-for, elaborately braided beards on every female dwarf portrait.

**Proposed art direction:** A particularly long well-kept beard and travel-worn blue wool are useful artistic shorthand, without requiring mining equipment.

**Avoid / qualifications:** No pickaxe, wizard robe, oversized ceremonial crown or cartoon drinking props. The female portrait must have a full, beautifully groomed, elaborately braided beard; no beardless variant.

**Male — Adapt**; candidate `Dwarf-M-Mage.png`. The long beard and blue cloak are promising. Hood, emblem and clean robe read as mage; no weapon needs removing.

**Individual personality (art direction):** Personality subtext: He has seen a setback like this before and trusts that steady work will get them through. Expression: Weathered patience with a barely visible reassuring smile. Posture within the tight crop: Chin level above the beard, small rightward turn, solid shoulders. Gaze: Looking calmly towards the viewer.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Longbeard, male: a short, stocky adult Dwarf with a broad face, deep-set brown eyes, strong shoulders and a substantial dark brown beard. A man with heavy brows, a long divided beard and practical tied-back hair. Clothing: a travel-worn deep blue wool mantle over a brown tunic, a plain leather collar and a small geometric iron clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: No pickaxe, wizard robe, oversized ceremonial crown or cartoon drinking props. The female portrait must have a full, beautifully groomed, elaborately braided beard; no beardless variant. Cultural background for this example: Durability, remembered journeys and pride in keeping promises. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He has seen a setback like this before and trusts that steady work will get them through. Expression: Weathered patience with a barely visible reassuring smile. Posture within the tight crop: Chin level above the beard, small rightward turn, solid shoulders. Gaze: Looking calmly towards the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Replace the star/sun emblem with a plain geometric clasp; add travel wear and a simple leather collar, preserving the beard and blue mantle.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: He has seen a setback like this before and trusts that steady work will get them through. Expression: Weathered patience with a barely visible reassuring smile. Posture within the tight crop: Chin level above the beard, small rightward turn, solid shoulders. Gaze: Looking calmly towards the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

**Female — New**; candidate `Dwarf-F-Warrior.png`. Useful stocky face reference, but beardless and already a better Firebeard candidate. No distinct bearded Longbeard woman exists.

**Individual personality (art direction):** Personality subtext: She is silently checking that every part of a plan has been properly thought through. Expression: Measured scrutiny with one brow fractionally lifted. Posture within the tight crop: A slight forward inclination, head turned a little left, shoulders firm. Gaze: An attentive, direct look that suggests she expects an answer.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Longbeard, female: a short, stocky adult Dwarf with a broad face, deep-set brown eyes, strong shoulders and a substantial dark brown beard. A woman of the same sturdy people with a broad face and beautifully cared-for dark brown hair and beard. Her long lustrous beard is elaborately arranged in symmetrical interwoven braids cascading over the chest, with neat smaller plaits feeding into the larger braids and a few discreet polished metal cuffs. Keep the braid structure readable at token size and gender differences subtle and natural. Clothing: a travel-worn deep blue wool mantle over a brown tunic, a plain leather collar and a small geometric iron clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: No pickaxe, wizard robe, oversized ceremonial crown or cartoon drinking props. The female portrait must have a full, beautifully groomed, elaborately braided beard; no beardless variant. Cultural background for this example: Durability, remembered journeys and pride in keeping promises. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She is silently checking that every part of a plan has been properly thought through. Expression: Measured scrutiny with one brow fractionally lifted. Posture within the tight crop: A slight forward inclination, head turned a little left, shoulders firm. Gaze: An attentive, direct look that suggests she expects an answer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Sources: [MUME Longbeards](https://mume.org/help/longbeards); [Tolkien Gateway: Durin’s Folk](https://tolkiengateway.net/wiki/Longbeards); [Tolkien Gateway: Dwarves](https://tolkiengateway.net/wiki/Dwarves).

### Firebeard

Family: Dwarf. Names and aliases: Firebeards.

**MUME evidence:** MUME explicitly makes these Dwarves relatively slim and athletic, with a weaponsmithing tradition and a fierce temper.

**Literary context:** One of Tolkien’s seven houses, paired historically with the Broadbeams in the Blue Mountains. The name alone does not prove all their hair must be red.

**Proposed art direction:** Copper-red hair is a convenient visual choice, and matches existing assets. A leaner dwarven shoulder line matters more than forge props.

**Avoid / qualifications:** No compulsory red hair presented as canon, blacksmith hammer, anvil, soot covering the face or raging combat pose. The female portrait must have a full, beautifully groomed, elaborately braided beard; no beardless variant.

**Male — Adapt**; candidate `Dwarf-M-Warrior.png`. Red beard and compact face are a good fit. Helmet and mail can stay for an armoured variant; lighten them for a neutral traveller.

**Individual personality (art direction):** Personality subtext: He has been told a task is difficult and is more interested in trying it than discussing it. Expression: Eager determination with a small challenging grin. Posture within the tight crop: Chin a touch raised, head angled left, one shoulder subtly forward. Gaze: A bright, direct gaze at the viewer.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Firebeard, male: an adult Dwarf with a compact athletic build, broad dwarven face, bright brown eyes and copper-red hair; preserve dwarven weight without the exceptional breadth of a Broadbeam. A man with a full copper-red beard tied in two simple sections. Clothing: a russet travelling mantle over a close-woven brown wool tunic, a well-maintained leather shoulder yoke and a small dark iron clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: No compulsory red hair presented as canon, blacksmith hammer, anvil, soot covering the face or raging combat pose. The female portrait must have a full, beautifully groomed, elaborately braided beard; no beardless variant. Cultural background for this example: Liveliness, exacting pride and a quick spark of determination. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He has been told a task is difficult and is more interested in trying it than discussing it. Expression: Eager determination with a small challenging grin. Posture within the tight crop: Chin a touch raised, head angled left, one shoulder subtly forward. Gaze: A bright, direct gaze at the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Preserve red hair, beard and face; remove helmet and replace mail/plate shoulders with a russet mantle and maintained leather.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: He has been told a task is difficult and is more interested in trying it than discussing it. Expression: Eager determination with a small challenging grin. Posture within the tight crop: Chin a touch raised, head angled left, one shoulder subtly forward. Gaze: A bright, direct gaze at the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

**Female — Adapt**; candidate `Dwarf-F-Warrior.png`. Red braids and an athletic dwarven face are a strong base. A full, beautifully maintained and elaborately braided beard is a required correction.

**Individual personality (art direction):** Personality subtext: She has just finished something demanding and is enjoying the satisfaction before moving on. Expression: Quiet triumph in a restrained half-smile and keen eyes. Posture within the tight crop: A gentle rightward turn, head level, shoulders relaxed after effort. Gaze: Looking back towards the viewer with assured warmth.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Firebeard, female: an adult Dwarf with a compact athletic build, broad dwarven face, bright brown eyes and copper-red hair; preserve dwarven weight without the exceptional breadth of a Broadbeam. A woman with thick copper-red braids, a strong face and a full lustrous copper beard, beautifully maintained and elaborately woven into multiple interlaced plaits with precise clean partings and a few discreet polished copper cuffs. Keep her compact, practical and athletic, with a clear braid silhouette at token size. Clothing: a russet travelling mantle over a close-woven brown wool tunic, a well-maintained leather shoulder yoke and a small dark iron clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: No compulsory red hair presented as canon, blacksmith hammer, anvil, soot covering the face or raging combat pose. The female portrait must have a full, beautifully groomed, elaborately braided beard; no beardless variant. Cultural background for this example: Liveliness, exacting pride and a quick spark of determination. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She has just finished something demanding and is enjoying the satisfaction before moving on. Expression: Quiet triumph in a restrained half-smile and keen eyes. Posture within the tight crop: A gentle rightward turn, head level, shoulders relaxed after effort. Gaze: Looking back towards the viewer with assured warmth.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Preserve the face, copper-red scalp braids and strong dwarven proportions. Add a full lustrous copper beard, beautifully groomed and elaborately woven into multiple interlaced plaits, with clean partings and a few discreet polished copper cuffs. Give her russet travelling cloth and light leather, retaining comparable shoulder coverage and an intelligible braid silhouette at token size.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: She has just finished something demanding and is enjoying the satisfaction before moving on. Expression: Quiet triumph in a restrained half-smile and keen eyes. Posture within the tight crop: A gentle rightward turn, head level, shoulders relaxed after effort. Gaze: Looking back towards the viewer with assured warmth.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

Sources: [MUME Firebeards](https://mume.org/help/firebeards); [Tolkien Gateway: Firebeards](https://tolkiengateway.net/wiki/Firebeards); [Tolkien Gateway: Dwarves](https://tolkiengateway.net/wiki/Dwarves).

### Broadbeam

Family: Dwarf. Names and aliases: Broadbeams.

**MUME evidence:** MUME explicitly describes exceptionally heavy-set Dwarves, great armourers with deliberate, calm bearing and well-maintained armour.

**Literary context:** One of the Blue Mountain houses paired with the Firebeards. Tolkien does not supply a complete facial template or compulsory hair colour.

**Proposed art direction:** The broadest dwarven shoulders, deep chest, calm expression and carefully maintained small iron fittings are the distinguishing choices.

**Avoid / qualifications:** Do not distinguish this house only by wearing full plate. No tiny waist, glamorised armour or wild berserker expression. The female portrait must have a full, beautifully groomed, elaborately braided beard; no beardless variant.

**Male — New**; candidate `Dwarf-M-Warrior.png`. Could be broadened as an adaptation, but it is the same face proposed for Firebeard. A separate broader individual avoids duplicated defaults.

**Individual personality (art direction):** Personality subtext: He is testing an idea against experience before committing himself to it. Expression: Patient scepticism conveyed by a mild narrowing of the eyes. Posture within the tight crop: Heavy shoulders level, head nearly frontal with a slight downward angle. Gaze: Studying the viewer without a confrontational stare.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Broadbeam, male: an exceptionally broad, heavy-set adult Dwarf with a deep chest, very wide shoulders, a broad calm face, dark hair and steady brown eyes. A man with a wide dark beard, neatly ordered braids. Clothing: a heavy charcoal wool travelling coat with a maintained leather shoulder yoke, modest iron edging and a plain sturdy clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: Do not distinguish this house only by wearing full plate. No tiny waist, glamorised armour or wild berserker expression. The female portrait must have a full, beautifully groomed, elaborately braided beard; no beardless variant. Cultural background for this example: Deliberate judgement, dependable strength and care in what is made to last. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He is testing an idea against experience before committing himself to it. Expression: Patient scepticism conveyed by a mild narrowing of the eyes. Posture within the tight crop: Heavy shoulders level, head nearly frontal with a slight downward angle. Gaze: Studying the viewer without a confrontational stare.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

**Female — New**; candidate `Dwarf-F-Warrior-2.png`. Helmet, axe and essentially the existing red-haired female identity provide little distinct Broadbeam character. Prefer a new, much broader individual.

**Individual personality (art direction):** Personality subtext: She is content that the preparations are sound and has time to enjoy the company. Expression: A slow, understated smile and settled eyes. Posture within the tight crop: Very broad shoulders at rest, head turned a little left, chin level. Gaze: A sociable gaze just to the viewer’s right.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Broadbeam, female: an exceptionally broad, heavy-set adult Dwarf with a deep chest, very wide shoulders, a broad calm face, dark hair and steady brown eyes. A woman with the same great breadth, beautifully maintained dark hair and beard. Her full broad beard is elaborately arranged in a fan of symmetrical interwoven braids, smaller neat plaits joining larger ones, with a few discreet polished iron or silver cuffs. Keep its substantial volume and clean patterned silhouette visible at token size. Clothing: a heavy charcoal wool travelling coat with a maintained leather shoulder yoke, modest iron edging and a plain sturdy clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: Do not distinguish this house only by wearing full plate. No tiny waist, glamorised armour or wild berserker expression. The female portrait must have a full, beautifully groomed, elaborately braided beard; no beardless variant. Cultural background for this example: Deliberate judgement, dependable strength and care in what is made to last. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She is content that the preparations are sound and has time to enjoy the company. Expression: A slow, understated smile and settled eyes. Posture within the tight crop: Very broad shoulders at rest, head turned a little left, chin level. Gaze: A sociable gaze just to the viewer’s right.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Sources: [MUME Broadbeams](https://mume.org/help/broadbeams); [Tolkien Gateway: Broadbeams](https://tolkiengateway.net/wiki/Broadbeams); [Tolkien Gateway: Dwarves](https://tolkiengateway.net/wiki/Dwarves).

### Harfoot

Family: Hobbit. Names and aliases: Harfoots.

**MUME evidence:** MUME describes the smallest and shortest hobbits, browner skin, no beards and no footwear. Nimbleness should read through proportion, not a drawn dagger.

**Literary context:** Tolkien’s Prologue supports the same build, complexion and beardlessness. Their regular clothes need not resemble a nomadic screen adaptation.

**Proposed art direction:** Keep clearly adult hobbit proportions: a compact round face and short neck. Slightly richer skin colour is a relative literary cue, not one exact swatch.

**Avoid / qualifications:** No beard, child proportions, compulsory ragged nomad costume, big ears copied from Elves or oversized human armour.

**Male — Adapt**; candidate `Hobbit-M-Adventurer.png`. Round cheerful face reads clearly as a hobbit. Light reddish complexion, sword hilt and breastplate need changes for a representative neutral Harfoot.

**Individual personality (art direction):** Personality subtext: He has a useful shortcut to suggest but is waiting for the right moment to chime in. Expression: Conspiratorial good humour with a tiny closed-mouth grin. Posture within the tight crop: Head tipped slightly forward and right, compact shoulders loosely settled. Gaze: Looking up towards the viewer with lively attention.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Harfoot, male: a small adult Hobbit with compact shoulders, a round expressive mature face, warm brown skin, dark brown curls, brown eyes and no facial hair. A man with neat short curls, a compact rounded face. Clothing: an olive travelling cloak over a rust-brown wool waistcoat and a plain cream linen collar, with a simple wooden button. Preserve the facial and body traits of this people in both sexes. Additional direction: No beard, child proportions, compulsory ragged nomad costume, big ears copied from Elves or oversized human armour. Cultural background for this example: Everyday sociability and an observant, practical approach to unfamiliar roads. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He has a useful shortcut to suggest but is waiting for the right moment to chime in. Expression: Conspiratorial good humour with a tiny closed-mouth grin. Posture within the tight crop: Head tipped slightly forward and right, compact shoulders loosely settled. Gaze: Looking up towards the viewer with lively attention.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Preserve adult rounded face and curl silhouette; give warm brown skin and dark brown curls; remove sword hilt and breastplate; add plain waistcoat and cloak.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: He has a useful shortcut to suggest but is waiting for the right moment to chime in. Expression: Conspiratorial good humour with a tiny closed-mouth grin. Posture within the tight crop: Head tipped slightly forward and right, compact shoulders loosely settled. Gaze: Looking up towards the viewer with lively attention.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

**Female — Adapt**; candidate `Hobbit-F-Cleric.png`. Brown curls and relatively warm skin are useful. Remove the torch and cross-shaped pendant; keep the adult round face.

**Individual personality (art direction):** Personality subtext: She is taking stock of unfamiliar company and deciding who can be relied upon. Expression: Shrewd curiosity with a lightly raised eyebrow. Posture within the tight crop: Small leftward turn, chin level, one shoulder slightly higher. Gaze: A frank, evaluative look towards the viewer.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Harfoot, female: a small adult Hobbit with compact shoulders, a round expressive mature face, warm brown skin, dark brown curls, brown eyes and no facial hair. A woman with short gathered curls, a compact rounded face and the same everyday travelling layers. Clothing: an olive travelling cloak over a rust-brown wool waistcoat and a plain cream linen collar, with a simple wooden button. Preserve the facial and body traits of this people in both sexes. Additional direction: No beard, child proportions, compulsory ragged nomad costume, big ears copied from Elves or oversized human armour. Cultural background for this example: Everyday sociability and an observant, practical approach to unfamiliar roads. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She is taking stock of unfamiliar company and deciding who can be relied upon. Expression: Shrewd curiosity with a lightly raised eyebrow. Posture within the tight crop: Small leftward turn, chin level, one shoulder slightly higher. Gaze: A frank, evaluative look towards the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Remove torch, hand and religious pendant; use an olive mantle and plain waistcoat; retain curls and make the complexion warm brown.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: She is taking stock of unfamiliar company and deciding who can be relied upon. Expression: Shrewd curiosity with a lightly raised eyebrow. Posture within the tight crop: Small leftward turn, chin level, one shoulder slightly higher. Gaze: A frank, evaluative look towards the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

Sources: [MUME Harfoots](https://mume.org/help/harfoot); [Tolkien Gateway: Harfoots](https://tolkiengateway.net/wiki/Harfoots).

### Stoor

Family: Hobbit. Names and aliases: Stoors.

**MUME evidence:** MUME’s heftiest hobbits, at home near marshes and rivers. The only hobbit group able to grow facial hair.

**Literary context:** Tolkien adds broader builds and larger hands and feet. Facial hair is possible, not a requirement for every individual, and a huge dwarf beard is unnecessary.

**Proposed art direction:** A broad adult face and solid short shoulders communicate Stoor ancestry within a bust crop. Riverproof-looking wool/leather is an artistic clothing choice.

**Avoid / qualifications:** No Gollum anatomy, compulsory fishing rod, boat, dwarf beard or lean elven face.

**Male — Adapt**; candidate `Hobbit-M-Warrior-older.png`. Its beard makes it a credible Stoor individual; armour, sword and pipe dominate, and the face is rather human-like.

**Individual personality (art direction):** Personality subtext: He is working out whether the next stretch will be troublesome and refuses to hurry the judgement. Expression: Good-natured doubt with a lightly pursed mouth. Posture within the tight crop: Broad shoulders settled low, head slightly left and chin tucked. Gaze: Looking a little to the viewer’s right.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Stoor, male: a broad heavy-set adult Hobbit with a short sturdy neck, wide cheeks, brown curls, brown eyes and a weathered healthy complexion. A man with short curls, a modest chin beard and sideburns rather than an enormous dwarven beard. Clothing: a dark teal wool travelling jacket over an undyed linen collar and a simple brown weatherproof leather shoulder cape, with plain horn buttons. Preserve the facial and body traits of this people in both sexes. Additional direction: No Gollum anatomy, compulsory fishing rod, boat, dwarf beard or lean elven face. Cultural background for this example: Practical steadiness and a resourceful life close to rivers and marshes. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He is working out whether the next stretch will be troublesome and refuses to hurry the judgement. Expression: Good-natured doubt with a lightly pursed mouth. Posture within the tight crop: Broad shoulders settled low, head slightly left and chin tucked. Gaze: Looking a little to the viewer’s right.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Preserve age and beard character but reduce the beard to modest chin hair; broaden cheeks slightly; remove sword and pipe; replace plate with river-travelling wool and leather.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: He is working out whether the next stretch will be troublesome and refuses to hurry the judgement. Expression: Good-natured doubt with a lightly pursed mouth. Posture within the tight crop: Broad shoulders settled low, head slightly left and chin tucked. Gaze: Looking a little to the viewer’s right.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

**Female — New**. No clearly heavy-set adult female hobbit with a broad face and neutral clothes.

**Individual personality (art direction):** Personality subtext: She has decided the weather is manageable and is ready to get on with the day. Expression: Brisk optimism with a restrained smile and purposeful eyes. Posture within the tight crop: Head held level with a slight rightward turn, sturdy shoulders open. Gaze: Looking directly towards the viewer.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Stoor, female: a broad heavy-set adult Hobbit with a short sturdy neck, wide cheeks, brown curls, brown eyes and a weathered healthy complexion. A woman with a wide mature face and tied-back brown curls; facial hair is not needed as a female identifier. Clothing: a dark teal wool travelling jacket over an undyed linen collar and a simple brown weatherproof leather shoulder cape, with plain horn buttons. Preserve the facial and body traits of this people in both sexes. Additional direction: No Gollum anatomy, compulsory fishing rod, boat, dwarf beard or lean elven face. Cultural background for this example: Practical steadiness and a resourceful life close to rivers and marshes. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She has decided the weather is manageable and is ready to get on with the day. Expression: Brisk optimism with a restrained smile and purposeful eyes. Posture within the tight crop: Head held level with a slight rightward turn, sturdy shoulders open. Gaze: Looking directly towards the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Sources: [MUME Stoors](https://mume.org/help/stoor); [Tolkien Gateway: Stoors](https://tolkiengateway.net/wiki/Stoors).

### Fallohide

Family: Hobbit. Names and aliases: Fallohides; historical Fallohid spelling.

**MUME evidence:** MUME’s taller, slimmer, fairer and least common hobbit group, more open to travel.

**Literary context:** Tolkien adds fairer hair and a fondness for trees and woodland; beardless. Taller is relative to other hobbits, not a human body with a young face.

**Proposed art direction:** A narrower adult hobbit face, light curls and a softly finished green cloak give a readable contrast with Harfoot and Stoor.

**Avoid / qualifications:** No human-sized body, child face, elven ears, glowing herb bundle or obligatory thief tools.

**Male — Adapt**; candidate `Hobbit-M-Younger-Traveller.png`. Good traveller outline, but the youthful face is close to a child and the hair is brown. Use only after making him clearly adult and fairer-haired.

**Individual personality (art direction):** Personality subtext: He has caught sight of something new along the road and wants to know its story. Expression: Wonder tempered by adult confidence, with lifted brows. Posture within the tight crop: Chin slightly raised, head turned right, narrow shoulders relaxed. Gaze: Gazing just beyond the viewer’s left side.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Fallohide, male: an adult Hobbit with a slightly longer slimmer face and narrower shoulders than other hobbits, fair skin, light sandy curls, clear hazel eyes and no beard. A man with loose sandy curls, a mature curious face and gentle confidence. Clothing: a soft fern-green travelling cloak over a warm beige waistcoat and cream linen collar, with a simple polished wooden clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: No human-sized body, child face, elven ears, glowing herb bundle or obligatory thief tools. Cultural background for this example: An interest in travel and a readiness to explore beyond familiar company. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He has caught sight of something new along the road and wants to know its story. Expression: Wonder tempered by adult confidence, with lifted brows. Posture within the tight crop: Chin slightly raised, head turned right, narrow shoulders relaxed. Gaze: Gazing just beyond the viewer’s left side.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Keep hood and general clothing silhouette; mature facial proportions to an adult, lighten curls to sandy, and replace chainmail with a beige waistcoat.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: He has caught sight of something new along the road and wants to know its story. Expression: Wonder tempered by adult confidence, with lifted brows. Posture within the tight crop: Chin slightly raised, head turned right, narrow shoulders relaxed. Gaze: Gazing just beyond the viewer’s left side.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

**Female — Adapt**; candidate `Hobbit-F-Cleric 2.png`. Neutral green hood and reddish curls are promising; the sun/star pendant and elongated near-human proportions weaken a default match.

**Individual personality (art direction):** Personality subtext: She is considering an interesting detour and already suspects it will be worth the trouble. Expression: A quietly mischievous half-smile. Posture within the tight crop: Head tilted a few degrees left, one shoulder gently forward. Gaze: A knowing glance back at the viewer.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Fallohide, female: an adult Hobbit with a slightly longer slimmer face and narrower shoulders than other hobbits, fair skin, light sandy curls, clear hazel eyes and no beard. A woman with loose sandy curls tied behind the neck, a mature curious face and the same travel outfit. Clothing: a soft fern-green travelling cloak over a warm beige waistcoat and cream linen collar, with a simple polished wooden clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: No human-sized body, child face, elven ears, glowing herb bundle or obligatory thief tools. Cultural background for this example: An interest in travel and a readiness to explore beyond familiar company. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She is considering an interesting detour and already suspects it will be worth the trouble. Expression: A quietly mischievous half-smile. Posture within the tight crop: Head tilted a few degrees left, one shoulder gently forward. Gaze: A knowing glance back at the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Remove the pendant; lighten curls to sandy; give a mature, gently narrower hobbit face and short neck. Preserve green cloak.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: She is considering an interesting detour and already suspects it will be worth the trouble. Expression: A quietly mischievous half-smile. Posture within the tight crop: Head tilted a few degrees left, one shoulder gently forward. Gaze: A knowing glance back at the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

Sources: [MUME Fallohides](https://mume.org/help/fallohide); [Tolkien Gateway: Fallohides](https://tolkiengateway.net/wiki/Fallohides).

### Tarkhnarb

Family: Orc. Names and aliases: Uruk-Tarkhnarb; Goblin-town Orc.

**MUME evidence:** The common Goblin Gate tribe, allied with Sauron’s other forces. Tunnel life, shared equipment and herbs are stronger leads than invented tribal anatomy.

**Literary context:** Tolkien provides broad orcish forms, not a description of this MUME tribe. Do not import an Isengard film uniform as evidence.

**Proposed art direction:** Use the set’s muted olive-green orc convention, broad brow and worn patchwork leather. No exclusive tribal pigment is established.

**Avoid / qualifications:** No automatic white hand, towering film Uruk-hai physique, giant tusks, skull staff, drawn blade or sexualised female anatomy.

**Male — Reuse**; candidate `Orc-M-Snaga.png`. Neutral closed-mouth orc with subdued equipment and no weapon. A plausible generic Tarkhnarb; Snaga is not a fourth selectable tribe.

**Individual personality (art direction):** Personality subtext: He is listening for the useful part of a boast and is not easily impressed. Expression: Dry scepticism with one brow lowered and the mouth restrained. Posture within the tight crop: Head slightly right, chin lowered, compact shoulders braced evenly. Gaze: A sidelong look near the viewer.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Tarkhnarb, male: an adult Orc with a heavy low brow, broad flattened nose, strong jaw, restrained crooked lower tusks, pointed ears, dark eyes and muted olive skin matching the existing set. A male Orc with short uneven dark hair, a heavy brow. Clothing: a soot-brown wool hood resting behind the head, a patched dark leather travelling jerkin and a plain scavenged iron clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: No automatic white hand, towering film Uruk-hai physique, giant tusks, skull staff, drawn blade or sexualised female anatomy. Cultural background for this example: A group traveller’s practical judgement and sharp awareness of shared risks. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He is listening for the useful part of a boast and is not easily impressed. Expression: Dry scepticism with one brow lowered and the mouth restrained. Posture within the tight crop: Head slightly right, chin lowered, compact shoulders braced evenly. Gaze: A sidelong look near the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

**Female — Reuse**; candidate `Orc-F-Snaga.png`. Neutral closed-mouth orc in worn leather with no weapon. A plausible counterpart and generic Tarkhnarb.

**Individual personality (art direction):** Personality subtext: She has worked out what the group needs next and expects the others to keep up. Expression: Businesslike confidence with a faintly impatient brow. Posture within the tight crop: Nearly frontal, chin level, one shoulder subtly advanced. Gaze: An intent look straight towards the viewer.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Tarkhnarb, female: an adult Orc with a heavy low brow, broad flattened nose, strong jaw, restrained crooked lower tusks, pointed ears, dark eyes and muted olive skin matching the existing set. A female Orc with tied-back uneven dark hair, equally strong orcish features. Clothing: a soot-brown wool hood resting behind the head, a patched dark leather travelling jerkin and a plain scavenged iron clasp. Preserve the facial and body traits of this people in both sexes. Additional direction: No automatic white hand, towering film Uruk-hai physique, giant tusks, skull staff, drawn blade or sexualised female anatomy. Cultural background for this example: A group traveller’s practical judgement and sharp awareness of shared risks. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She has worked out what the group needs next and expects the others to keep up. Expression: Businesslike confidence with a faintly impatient brow. Posture within the tight crop: Nearly frontal, chin level, one shoulder subtly advanced. Gaze: An intent look straight towards the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Sources: [MUME Tarkhnarb](https://mume.org/help/tarkhnarb); [MUME Orcs](https://mume.org/help/orcs); [Tolkien Gateway: Orcs](https://tolkiengateway.net/wiki/Orcs).

### Morruhk

Family: Orc. Names and aliases: Uruk-Morruhk; Morruhk-hai; repo typo Mohruuk.

**MUME evidence:** A small western Misty Mountain tribe allied with the Tarkhnarb. MUME specifically identifies ritual scarification, keen smell and warg expertise.

**Literary context:** This tribal identity is MUME material, not a separate Tolkien-documented people. Generic orc lore does not add an authoritative scar pattern or skin colour.

**Proposed art direction:** The useful specific cue is a restrained, repeatable scar arrangement. Proposed two short parallel cheek scars are an art convention, not an official pattern.

**Avoid / qualifications:** No warg in frame, riding weapon or invented compulsory tribal tattoo. Do not use a mohawk alone as proof of Morruhk ancestry.

**Male — Adapt**; candidate `Orc-M-Mohruuk.png`. Already intended as Morruhk and neutral in pose. Correct the output filename to Orc-M-Morruhk.png; the old spelling is retained here only to identify the source. Make the ritual scars readable at token size.

**Individual personality (art direction):** Personality subtext: He has noticed a change in the air and is listening before deciding what it means. Expression: Concentrated interest, nostrils slightly attentive, mouth at rest. Posture within the tight crop: Head turned a little left and subtly inclined forward, shoulders loose. Gaze: Focused just outside the viewer’s right shoulder.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Morruhk, male: an adult Orc with a broad sensitive nose, low brow, strong jaw, small uneven lower tusks, pointed ears and muted olive skin, with two short healed parallel ritual scars on each cheek. A male Orc with a short dark crest, strong nostrils. Clothing: a worn umber travelling jerkin, a close wool neck wrap, a plain leather mantle and a simple iron buckle, with practical repairs. Preserve the facial and body traits of this people in both sexes. Additional direction: No warg in frame, riding weapon or invented compulsory tribal tattoo. Do not use a mohawk alone as proof of Morruhk ancestry. Cultural background for this example: A distinctive tribal identity and an experienced animal-handler’s attention to small signals. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He has noticed a change in the air and is listening before deciding what it means. Expression: Concentrated interest, nostrils slightly attentive, mouth at rest. Posture within the tight crop: Head turned a little left and subtly inclined forward, shoulders loose. Gaze: Focused just outside the viewer’s right shoulder.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Retain face and short dark crest; add subtle healed ritual cheek scars; keep practical leather and muted olive skin. Deliver under the corrected filename Orc-M-Morruhk.png.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: He has noticed a change in the air and is listening before deciding what it means. Expression: Concentrated interest, nostrils slightly attentive, mouth at rest. Posture within the tight crop: Head turned a little left and subtly inclined forward, shoulders loose. Gaze: Focused just outside the viewer’s right shoulder.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

**Female — Adapt**; candidate `Orc-F-Mohruuk.png`. Matching intended pair. Correct the output filename to Orc-F-Morruhk.png and make the scarification readable. No class prop needs removal.

**Individual personality (art direction):** Personality subtext: She has recognised a familiar sign and privately enjoys being first to understand it. Expression: A contained, wry smile with an alert eye line. Posture within the tight crop: Chin a fraction raised, head tilted right, shoulders settled asymmetrically. Gaze: A brief appraising glance towards the viewer.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Morruhk, female: an adult Orc with a broad sensitive nose, low brow, strong jaw, small uneven lower tusks, pointed ears and muted olive skin, with two short healed parallel ritual scars on each cheek. A female Orc with a short dark crest, equally strong nostrils. Clothing: a worn umber travelling jerkin, a close wool neck wrap, a plain leather mantle and a simple iron buckle, with practical repairs. Preserve the facial and body traits of this people in both sexes. Additional direction: No warg in frame, riding weapon or invented compulsory tribal tattoo. Do not use a mohawk alone as proof of Morruhk ancestry. Cultural background for this example: A distinctive tribal identity and an experienced animal-handler’s attention to small signals. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She has recognised a familiar sign and privately enjoys being first to understand it. Expression: A contained, wry smile with an alert eye line. Posture within the tight crop: Chin a fraction raised, head tilted right, shoulders settled asymmetrically. Gaze: A brief appraising glance towards the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Retain face and short dark crest; add the same restrained healed ritual cheek scars as the male; preserve comparable practical leather coverage. Deliver under the corrected filename Orc-F-Morruhk.png.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: She has recognised a familiar sign and privately enjoys being first to understand it. Expression: A contained, wry smile with an alert eye line. Posture within the tight crop: Chin a fraction raised, head tilted right, shoulders settled asymmetrically. Gaze: A brief appraising glance towards the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

Sources: [MUME Morruhk](https://mume.org/help/morruhk); [MUME Orcs](https://mume.org/help/orcs); [Tolkien Gateway: Orcs](https://tolkiengateway.net/wiki/Orcs).

### Zaugurz

Family: Orc. Names and aliases: Uruk-Zaugurz; renegade faction.

**MUME evidence:** A hardened northern tribe, hostile to the Tarkhnarb and their allies as well as the Free People. Snow movement and resistance to cold support a distinct travel outfit.

**Literary context:** MUME-specific tribe. No Tolkien source fixes their tribal face, skin colour or jewellery. Cold origins do not imply white or blue skin.

**Proposed art direction:** Heavy patched wool, a high collar and a rough fur-edged mantle show northern life without giving them a warrior-only identity.

**Avoid / qualifications:** No obligatory pale skin, snow background, berserker weapon, Tarkhnarb/Sauron badge or bare-armed winter costume.

**Male — Adapt**; candidate `Orc-M-Renegade.png`. Bald scarred individual can suit a Zaugurz, but sword, bare arm and combat pose are poor defaults. Renegade is suggestive, not proof of tribe.

**Individual personality (art direction):** Personality subtext: He is conserving his attention for the next difficult stretch rather than dwelling on the last. Expression: Tired resolve with relaxed lips and an unwavering brow. Posture within the tight crop: Level chin, small leftward turn, shoulders held close and steady. Gaze: Looking just past the viewer into the near distance.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Zaugurz, male: an adult Orc with weathered muted olive-brown skin, a heavy brow, broad nose, angular scarred cheeks, small tusks and dark eyes. A male Orc with close-cropped uneven dark hair, a hard-set jaw. Clothing: a thick patched charcoal wool tunic beneath a rough fur-edged brown travelling mantle, a high neck wrap and scavenged leather shoulder straps. Preserve the facial and body traits of this people in both sexes. Additional direction: No obligatory pale skin, snow background, berserker weapon, Tarkhnarb/Sauron badge or bare-armed winter costume. Cultural background for this example: Self-reliance and the economy of someone accustomed to a hard northern journey. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He is conserving his attention for the next difficult stretch rather than dwelling on the last. Expression: Tired resolve with relaxed lips and an unwavering brow. Posture within the tight crop: Level chin, small leftward turn, shoulders held close and steady. Gaze: Looking just past the viewer into the near distance.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Preserve bald scarred adult orc face; remove sword and raised arm; close mouth; add thick patched wool, high collar and fur-edged travel mantle.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: He is conserving his attention for the next difficult stretch rather than dwelling on the last. Expression: Tired resolve with relaxed lips and an unwavering brow. Posture within the tight crop: Level chin, small leftward turn, shoulders held close and steady. Gaze: Looking just past the viewer into the near distance.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

**Female — Adapt**; candidate `Orc-F-Scarred.png`. Weathered scarred face is a useful base, but it lacks a northern outfit and is snarling. Scars alone do not establish tribe.

**Individual personality (art direction):** Personality subtext: She has judged a stranger capable and gives the smallest sign of acknowledgement. Expression: Guarded respect with a nearly imperceptible softening around the eyes. Posture within the tight crop: Near frontal, chin slightly lowered, one shoulder eased back. Gaze: Brief, level eye contact with the viewer.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Zaugurz, female: an adult Orc with weathered muted olive-brown skin, a heavy brow, broad nose, angular scarred cheeks, small tusks and dark eyes. A female Orc with practical tied-back dark hair, equally weathered strong features. Clothing: a thick patched charcoal wool tunic beneath a rough fur-edged brown travelling mantle, a high neck wrap and scavenged leather shoulder straps. Preserve the facial and body traits of this people in both sexes. Additional direction: No obligatory pale skin, snow background, berserker weapon, Tarkhnarb/Sauron badge or bare-armed winter costume. Cultural background for this example: Self-reliance and the economy of someone accustomed to a hard northern journey. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She has judged a stranger capable and gives the smallest sign of acknowledgement. Expression: Guarded respect with a nearly imperceptible softening around the eyes. Posture within the tight crop: Near frontal, chin slightly lowered, one shoulder eased back. Gaze: Brief, level eye contact with the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Preserve face and hair; close mouth to a controlled expression; replace thin exposed layers and shoulder armour with thick wool and a fur-edged mantle.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: She has judged a stranger capable and gives the smallest sign of acknowledgement. Expression: Guarded respect with a nearly imperceptible softening around the eyes. Posture within the tight crop: Near frontal, chin slightly lowered, one shoulder eased back. Gaze: Brief, level eye contact with the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

Sources: [MUME Zaugurz](https://mume.org/help/uruk-zaugurz); [MUME Orcs](https://mume.org/help/orcs); [Tolkien Gateway: Orcs](https://tolkiengateway.net/wiki/Orcs).

### Cave Troll

Family: Troll. Names and aliases: Cave; Cave-troll.

**MUME evidence:** Huge cavern-dwelling trolls with dark green scales and flat toeless feet. MUME distinguishes cave-adapted recovery and powerful bashes.

**Literary context:** The greenish scaled arm at Moria provides a useful literary basis. Feet cannot be used as a visible identity cue in head-and-shoulders artwork.

**Proposed art direction:** Expose dark green scale texture at neck and cheek; huge shoulders and a low brow distinguish them from orcs. Armour is an option, not necessary anatomy.

**Avoid / qualifications:** No miniature orc proportions, toeless feet inserted into the portrait, glowing eyes or obligatory heavy plate. Female details are artistic inference.

**Male — Reuse**; candidate `Troll-M-Cave-Armoured.png`. Large bald green/scaled troll and neutral pose fit. Armour gives a martial flavour but no raised weapon; a strong existing default candidate.

**Individual personality (art direction):** Personality subtext: He is considering an unfamiliar sound and has no intention of rushing his conclusion. Expression: Puzzled attention beneath a heavy brow, mouth loosely closed. Posture within the tight crop: Huge head inclined slightly right, massive shoulders at ease. Gaze: Looking a little to the viewer’s left.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Cave Troll, male: an enormous adult Troll with a massive low-browed head, broad blunt nose, thick dark green scaled neck and shoulders, small deep-set eyes and heavy jaws. A male Troll with sparse coarse dark hair, a huge heavy face. Clothing: a plain thick dark leather shoulder wrap over a rough charcoal wool collar, leaving cheek and neck scales visible. Preserve the facial and body traits of this people in both sexes. Additional direction: No miniature orc proportions, toeless feet inserted into the portrait, glowing eyes or obligatory heavy plate. Female details are artistic inference. Cultural background for this example: Immense physical presence expressed through unhurried, individual reactions. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He is considering an unfamiliar sound and has no intention of rushing his conclusion. Expression: Puzzled attention beneath a heavy brow, mouth loosely closed. Posture within the tight crop: Huge head inclined slightly right, massive shoulders at ease. Gaze: Looking a little to the viewer’s left.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

**Female — Reuse**; candidate `Troll-F-Cave-Armoured.png`. Matching large green troll in worn armour and a neutral pose. Works directly; an unarmoured alternative would reduce class emphasis.

**Individual personality (art direction):** Personality subtext: She finds a companion’s predicament mildly amusing but has not decided whether to help. Expression: A slow, restrained smirk and one subtly lifted brow. Posture within the tight crop: Small leftward head turn, chin level, one broad shoulder slightly forward. Gaze: A sideways glance returning towards the viewer.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Cave Troll, female: an enormous adult Troll with a massive low-browed head, broad blunt nose, thick dark green scaled neck and shoulders, small deep-set eyes and heavy jaws. A female Troll with coarse dark hair tied loosely back, an equally massive face. Clothing: a plain thick dark leather shoulder wrap over a rough charcoal wool collar, leaving cheek and neck scales visible. Preserve the facial and body traits of this people in both sexes. Additional direction: No miniature orc proportions, toeless feet inserted into the portrait, glowing eyes or obligatory heavy plate. Female details are artistic inference. Cultural background for this example: Immense physical presence expressed through unhurried, individual reactions. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She finds a companion’s predicament mildly amusing but has not decided whether to help. Expression: A slow, restrained smirk and one subtly lifted brow. Posture within the tight crop: Small leftward head turn, chin level, one broad shoulder slightly forward. Gaze: A sideways glance returning towards the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Sources: [MUME Cave Troll](https://mume.org/help/cave_troll); [Tolkien Gateway: Cave-trolls](https://tolkiengateway.net/wiki/Cave-trolls).

### Hill Troll

Family: Troll. Names and aliases: Hill; Hill-troll.

**MUME evidence:** Scaled trolls of hills and moors, often hammer-wielders. For the default, the hard hide matters more than depicting the hammer.

**Literary context:** Tolkien describes large man-like, hard-scaled hill-trolls. Differences from cave forms are not a complete fixed head taxonomy.

**Proposed art direction:** Use a blunt rugged face, hard mottled olive-grey hide and weathered coarse clothing. Exact colour and head shape are proposed visual differences.

**Avoid / qualifications:** No raised hammer, leather-smooth human skin, giant orc ears as the only cue, or prettified female anatomy.

**Male — Reuse**; candidate `Troll-M-Hill-1.png`. Already a rough scaled, hide-clothed hill troll, with no visible weapon. Open mouth is expressive but still usable as the existing default.

**Individual personality (art direction):** Personality subtext: He is satisfied with the day’s progress and sees no reason to announce it. Expression: Quiet contentment in relaxed eyes and a faint mouth-corner lift. Posture within the tight crop: Head almost frontal, chin a touch raised, heavy shoulders resting low. Gaze: A steady gaze near the viewer.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Hill Troll, male: a huge adult Troll with a broad blunt face, heavy brows, small deep-set eyes, hard mottled olive-grey scales, a thick neck and very broad shoulders. A male Troll with sparse coarse hair, a huge blunt nose. Clothing: a weathered earth-brown hide mantle over a coarse dark wool collar, secured with a plain leather thong. Preserve the facial and body traits of this people in both sexes. Additional direction: No raised hammer, leather-smooth human skin, giant orc ears as the only cue, or prettified female anatomy. Cultural background for this example: Weathered confidence and a broad, grounded physical presence. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He is satisfied with the day’s progress and sees no reason to announce it. Expression: Quiet contentment in relaxed eyes and a faint mouth-corner lift. Posture within the tight crop: Head almost frontal, chin a touch raised, heavy shoulders resting low. Gaze: A steady gaze near the viewer.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

**Female — Adapt**; candidate `Troll-F.png`. A possible hill-traveller base, but the club, reaching hand, smooth warm skin and dynamic pose obscure the troll subtype.

**Individual personality (art direction):** Personality subtext: She is giving a doubtful suggestion one more moment of consideration. Expression: Measured suspicion with a small crease at the brow. Posture within the tight crop: Head angled slightly down and right, shoulders square but unforced. Gaze: Looking directly at the viewer from under the brow.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Hill Troll, female: a huge adult Troll with a broad blunt face, heavy brows, small deep-set eyes, hard mottled olive-grey scales, a thick neck and very broad shoulders. A female Troll with coarse dark hair bound back, a huge blunt nose and equally heavy hill-troll proportions. Clothing: a weathered earth-brown hide mantle over a coarse dark wool collar, secured with a plain leather thong. Preserve the facial and body traits of this people in both sexes. Additional direction: No raised hammer, leather-smooth human skin, giant orc ears as the only cue, or prettified female anatomy. Cultural background for this example: Weathered confidence and a broad, grounded physical presence. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She is giving a doubtful suggestion one more moment of consideration. Expression: Measured suspicion with a small crease at the brow. Posture within the tight crop: Head angled slightly down and right, shoulders square but unforced. Gaze: Looking directly at the viewer from under the brow.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Remove club and reaching hand; square up shoulders; close mouth; add hard mottled olive-grey scale texture to neck and cheeks; keep rough travel hide.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: She is giving a doubtful suggestion one more moment of consideration. Expression: Measured suspicion with a small crease at the brow. Posture within the tight crop: Head angled slightly down and right, shoulders square but unforced. Gaze: Looking directly at the viewer from under the brow.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

Sources: [MUME Hill Troll](https://mume.org/help/hill_troll); [Tolkien Gateway: Hill-trolls](https://tolkiengateway.net/wiki/Hill-trolls).

### Mountain Troll

Family: Troll. Names and aliases: Mountain; Mountain-troll.

**MUME evidence:** MUME specifically calls them the tallest and wildest trolls, with great strength and efficiency moving large obstacles and rams.

**Literary context:** Tolkien mentions mountain-trolls at Grond but gives very little anatomical description. MUME’s size distinction is usable; exact colour and hair are art choices.

**Proposed art direction:** A higher cranium, longer neck-to-shoulder line and great upright mass suggest height in a bust. Do not simply shrink the head to fit a tall full body.

**Avoid / qualifications:** No ram, raised club, rock background, stone elemental anatomy or claim that ochre skin is established Tolkien lore.

**Male — Adapt**; candidate `Troll-M-Mountain.png`. Already the right paired design and rough clothing; visible club creates a fighting pose.

**Individual personality (art direction):** Personality subtext: He is eager to tackle the obstacle ahead and expects it to move. Expression: Contained anticipation with a tight, confident grin. Posture within the tight crop: High-browed head turned slightly left, chin level, one shoulder forward. Gaze: A direct, challenging gaze kept short of a glare.

<details><summary>Male full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Mountain Troll, male: an immense adult Troll with a tall heavy cranium, deeply set eyes, a rugged broad face, massive upright shoulders and weathered ochre-olive thick hide. A male Troll with sparse dark hair, a huge high-browed head. Clothing: a thick ochre-brown rough hide mantle over a coarse wool collar, fixed with a simple broad leather tie. Preserve the facial and body traits of this people in both sexes. Additional direction: No ram, raised club, rock background, stone elemental anatomy or claim that ochre skin is established Tolkien lore. Cultural background for this example: Enormous strength and restless energy given an individual, readable temperament. These performance cues are individual art direction, not universal racial temperament. Personality subtext: He is eager to tackle the obstacle ahead and expects it to move. Expression: Contained anticipation with a tight, confident grin. Posture within the tight crop: High-browed head turned slightly left, chin level, one shoulder forward. Gaze: A direct, challenging gaze kept short of a glare.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Remove club and raised hand; keep the face, ochre-olive hide and rough mantle; use a steady closed-mouth expression.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: He is eager to tackle the obstacle ahead and expects it to move. Expression: Contained anticipation with a tight, confident grin. Posture within the tight crop: High-browed head turned slightly left, chin level, one shoulder forward. Gaze: A direct, challenging gaze kept short of a glare.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

**Female — Adapt**; candidate `Troll-F-Mountain.png`. Already a matching female mountain-troll design; club and snarl need toning down.

**Individual personality (art direction):** Personality subtext: She is impatient with delay but is listening for a reason worth waiting. Expression: Restrained impatience with a questioning brow and a relaxed jaw. Posture within the tight crop: Head tipped a few degrees right, chin slightly lowered, shoulders firm. Gaze: An assessing look just to the viewer’s left.

<details><summary>Female full generation prompt</summary>

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

Subject: Mountain Troll, female: an immense adult Troll with a tall heavy cranium, deeply set eyes, a rugged broad face, massive upright shoulders and weathered ochre-olive thick hide. A female Troll with coarse dark hair tied back, an equally huge high-browed head. Clothing: a thick ochre-brown rough hide mantle over a coarse wool collar, fixed with a simple broad leather tie. Preserve the facial and body traits of this people in both sexes. Additional direction: No ram, raised club, rock background, stone elemental anatomy or claim that ochre skin is established Tolkien lore. Cultural background for this example: Enormous strength and restless energy given an individual, readable temperament. These performance cues are individual art direction, not universal racial temperament. Personality subtext: She is impatient with delay but is listening for a reason worth waiting. Expression: Restrained impatience with a questioning brow and a relaxed jaw. Posture within the tight crop: Head tipped a few degrees right, chin slightly lowered, shoulders firm. Gaze: An assessing look just to the viewer’s left.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

</details>

Focused edit prompt:

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.

Remove club and raised hand; keep hair, facial structure, hide colour and rough mantle; use a steady closed-mouth expression.

For the requested individual expression/posture, use these cues in place of the source mood: Personality subtext: She is impatient with delay but is listening for a reason worth waiting. Expression: Restrained impatience with a questioning brow and a relaxed jaw. Posture within the tight crop: Head tipped a few degrees right, chin slightly lowered, shoulders firm. Gaze: An assessing look just to the viewer’s left.

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

Sources: [MUME Mountain Troll](https://mume.org/help/mountain_troll); [Tolkien Gateway: Mountain-trolls](https://tolkiengateway.net/wiki/Mountain-trolls).

## Sources and reading notes

- [MUME playable races](https://mume.org/help/races) — Official game help; fetched directly because the web reader sometimes returned only the page footer.
- [MUME Men](https://mume.org/help/man) — Official game help.
- [MUME Eriadorians](https://mume.org/help/eriadoran) — Official game help; Eriadorian and Eriadoran are aliases.
- [MUME Dúnedain](https://mume.org/help/dunadan) — Official game help.
- [MUME Rohirrim](https://mume.org/help/rohirrim) — Official game help.
- [MUME Beornings / Bears](https://mume.org/help/bears) — Official game help.
- [MUME Black Númenóreans](https://mume.org/help/black_numenoreans) — Official game help.
- [MUME Noldor](https://mume.org/help/noldor) — Official game help.
- [MUME Sindar](https://mume.org/help/sindar) — Official game help.
- [MUME Silvan](https://mume.org/help/silvan) — Official game help.
- [MUME Half-elves](https://mume.org/help/elrond) — Official game help; describes Silvan/Sindarin heritage without defining separate selectable subraces.
- [MUME Longbeards](https://mume.org/help/longbeards) — Official game help.
- [MUME Firebeards](https://mume.org/help/firebeards) — Official game help.
- [MUME Broadbeams](https://mume.org/help/broadbeams) — Official game help.
- [MUME Harfoots](https://mume.org/help/harfoot) — Official game help.
- [MUME Stoors](https://mume.org/help/stoor) — Official game help.
- [MUME Fallohides](https://mume.org/help/fallohide) — Official game help.
- [MUME Orcs](https://mume.org/help/orcs) — Official help explicitly enumerates the three playable tribes.
- [MUME Tarkhnarb](https://mume.org/help/tarkhnarb) — Official game help.
- [MUME Morruhk](https://mume.org/help/morruhk) — Official help: ritual scarification, smell and wargs; no distinctive tribal skin colour specified.
- [MUME Zaugurz](https://mume.org/help/uruk-zaugurz) — Official game help.
- [MUME Cave Troll](https://mume.org/help/cave_troll) — Official game help.
- [MUME Hill Troll](https://mume.org/help/hill_troll) — Official game help.
- [MUME Mountain Troll](https://mume.org/help/mountain_troll) — Official game help.
- [MUME IX and the additional houses/tribe](https://docs.mume.org/about/m9) — Official release overview; confirms the 2022 additions.
- [Tolkien Gateway: Harfoots](https://tolkiengateway.net/wiki/Harfoots) — Secondary reference to The Fellowship of the Ring, Prologue, Concerning Hobbits.
- [Tolkien Gateway: Stoors](https://tolkiengateway.net/wiki/Stoors) — Secondary reference to The Fellowship of the Ring, Prologue, Concerning Hobbits.
- [Tolkien Gateway: Fallohides](https://tolkiengateway.net/wiki/Fallohides) — Secondary reference to The Fellowship of the Ring, Prologue, Concerning Hobbits.
- [Tolkien Gateway: Elven characteristics](https://tolkiengateway.net/wiki/Elven_characteristics) — Secondary compilation with references to The War of the Jewels and The Nature of Middle-earth; hair tendencies and exceptions.
- [Tolkien Gateway: Nandor](https://tolkiengateway.net/wiki/Nandor) — Secondary compilation citing The Silmarillion and Unfinished Tales; forest culture and usual dark hair.
- [Tolkien Gateway: Dwarves](https://tolkiengateway.net/wiki/Dwarves) — Secondary compilation; beard discussion cites The War of the Jewels, The Later Quenta Silmarillion. Also compare The Return of the King, Appendix A, Durin’s Folk, on women’s appearance.
- [Tolkien Gateway: Durin’s Folk](https://tolkiengateway.net/wiki/Longbeards) — Secondary reference for Longbeard history.
- [Tolkien Gateway: Firebeards](https://tolkiengateway.net/wiki/Firebeards) — Secondary reference; the house name does not establish a compulsory hair colour.
- [Tolkien Gateway: Broadbeams](https://tolkiengateway.net/wiki/Broadbeams) — Secondary reference; city-to-house attribution should not be overstated.
- [Tolkien Gateway: Men of Bree](https://tolkiengateway.net/wiki/Bree-men) — Secondary reference; Bree is one useful model, not every Eriadorian.
- [Tolkien Gateway: Dúnedain](https://tolkiengateway.net/wiki/D%C3%BAnedain) — Secondary reference for stature, dark hair and Númenórean descent.
- [Tolkien Gateway: Rohirrim](https://tolkiengateway.net/wiki/Rohirrim) — Secondary reference for a predominantly fair-haired horse culture.
- [Tolkien Gateway: Beorn](https://tolkiengateway.net/wiki/Beorn) — Secondary reference to The Hobbit, Queer Lodgings; Beorn’s own build, hair and woollen tunic. His appearance is not a rule for every Beorning.
- [Tolkien Gateway: Beornings](https://tolkiengateway.net/wiki/Beornings) — Secondary reference; distinguishes the wider people from Beorn and his descendants.
- [Tolkien Gateway: Black Númenóreans](https://tolkiengateway.net/wiki/Black_N%C3%BAmen%C3%B3reans) — Secondary reference to their allegiance and descent; the name is not a skin-colour instruction.
- [Tolkien Gateway: Half-elven](https://tolkiengateway.net/wiki/Half-elven) — Secondary reference; Tolkien’s rare family lineages differ from MUME’s playable population.
- [Tolkien Gateway: Orcs](https://tolkiengateway.net/wiki/Orcs) — Secondary compilation; use only broad anatomy, not film-specific tribal designs.
- [Tolkien Gateway: Cave-trolls](https://tolkiengateway.net/wiki/Cave-trolls) — Secondary reference to The Fellowship of the Ring, The Bridge of Khazad-dûm; greenish scales.
- [Tolkien Gateway: Hill-trolls](https://tolkiengateway.net/wiki/Hill-trolls) — Secondary reference to The Return of the King, The Black Gate Opens.
- [Tolkien Gateway: Mountain-trolls](https://tolkiengateway.net/wiki/Mountain-trolls) — Secondary reference to The Return of the King, The Siege of Gondor; very little specific anatomy is established in Tolkien.

## Audit deliverables

The visual HTML report includes all 125 source images as embedded previews with exact filenames. The image-audit CSV has dimensions, alpha statistics and SHA-256 for every source. The prompt CSV has 42 complete generation prompts, recommended action, candidate asset, focused edit guidance and source URLs. The JSON preserves structured category and style data.
