# MUME mob image standard

Confirmed by Lewis on 12 December 2026.

- **Full-body images on genuine transparent alpha**, including humanoid mobs and named quest followers.
- **Create images only for missing mobs.** Keep existing mob images for the mobs they already represent; do not regenerate them to change framing.
- Build each missing individual from its own **in-game long description**, using [MumeDB](https://mumedb.org/mobs/) as the supplied description source. Record the exact entry URL and identity. Distinguish its room appearance line from its fuller look/examine description where both are available.
- Existing mobile images must not be repurposed into different mobs. Player portraits and mount heads are not substitutes for a missing mob's full-body image.
- Match the existing full-colour inked medieval-fantasy comic rendering, earthy palette and readable silhouettes. Fit the complete figure inside a square canvas with a small transparent margin: head, feet, tail and any visible wings or carried objects must fit.
- Description-led anatomy, colouring, clothing, age and distinguishing features take precedence over an invented class appearance. Include equipment only when supported by that mob's description; separate necessary artistic choices from source facts.
- Each named NPC gets its own design. Do not invent an opposite-sex version or assign an unconfirmed subrace. Do not substitute one species for another or merge separately described mobs into a generic default.
- Where the description or identity is missing, retain a research task; do not treat the image prompt as ready for generation.

Player race/subrace avatars retain the tight head-and-shoulders crop in [AVATAR-STANDARD.md](AVATAR-STANDARD.md). The full-body rule here applies to companion mobs, pets, familiars and quest followers.

For each new image, record: mob name, source URL, concise description-derived visual brief, any artistic assumptions, prompt, output filename and approval status. Preserve the original RGBA output and verify its alpha before integration.
