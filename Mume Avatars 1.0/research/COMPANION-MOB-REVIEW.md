# Companion mob image review

Reviewed 12 December 2026 against `Tokens/` at commit `6a4987a677043f496f498b3324b35e1179530588`.

The Mob collection is for likely player companions: summoned familiars, purchased pets, charmed creatures, hired helpers and temporary quest followers. It is not intended to illustrate every monster in MUME. Mounts retain their own naming convention, even where a mount is also ordered in combat.

## Confirmed production scope

**Only missing mobs need new images. All mob images are full body on genuine transparent alpha**, including humanoid NPCs and named quest followers. Existing mob images remain for their current identities. Do not repurpose a full-body mobile, player portrait or mount head to stand for another mob.

Build each missing individual from its own long description, using the supplied [MumeDB mob directory](https://mumedb.org/mobs/) and recording the exact entry. Follow [MOB-IMAGE-STANDARD.md](../MOB-IMAGE-STANDARD.md). Player race/subrace avatars retain their separate head-and-shoulders crop.

[MumeDB description checks](MUMEDB-DESCRIPTION-REVIEW.md) record four exact missing-mob entries with prepared full-body prompts, plus unresolved names and similar entries that must not be substituted.

## What the evidence supports

**Mother eagle and lithe orc are the best-supported recurring choices in the logs inspected.** The great wild boar and wolf pack leaders also have direct combat-follower evidence. Other candidates below are recommendations from player guides, rather than measured popularity. There is no usage census here, and historical logs cannot establish today's frequency.

| Evidence | Observation | Source |
|---|---|---|
| Multiple logs | Mother eagles receive player orders in several separate sessions | [Marvels of MUME, 3 August 2014](https://sites.google.com/site/greyc4t/home/marvels-of-mume), [Alirn's zoo, 7 May 2015](https://sites.google.com/site/greyc4t/home/alirns-zoo), [Lowbie BN power, 11 September 2015](https://sites.google.com/site/greyc4t/home/lowbie-bn-power), [Welcome to MUME, 14 December 2015](https://sites.google.com/site/greyc4t/home/welcome-to-mume) |
| Multiple logs | Lithe orcs accompany players and obey combat orders | [Marvels of MUME](https://sites.google.com/site/greyc4t/home/marvels-of-mume), [Lithes ftw](https://sites.google.com/site/greyc4t/home/lithes-ftw) |
| Direct log | Alirn commands three wolf pack leaders and a great wild boar; the wolves have black-and-silver coats | [Alirn's zoo](https://sites.google.com/site/greyc4t/home/alirns-zoo) |
| Direct log | A hawk moves after a command addressed to the familiar | [Lowbie BN power](https://sites.google.com/site/greyc4t/home/lowbie-bn-power) |
| Player advice | Falcons are purchased for parry splitting | [Ranger guide](https://docs.mume.org/wiki/pages/Newbie_Guide_to_Ranger_Skills) |
| Official change | Ordinary grey and black wolves became charmable in July 2021 | [Game news 2626](https://mume.org/news/game/2626.php) |
| Official current evidence | Citizen mercenaries remain hireable; contracts changed in July 2026 | [Game news 2794](https://ewww.mume.org/news/game/2794.php) |

Elvenrunes' public log index and player tips were checked. Its keyword-search endpoint required authentication, limiting archive coverage. The separate public greyc4t archive supplied the direct order/follow examples above. [Tekel's 2017 account](https://mumeresource.wordpress.com/2017/11/30/tekel-fights-a-man/) only *suspects* a mother eagle was charmed, so it is corroborative context rather than proof. Crow entries marked `FAMILIAR?` in a client log are also uncertain; that annotation alone is not server confirmation.

## Image priorities

These priorities combine gameplay evidence with missing individual identities, not game strength. The [coverage CSV](companion-mob-coverage.csv) records source IDs and description status. A similar animal, player-race portrait or differently named NPC does not count as coverage for an individual.

| Priority | Candidate | Production decision |
|---|---|---|
| First | Great wild boar / bashpig | Missing: new full-body image from its own long description. The wild bull is a different animal. |
| Check identity | Mother eagle | Keep the existing eagle as-is; confirm its intended identity against the individual description before declaring mother eagle missing. |
| First | Wolf pack leader | Missing specific individual: new full-body image. Do not recolour the existing black wolf. |
| Existing | Lithe orc | Keep `Mob-Orc-Lithe.png`; no new image. |
| Next | Grizzly bear; raging bear | New individual full-body images. Player Beorning bear forms do not fill these mob slots. |
| Next | Mountain troll; huge troll | New full-body images from their individual descriptions. Player troll portraits do not fill these slots. |
| Next | Orkish shaman; animated uruk | New full-body individuals; do not adapt player portraits. |
| Next | Grim wolverine; tarantula; dark-maned lion; powerful lioness | New images once each exact description is found. Similar species or names must not be substituted. |
| Later | Young stone giant; dark wraith; dark vines; bat; wisent | New full-body images after description/identity checks. The existing shadow does not stand in for the wraith. |
| Existing | Falcon; hawk; black crow; young rat; mountain lion; ferocious warg; black wolf | Keep their existing Mob files; no replacement or regeneration. |


The extended charmie catalogue comes from the [Monster Handbook](https://mumewiki.kalka.org/mumemonsterhandbook#charmies) and the [Rare Useful Information guide](https://docs.mume.org/wiki/pages/General_guide_with_rare_useful_information#charmies). These overlap substantially and are not independent population samples.

**One material contradiction:** the older handbook lists the huge stone giant, but the Rare Useful Information guide says it is no longer charmable. Exclude that variant from the production queue pending a current check. This does not exclude the separately listed young ill-tempered stone giant, or the unrelated Lonely Giant quest follower.

Other guide-only leads include a black-scaled reptile, tawny-coated bear, goblin shaman, Tharbad mage and a woman associated with Malardil. The guide itself questions some identities. Keep these as research leads until the exact current display names and use are confirmed. It also questions whether an older thief name became mugger. Do not hard-code these uncertain names.

## Special followers

The [quest accounts](https://mumewiki.kalka.org/mumequests) document the following. Annariel is explicitly described as needing to be grouped; the other accounts establish following, not their exact GMCP representation.

| NPC | Documented role | Image decision |
|---|---|---|
| Clint the Dwarf | Temporary combat helper after beer and axe; can bash doors | Missing: new full-body individual from his description; `Mob-Dwarf-Clint.png`. |
| Lonely Giant | Follows during the bannock quest; later carries the player home | Missing: new full-body individual; `Mob-Giant-Lonely.png`. |
| Annariel Tingliwinde | Captive elf escorted home to Ithildir | Missing: new full-body individual; `Mob-Elf-Annariel-Tingliwinde.png`. |
| Harle / aloof hobbit | Escort to Tom Bombadil and Treebeard | Missing: new full-body individual; `Mob-Hobbit-Harle.png`. |
| Warrens captive hobbit | Rescued and escorted to the Stoor village | Missing: new full-body individual; descriptive filename `Mob-Hobbit-Warrens-Captive.png` pending exact name. |
| Hobbiton shopkeeper's daughter | Lost child follows home | Missing: new full-body individual; `Mob-Hobbit-Shopkeepers-Daughter.png`. |
| Sad farmer's twin children | Rescued from Nagash and taken home | Missing: new full-body designs from their descriptions; confirm collective versus separate group entries before choosing file count. |
| Citizen mercenary | Hired helper, separately confirmed by official news | Keep `Tokens/mob-Mercenary.png` for its current identity. No new image or rename in this pass. |

These named NPCs do not need invented opposite-sex counterparts. Male/female requirements remain appropriate for player subrace defaults; named followers should reflect the actual NPC. Do not infer unspecified subrace, age, clothing colour or facial features as lore.

## Familiars and existing small animals

[Official help](https://mume.org/help/call_familiar) describes a summoned small animal and remote commands, but does not enumerate every form. Hawk is directly demonstrated in a log; the guide's familiar example mentions young-rat tracks. This review does **not** certify the other small-animal tokens as an exhaustive familiar roster.

All 22 current Mob files are retained in [the inventory](mob-image-inventory.csv), including the cats, bee, dog, fox, pigeon, rabbit, snake, squirrel and toad. Existing art alone is not evidence that a species is summoned or frequently charmed. There is no basis here to commission additional small species such as owls simply because they are conventional fantasy familiars.

[Historical Willow tactics](https://mumewiki.kalka.org/mumestrategies) mention low-level snakes and butterflies as parry splitters. Snake art exists; butterfly art does not. Record butterfly as an optional historical case, not a high-priority contemporary default or a confirmed familiar.

## Art and matching instructions

Use the full-body composition and description workflow in [MOB-IMAGE-STANDARD.md](../MOB-IMAGE-STANDARD.md). Match the existing medieval-fantasy comic rendering and genuine alpha. Keep the entire figure visible, including feet, tails, wings and supported equipment, within a square canvas with a small transparent margin.

The exact mob's long description controls anatomy, colouring, clothing and individual features. Prior guesses about Clint's beard, the Lonely Giant's expression or Annariel's clothing are withdrawn as design instructions. Read their individual descriptions first and label any necessary artistic choices separately. No existing mobile or player portrait is an adaptation base for a missing mob.

Proposed filenames are asset labels, **not confirmed runtime aliases**. Preserve actual game descriptors rather than inventing coat varieties. Before implementation, capture `group` and the relevant GMCP group payload for each quest/hired follower; record name, race, NPC flag/identifier if present and whether separate twins appear. Following does not automatically establish that MMapper receives a group entry. No matching code, source PNG, or crop was changed by this review.

## Source register

| ID | Source | Evidence class |
|---|---|---|
| L1 | [Alirn's zoo](https://sites.google.com/site/greyc4t/home/alirns-zoo) | Direct gameplay log, 7 May 2015 |
| L2 | [Marvels of MUME](https://sites.google.com/site/greyc4t/home/marvels-of-mume) | Direct gameplay log, 3 August 2014 |
| L3 | [Lithes ftw](https://sites.google.com/site/greyc4t/home/lithes-ftw) | Direct gameplay log; date not established here |
| L4 | [Lowbie BN power](https://sites.google.com/site/greyc4t/home/lowbie-bn-power) | Direct gameplay log, 11 September 2015 |
| L5 | [Welcome to MUME](https://sites.google.com/site/greyc4t/home/welcome-to-mume) | Direct gameplay log, 14 December 2015 |
| G1 | [Rare Useful Information](https://docs.mume.org/wiki/pages/General_guide_with_rare_useful_information) | Community guide; mixes tests, advice and explicitly uncertain claims |
| G2 | [Monster Handbook](https://mumewiki.kalka.org/mumemonsterhandbook) | Community catalogue; historical entries can be stale |
| G3 | [Ranger guide](https://docs.mume.org/wiki/pages/Newbie_Guide_to_Ranger_Skills) | Community pet examples |
| Q1 | [Quest accounts](https://mumewiki.kalka.org/mumequests) | Community walkthroughs; no per-section observation dates |
| N1 | [News 2626](https://mume.org/news/game/2626.php) | Official, 22 July 2021 |
| N2 | [News 2794](https://ewww.mume.org/news/game/2794.php) | Official, 5 July 2026 |
| H1 | [Call familiar help](https://mume.org/help/call_familiar) | Official current help; species list absent |
| S1 | [Strategies](https://mumewiki.kalka.org/mumestrategies) | Historical tactical example |

No images were generated or copied during this research pass. The production scope was subsequently corrected to missing individuals only, with full-body framing and MumeDB long descriptions. The original conversation ZIP remains an initial snapshot; the live files and manifest carry this update.
