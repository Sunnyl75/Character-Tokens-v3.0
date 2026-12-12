# MUME mount image coverage review

Reviewed 12 December 2026 against `Sunnyl75/Character-Tokens-v3.0` at `7253f19ca58233684aee8324832fc25f8367bd32`. This review adds documentation only; no existing mount image or token-selection logic was changed.

## Finding

**The donkey is the clearest missing ordinary ground-mount image.** There is also no explicitly named warhorse file, but the existing armoured trained-horse illustration can plausibly cover it. Most remaining gaps are naming/alias issues rather than reasons to generate new artwork.

If the project also covers special flying transport, **a fell beast is missing**. Great Eagle transport has a generic eagle image available as a placeholder. A dreadful-warg portrait is optional companion coverage; its ordinary riding-mount status was not established by the evidence reviewed.

## Method and limits

The audit checked every filename in the current repository and visually reviewed the 15 `Mount-*.png` images. The earlier full-image review also covered relevant Mob-prefixed animal portraits. Official MUME help and news were checked alongside community mount guides and individual creature articles. The guides document 13 ordinary/special ground-mount labels below; they are not a complete export of the live mobile database. Availability, exact player-visible names and rare variants should be confirmed in-game before implementing matching rules.

Source descriptions and art suitability are separate judgments. Naming an existing picture after a mount is a proposed visual mapping, not proof that the artist originally intended that precise mobile. Proposed aliases are documentation only and have not been copied into Tokens or wired into MMapper.

## Ground mounts and existing coverage

| MUME type | Repository image | Assessment |
|---|---|---|
| Donkey | None | **Missing dedicated artwork**. No donkey-named file or clear dedicated donkey portrait was found. A mule is only a temporary generic equid fallback. This is the clearest new drawing priority. |
| Pony | `Mount-Pony.png` | **Covered**. Existing small brown saddled pony covers the ordinary type. |
| Mountain mule | `Mount-Mule.png` | **Covered; naming alias useful**. Existing dark brown, long-eared mule is a plausible direct match. A separate mountain-mule drawing is not needed just because the filename says Mule. |
| Dales-pony | `Mount-Pony-Dale.png` | **Covered**. Existing compact sturdy pony covers the type. Dales is the game spelling; the present Dale filename could have an alias. |
| Docile horse | `Mount-Horse-Docile.png` | **Covered**. Already explicitly represented. Other Horse-1/2/3 portraits offer colour alternatives. |
| Pack horse | `Mount-Horse-Pack.png` | **Covered**. The loaded pack-horse image clearly communicates its role. |
| Trained horse | `Mount-Trained-Horse.png` | **Covered**. Explicitly named artwork exists. It wears heavy armour; the generic Horse-3 portrait is an alternative if this armoured image is assigned to warhorse. |
| Warhorse | `Mount-Trained-Horse.png` | **No explicit filename; existing art reusable**. No Warhorse-named image exists. The armoured trained-horse artwork is a strong visual candidate; generic Horse-1/2/3 can also represent a riding/warhorse. Armour alone does not prove game identity. |
| Horse of the Rohirrim | `Mount-Horse-Rohir.png` | **Covered**. Existing white horse with decorative red tack is a plausible representation; Rohir to Rohirrim is a naming/lookup refinement. |
| Brown wolf | `Mount-Wolf-Brown.png` | **Covered**. Already represented. Official game news independently confirms brown wolves can be ridden. |
| Hungry warg | `Mount-Warg-Hungry.png` | **Covered**. Already explicitly represented, with additional generic warg alternatives. |
| Slavering warg — Morruhk | `Mount-Warg-Slavering.png` | **Covered**. Already explicitly represented. The Morruhk mount/companion distinction is documented in the tribe help. |
| Black / dark steed — Black Númenórean | `Mount-Black-Steed.png` | **Covered**. Existing black armoured steed is a suitable direct visual match. Naming should distinguish this specific mount from any generic black horse. |

The ordinary roster and the small/large rider distinctions are described in the [mount guide](https://docs.mume.org/wiki/pages/Newbie_Guide_Mounts,_Riding,_and_Pets) and [Mount article](https://docs.mume.org/wiki/pages/Mount). Individual pages confirm the [docile horse](https://docs.mume.org/wiki/pages/Horse), [pack horse](https://docs.mume.org/wiki/pages/Pack_horse) and [Dales-pony](https://docs.mume.org/wiki/pages/Dales-pony). The guide also documents the donkey, while [official news](https://mume.org/news/game/2589.php) explicitly mentions ridden brown wolves. [Morruhk help](https://mume.org/help/morruhk) covers their special wargs. The [quest catalogue](https://mume.yllemo.com/doku.php?id=adventure:quests) documents the black steed.

## Special transport and other wargs

| Creature | Existing candidate | Decision |
|---|---|---|
| Great Eagle | `Mob-Eagle.png` | **Existing image usable as placeholder**. An eagle image already exists under Mob. Its white-headed bald-eagle-like design is visible; a dedicated Great Eagle design is optional, not a missing generic bird. Flight transport differs from ordinary ride/lead mounts. |
| Fell beast | None | **Missing dedicated artwork**. No fell-beast image was found. It is a real transport creature in MUME, but a separate optional scope from ordinary ground-mount coverage. |
| Dreadful warg | `Mount-Warg.png`; `Mob-Warg-Ferocious.png` | **Missing explicit variant; generic warg fallback**. Documented as a raised/possessed follower and in Morruhk call behaviour. Do not automatically list it as another confirmed riding mount. Existing warg art could serve as a generic fallback; a distinct portrait is optional companion coverage. |
| Ferocious / huge warg | `Mob-Warg-Ferocious.png`; `Mount-Warg.png` | **Generic/ferocious artwork exists**. The mobile articles describe aggressive creatures. Their existence and orc allegiance do not establish normal rideability. A missing Huge filename alone is not a required mount-image gap. |

[Official Eagle help](https://mume.org/help/call_eagle) and [fell-beast help](https://mume.org/help/beasts) establish their rescue/transport roles. They should be separated from the normal ground-mount queue. The [dreadful-warg quest](https://mume.yllemo.com/doku.php?id=adventure:quests) describes a follower created through possession; [Morruhk help](https://mume.org/help/morruhk) adds call behaviour. Neither alone proves it should be treated as an additional ordinary riding mount. The [ferocious](https://docs.mume.org/wiki/pages/Ferocious_warg) and [huge warg](https://docs.mume.org/wiki/pages/Huge_warg) articles describe hostile creatures rather than standard mount listings.

## Naming refinements

These proposed explicit filenames would improve discoverability if later matching code requires them. Preserve the existing paths or provide compatible aliases when implementing this.

- `Mount-Donkey.png` — new image.
- `Mount-Horse-Warhorse.png` — candidate: existing armoured `Mount-Trained-Horse.png`. A generic horse may cover trained-horse artwork if separate visual identities are desired.
- `Mount-Mule-Mountain.png` — alias of `Mount-Mule.png`.
- `Mount-Pony-Dales.png` — spelling alias of `Mount-Pony-Dale.png`.
- `Mount-Horse-Rohirrim.png` — clearer full descriptor for `Mount-Horse-Rohir.png`.
- `Mount-Horse-Trained.png` — optional ordering alias of `Mount-Trained-Horse.png`.
- `Mount-Horse-BlackSteed.png` — optional species/category ordering alias of `Mount-Black-Steed.png`.

The user requested race-gender-subrace naming for character portraits. Mounts have a different existing convention, `Mount-species-descriptor`; sex-specific mount copies are not required by this audit.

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

No new images, aliases or code changes were made by this review. The character crop standard is preserved; this audit does not silently recrop the existing full/partial-body mount assets.

## Existing mount contact sheet

![All 15 Mount-prefixed source images](mount-contact-sheet.jpg)

## Exact source inventory

- `Tokens/Mount-Black-Steed.png`
- `Tokens/Mount-Horse-1.png`
- `Tokens/Mount-Horse-2.png`
- `Tokens/Mount-Horse-3.png`
- `Tokens/Mount-Horse-Docile.png`
- `Tokens/Mount-Horse-Pack.png`
- `Tokens/Mount-Horse-Rohir.png`
- `Tokens/Mount-Mule.png`
- `Tokens/Mount-Pony-Dale.png`
- `Tokens/Mount-Pony.png`
- `Tokens/Mount-Trained-Horse.png`
- `Tokens/Mount-Warg-Hungry.png`
- `Tokens/Mount-Warg-Slavering.png`
- `Tokens/Mount-Warg.png`
- `Tokens/Mount-Wolf-Brown.png`

The additional existing candidates are `Tokens/Mob-Eagle.png`, `Tokens/Mob-Warg-Ferocious.png`, and `Tokens/Mob-Wolf-Black.png`. Generic black-wolf art is not evidence for a separately confirmed black-wolf mount type.

The companion [mount-coverage.csv](mount-coverage.csv) contains source links and proposed aliases for each row.
