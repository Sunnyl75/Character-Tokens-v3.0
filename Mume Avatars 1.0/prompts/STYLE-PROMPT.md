# Shared player-character avatar prompts

Read [AVATAR-STANDARD.md](../AVATAR-STANDARD.md) first. Use the approved Firebeard image for tight head scale and crop. Companion mobs follow their separate full-body standard.

## Master generation prompt

Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.

## Individual personality

Append the category and individual cues from [character-personality.json](character-personality.json), then the exclusions. Every male/female slot has its own subtext, expression, posture and gaze. Cultural context comes from the dossier; individual moods are proposed art direction. Use subtle differences within the same tight crop. These cues do not require regenerating existing or approved images. The assembled CSV includes all cues.

## Exclusions

No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.

## Focused edit template

Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.
