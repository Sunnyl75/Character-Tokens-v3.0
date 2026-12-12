# MUME mount image coverage review

Reviewed 12 December 2026 against `Sunnyl75/Character-Tokens-v3.0` at `7253f19ca58233684aee8324832fc25f8367bd32`. The research began as a documentation-only audit. Subsequent owner-confirmed filename corrections are recorded in [MOUNT-NAMING.md](../MOUNT-NAMING.md); image bytes and token-selection code are unchanged.

## Finding

**The donkey is the clearest missing ordinary ground-mount image.** There is also no explicitly named warhorse file, but the existing armoured trained-horse illustration can plausibly cover it. Most remaining gaps are naming/alias issues rather than reasons to generate new artwork.

If the project also covers special flying transport, **a fell beast is missing**. Great Eagle transport has a generic eagle image available as a placeholder. A dreadful-warg portrait is optional companion coverage; its ordinary riding-mount status was not established by the evidence reviewed.

## Method and limits

The audit checked every filename in the current repository and visually reviewed the 15 `Mount-*.png` images. The earlier full-image review also covered relevant Mob-prefixed animal portraits. Official MUME help and news were checked alongside community mount guides and individual creature articles. The guides document 13 ordinary/special ground-mount labels below; they are not a complete export of the live mobile database. Availability, exact player-visible names and rare variants should be confirmed in-game before implementing matching rules.

Source descriptions and art suitability are separate judgments. Naming an existing picture after a mount is a proposed visual mapping, not proof that the artist originally intended that precise mobile. Some filename corrections have since been applied; see the migration table. Remaining artwork proposals are not implemented as token-matching aliases.

## Ground mounts and existing coverage

| MUME type | Repository image | Assessment |
|---|---|---|
| Donkey | None | **Missing dedicated artwork**. No donkey-named file or clear dedicated donkey portrait was found. A mule is only a temporary generic equid fallback. This is the clearest new drawing priority. |
| Pony | `Mount-Pony-Bay.png` | **Covered**. Existing small brown saddled pony covers the ordinary type. |
| Mountain mule | `Mount-Mule-Mountain.png` | **Covered; naming alias useful**. Existing dark brown, long-eared mule is a plausible direct match. A separate mountain-mule drawing is not needed just because the filename says Mule. |
| Dales-pony | `Mount-Pony-Dales.png` | **Covered**. Existing compact sturdy pony covers the type. Dales is the game spelling; the present Dale filename could have an alias. |
| Docile horse | `Mount-Horse-Docile.png` | **Covered**. Already explicitly represented. Other Horse-1/2/3 portraits offer colour alternatives. |
| Pack horse | `Mount-Horse-Pack.png` | **Covered**. The loaded pack-horse image clearly communicates its role. |
| Trained horse | `Mount-Horse-Trained.png` | **Covered**. Explicitly named artwork exists. It wears heavy armour; the generic Horse-3 portrait is an alternative if this armoured image is assigned to warhorse. |
| Warhorse | `Mount-Horse-Trained.png` | **No explicit filename; existing art reusable**. No Warhorse-named image exists. The armoured trained-horse artwork is a strong visual candidate; generic Horse-1/2/3 can also represent a riding/warhorse. Armour alone does not prove game identity. |
| Horse of the Rohirrim | `Mount-Horse-Rohirrim.png` | **Covered**. Existing white horse with decorative red tack is a plausible representation; Rohir to Rohirrim is a naming/lookup refinement. |
| Brown wolf | `Mount-Wolf-Brown.png` | **Covered**. Already represented. Official game news independently confirms brown wolves can be ridden. |
| Hungry warg | `Mount-Warg-Hungry.png` | **Covered**. Already explicitly represented, with additional generic warg alternatives. |
| Slavering warg — Morruhk | `Mount-Warg-Slavering.png` | **Covered**. Already explicitly represented. The Morruhk mount/companion distinction is documented in the tribe help. |
| Black / dark steed — Black Númenórean | `Mount-Steed-Black.png` | **Covered**. Existing black armoured steed is a suitable direct visual match. Naming should distinguish this specific mount from any generic black horse. |

The ordinary roster and the small/large rider distinctions are described in the [mount guide](https://docs.mume.org/wiki/pages/Newbie_Guide_Mounts,_Riding,_and_Pets) and [Mount article](https://docs.mume.org/wiki/pages/Mount). Individual pages confirm the [docile horse](https://docs.mume.org/wiki/pages/Horse), [pack horse](https://docs.mume.org/wiki/pages/Pack_horse) and [Dales-pony](https://docs.mume.org/wiki/pages/Dales-pony). The guide also documents the donkey, while [official news](https://mume.org/news/game/2589.php) explicitly mentions ridden brown wolves. [Morruhk help](https://mume.org/help/morruhk) covers their special wargs. The [quest catalogue](https://mume.yllemo.com/doku.php?id=adventure:quests) documents the black steed.

## Special transport and other wargs

| Creature | Existing candidate | Decision |
|---|---|---|
| Great Eagle | `Mob-Eagle.png` | **Existing image usable as placeholder**. An eagle image already exists under Mob. Its white-headed bald-eagle-like design is visible; a dedicated Great Eagle design is optional, not a missing generic bird. Flight transport differs from ordinary ride/lead mounts. |
| Fell beast | None | **Missing dedicated artwork**. No fell-beast image was found. It is a real transport creature in MUME, but a separate optional scope from ordinary ground-mount coverage. |
| Dreadful warg | `Mount-Warg-Brown.png`; `Mob-Warg-Ferocious.png` | **Missing explicit variant; generic warg fallback**. Documented as a raised/possessed follower and in Morruhk call behaviour. Do not automatically list it as another confirmed riding mount. Existing warg art could serve as a generic fallback; a distinct portrait is optional companion coverage. |
| Ferocious / huge warg | `Mob-Warg-Ferocious.png`; `Mount-Warg-Brown.png` | **Generic/ferocious artwork exists**. The mobile articles describe aggressive creatures. Their existence and orc allegiance do not establish normal rideability. A missing Huge filename alone is not a required mount-image gap. |

[Official Eagle help](https://mume.org/help/call_eagle) and [fell-beast help](https://mume.org/help/beasts) establish their rescue/transport roles. They should be separated from the normal ground-mount queue. The [dreadful-warg quest](https://mume.yllemo.com/doku.php?id=adventure:quests) describes a follower created through possession; [Morruhk help](https://mume.org/help/morruhk) adds call behaviour. Neither alone proves it should be treated as an additional ordinary riding mount. The [ferocious](https://docs.mume.org/wiki/pages/Ferocious_warg) and [huge warg](https://docs.mume.org/wiki/pages/Huge_warg) articles describe hostile creatures rather than standard mount listings.

## Confirmed naming and further options

Use **Mount-Species-Variety**. Use the actual MUME descriptor first; where there is no descriptor beyond species, use visible coat colour or pattern. Do not use Generic. Dales is corrected, trained-horse word order is corrected, and the black steed uses Steed-Black. The numbered otherwise-unlabelled horse variants now use Pinto, Cream and Bay.

The full applied rename table and unchanged-image hashes are in [MOUNT-NAMING.md](../MOUNT-NAMING.md) and [mount-filename-migration.csv](mount-filename-migration.csv).

The owner welcomes additional options: donkey, warhorse, Great Eagle, fell beast and optional dreadful-warg companion are recorded in [mount-artwork-options.csv](mount-artwork-options.csv). This is a queue, not completed image generation.

## Avoid false additions

- The 2020 news title mentioning warhorses and elks does **not** introduce a rideable elk. Its elk change concerns the label “elk cow”; no rideability evidence was found. [Official news, 22 May 2020](https://mume.org/news/game/2583.php).
- The same announcement removed `steed` from ordinary warhorse keywords. Keep a black-steed mapping distinct from a generic warhorse mapping.
- Another 2020 change removed `stallion` from Rohirrim horse keywords; do not rely exclusively on that legacy word. [Official news, 6 June 2020](https://mume.org/news/game/2586.php).
- Elks, deer, goats and other animals are not added as mount gaps merely because they exist as MUME creatures or are rideable in another Tolkien game.
- The riding help also mentions exceptional player riders/carriers. That does not require a new mount-species illustration. [Official riding help](https://mume.org/help/horses).

## Cheapest next steps

1. **Make a donkey.** This is the clear new ground-mount artwork priority.
2. **Review a warhorse alias/reassignment.** Reuse existing artwork rather than paying for another similar horse.
3. Keep the existing mule, ponies, ordinary horses, brown wolf, hungry/slavering wargs and black steed.
4. Add a fell beast if the token feature needs flying transports. A dedicated Great Eagle and dreadful warg are lower-priority refinements.

No new images or matching-code changes were made. The confirmed filename changes preserve the original image bytes. The character crop standard is preserved; this audit does not silently recrop the existing full/partial-body mount assets.

## Existing mount contact sheet

![All 15 Mount-prefixed source images](mount-contact-sheet.jpg)

## Exact source inventory

- `Tokens/Mount-Steed-Black.png`
- `Tokens/Mount-Horse-Pinto.png`
- `Tokens/Mount-Horse-Cream.png`
- `Tokens/Mount-Horse-Bay.png`
- `Tokens/Mount-Horse-Docile.png`
- `Tokens/Mount-Horse-Pack.png`
- `Tokens/Mount-Horse-Rohirrim.png`
- `Tokens/Mount-Mule-Mountain.png`
- `Tokens/Mount-Pony-Dales.png`
- `Tokens/Mount-Pony-Bay.png`
- `Tokens/Mount-Horse-Trained.png`
- `Tokens/Mount-Warg-Hungry.png`
- `Tokens/Mount-Warg-Slavering.png`
- `Tokens/Mount-Warg-Brown.png`
- `Tokens/Mount-Wolf-Brown.png`

The additional existing candidates are `Tokens/Mob-Eagle.png`, `Tokens/Mob-Warg-Ferocious.png`, and `Tokens/Mob-Wolf-Black.png`. Generic black-wolf art is not evidence for a separately confirmed black-wolf mount type.

The companion [mount-coverage.csv](mount-coverage.csv) contains source links and proposed aliases for each row.
