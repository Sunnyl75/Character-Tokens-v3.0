from pathlib import Path
import json,csv,html,base64,io,collections
from PIL import Image
BASE_DIR=Path(__file__).resolve().parents[1]
OUT=BASE_DIR/'research'; ROOT=BASE_DIR.parent/'Tokens'
OUT.mkdir(parents=True,exist_ok=True)
BASE='Create one original MUME character token as a square, tightly framed head-and-shoulders portrait, with a near-frontal face or modest natural turn, using the individual head angle, shoulder posture and gaze supplied below. Use the attached approved Character-Tokens-v3.0 portraits as visual style references. Render as a detailed, hand-inked, full-colour medieval fantasy comic illustration: confident near-black outer contours, finer interior ink lines, restrained hatching, sculpted shadow shapes, warm highlights, and softly blended colour within clear forms. Keep the realistic anatomy, expressive face, textured hair, worn cloth, leather and metal of the references. Use earthy browns, muted greens, russet, ochre and restrained steel tones. Make the face and silhouette clear at 32 pixels. Use the approved female Firebeard tight crop as the framing standard for every character: the face and head are large in the square, the crown is close to the top edge, the shoulders fill and crop at the lower side edges, and very little chest is visible. Keep the crown and ears readable with only a narrow transparent margin. Long beard or scalp braid ends may continue beyond the bottom crop; never shrink the face to fit their full length. Convey the individual personality subtext through the supplied subtle expression, gaze and posture. Keep this person distinct from the other portraits while retaining the same rendering and head scale. Use a small, believable emotional beat; keep the face fully readable. Give the subject practical travelling clothes of their people, suitable for a range of adventuring professions. Keep both shoulders comparably covered. Output a PNG with a genuine transparent alpha background, including gaps around the hair and shoulders.'
NEG='No scenery, backdrop, floor, frame, circular token rim, text, watermark, painted checkerboard, paper or canvas background. No photorealism, 3D render, anime, chibi, flat vector icon, heavy halftone dots or thick oil-paint impasto. No spell effects, glowing eyes, staff, visible weapon, shield, quiver, crown, religious emblem or class badge. No exaggerated glamour, sexualised clothing or modern costume. Do not make the male and female versions different professions.'
EDIT='Using the attached existing token as the subject reference and the approved set as the style reference, preserve its facial identity, age, proportions, ink treatment and colours except for the changes specified below. Change only the listed identifying features, clothing and individual expression or posture cues. Keep the established head scale and tight crop. Do not redraw it into a different illustration style. Keep the output square, head and shoulders, with real transparent alpha.'
S={
'overview':('MUME playable races','https://mume.org/help/races','Official game help; fetched directly because the web reader sometimes returned only the page footer.'),
'man':('MUME Men','https://mume.org/help/man','Official game help.'),
'eriadorian':('MUME Eriadorians','https://mume.org/help/eriadoran','Official game help; Eriadorian and Eriadoran are aliases.'),
'dunadan':('MUME Dúnedain','https://mume.org/help/dunadan','Official game help.'),
'rohirrim':('MUME Rohirrim','https://mume.org/help/rohirrim','Official game help.'),
'beorning':('MUME Beornings / Bears','https://mume.org/help/bears','Official game help.'),
'bn':('MUME Black Númenóreans','https://mume.org/help/black_numenoreans','Official game help.'),
'noldor':('MUME Noldor','https://mume.org/help/noldor','Official game help.'),
'sindar':('MUME Sindar','https://mume.org/help/sindar','Official game help.'),
'silvan':('MUME Silvan','https://mume.org/help/silvan','Official game help.'),
'halfelf':('MUME Half-elves','https://mume.org/help/elrond','Official game help; describes Silvan/Sindarin heritage without defining separate selectable subraces.'),
'longbeard':('MUME Longbeards','https://mume.org/help/longbeards','Official game help.'),
'firebeard':('MUME Firebeards','https://mume.org/help/firebeards','Official game help.'),
'broadbeam':('MUME Broadbeams','https://mume.org/help/broadbeams','Official game help.'),
'harfoot':('MUME Harfoots','https://mume.org/help/harfoot','Official game help.'),
'stoor':('MUME Stoors','https://mume.org/help/stoor','Official game help.'),
'fallohide':('MUME Fallohides','https://mume.org/help/fallohide','Official game help.'),
'orcs':('MUME Orcs','https://mume.org/help/orcs','Official help explicitly enumerates the three playable tribes.'),
'tarkhnarb':('MUME Tarkhnarb','https://mume.org/help/tarkhnarb','Official game help.'),
'morruhk':('MUME Morruhk','https://mume.org/help/morruhk','Official help: ritual scarification, smell and wargs; no distinctive tribal skin colour specified.'),
'zaugurz':('MUME Zaugurz','https://mume.org/help/uruk-zaugurz','Official game help.'),
'cave':('MUME Cave Troll','https://mume.org/help/cave_troll','Official game help.'),
'hill':('MUME Hill Troll','https://mume.org/help/hill_troll','Official game help.'),
'mountain':('MUME Mountain Troll','https://mume.org/help/mountain_troll','Official game help.'),
'm9':('MUME IX and the additional houses/tribe','https://docs.mume.org/about/m9','Official release overview; confirms the 2022 additions.'),
'lhobbit':('Tolkien Gateway: Harfoots','https://tolkiengateway.net/wiki/Harfoots','Secondary reference to The Fellowship of the Ring, Prologue, Concerning Hobbits.'),
'lstoor':('Tolkien Gateway: Stoors','https://tolkiengateway.net/wiki/Stoors','Secondary reference to The Fellowship of the Ring, Prologue, Concerning Hobbits.'),
'lfallohide':('Tolkien Gateway: Fallohides','https://tolkiengateway.net/wiki/Fallohides','Secondary reference to The Fellowship of the Ring, Prologue, Concerning Hobbits.'),
'lelves':('Tolkien Gateway: Elven characteristics','https://tolkiengateway.net/wiki/Elven_characteristics','Secondary compilation with references to The War of the Jewels and The Nature of Middle-earth; hair tendencies and exceptions.'),
'lsilvan':('Tolkien Gateway: Nandor','https://tolkiengateway.net/wiki/Nandor','Secondary compilation citing The Silmarillion and Unfinished Tales; forest culture and usual dark hair.'),
'ldwarves':('Tolkien Gateway: Dwarves','https://tolkiengateway.net/wiki/Dwarves','Secondary compilation; beard discussion cites The War of the Jewels, The Later Quenta Silmarillion. Also compare The Return of the King, Appendix A, Durin’s Folk, on women’s appearance.'),
'llongbeard':('Tolkien Gateway: Durin’s Folk','https://tolkiengateway.net/wiki/Longbeards','Secondary reference for Longbeard history.'),
'lfirebeard':('Tolkien Gateway: Firebeards','https://tolkiengateway.net/wiki/Firebeards','Secondary reference; the house name does not establish a compulsory hair colour.'),
'lbroadbeam':('Tolkien Gateway: Broadbeams','https://tolkiengateway.net/wiki/Broadbeams','Secondary reference; city-to-house attribution should not be overstated.'),
'leriadorian':('Tolkien Gateway: Men of Bree','https://tolkiengateway.net/wiki/Bree-men','Secondary reference; Bree is one useful model, not every Eriadorian.'),
'ldunadan':('Tolkien Gateway: Dúnedain','https://tolkiengateway.net/wiki/D%C3%BAnedain','Secondary reference for stature, dark hair and Númenórean descent.'),
'lrohirrim':('Tolkien Gateway: Rohirrim','https://tolkiengateway.net/wiki/Rohirrim','Secondary reference for a predominantly fair-haired horse culture.'),
'lbeorn':('Tolkien Gateway: Beorn','https://tolkiengateway.net/wiki/Beorn','Secondary reference to The Hobbit, Queer Lodgings; Beorn’s own build, hair and woollen tunic. His appearance is not a rule for every Beorning.'),
'lbeornings':('Tolkien Gateway: Beornings','https://tolkiengateway.net/wiki/Beornings','Secondary reference; distinguishes the wider people from Beorn and his descendants.'),
'lbn':('Tolkien Gateway: Black Númenóreans','https://tolkiengateway.net/wiki/Black_N%C3%BAmen%C3%B3reans','Secondary reference to their allegiance and descent; the name is not a skin-colour instruction.'),
'lhalfelf':('Tolkien Gateway: Half-elven','https://tolkiengateway.net/wiki/Half-elven','Secondary reference; Tolkien’s rare family lineages differ from MUME’s playable population.'),
'lorc':('Tolkien Gateway: Orcs','https://tolkiengateway.net/wiki/Orcs','Secondary compilation; use only broad anatomy, not film-specific tribal designs.'),
'lcave':('Tolkien Gateway: Cave-trolls','https://tolkiengateway.net/wiki/Cave-trolls','Secondary reference to The Fellowship of the Ring, The Bridge of Khazad-dûm; greenish scales.'),
'lhill':('Tolkien Gateway: Hill-trolls','https://tolkiengateway.net/wiki/Hill-trolls','Secondary reference to The Return of the King, The Black Gate Opens.'),
'lmountain':('Tolkien Gateway: Mountain-trolls','https://tolkiengateway.net/wiki/Mountain-trolls','Secondary reference to The Return of the King, The Siege of Gondor; very little specific anatomy is established in Tolkien.'),
}
D=[]
def add(key,name,family,aliases,mume,lore,design,physical,clothes,male,female,avoid,sources,M,F):
 D.append(dict(key=key,name=name,family=family,aliases=aliases,mume=mume,lore=lore,design=design,physical=physical,clothes=clothes,male=male,female=female,avoid=avoid,sources=sources,M=M,F=F))
def slot(status,file,note,edit=''):return dict(status=status,file=file,note=note,edit=edit)
add('eriadorian','Eriadorian','Human','Eriadoran; common Man',
 'The ordinary people of northwestern Middle-earth, especially Bree. Their roots are associated with the Dunlendings. Hospitality and broad practical adaptability are better visual leads than any one profession.',
 'Bree’s Men offer a useful provincial model, with generally brown hair; that does not establish one appearance for the whole region.',
 'Unshowy road clothes, a weathered face and plain closures distinguish this category from Númenórean refinement or Rohirric horse decoration. Hair and complexion may vary.',
 'an adult human of ordinary proportions, an open weathered face, chestnut-brown hair, hazel eyes and a lightly sun-weathered complexion',
 'a russet wool travelling cloak over a plain undyed linen collar and a worn brown leather vest, fastened with a simple practical clasp',
 'A man in his thirties, broad features, short untidy hair and light stubble.',
 'A woman in her thirties, sturdy features, loosely tied hair and the same practical road clothing.',
 'Do not turn the default into a knight, wizard, innkeeper caricature or crowned noble.',
 ['eriadorian','leriadorian'],
 slot('New','Human-M-Knight.png','Closest ordinary male face, but full plate makes this an adaptation source rather than a ready default.','Preserve the adult brown-haired face; replace the helmet and plate with the Eriadorian travelling outfit.'),
 slot('New','Human-F-Knight-1.png','A possible adult human face reference; plate and helmet dominate. A fresh neutral portrait will be clearer.','Preserve the adult brown-haired face; remove helmet and plate; use the Eriadorian travelling outfit.'))
add('dunadan','Dúnadan','Human','Dúnedain; Dunadan; Dunedain',
 'Descendants of Númenor established Arnor and Gondor. MUME emphasises elven friendship, leadership and tracking, without requiring one class.',
 'A tall bearing, dark hair and a long-lived, dignified human appearance are useful literary cues. Northern travellers need not look like Aragorn or a king.',
 'Restrained grey-green layers and unusually fine but worn workmanship. Use the bearing and face, rather than a bow or sword, to convey the heritage.',
 'a tall-looking adult human with a long dignified face, dark brown hair, clear grey eyes, fair weathered skin and strong but restrained features',
 'a faded charcoal-grey wool cloak over a dark green travelling tunic and a modest fitted leather collar, closed by a small plain silver clasp',
 'A man with shoulder-length hair, mature watchful features and very light stubble.',
 'A woman with practical half-tied dark hair, mature watchful features and strong shoulders.',
 'No royal crown, White Tree uniform, Aragorn likeness or mandatory ranger equipment. Facial hair is a design choice rather than a universal ancestry rule.',
 ['dunadan','ldunadan'],
 slot('New','Tarannon.png','Useful mature face and cloak reference, but helmet, quiver and mail strongly specify a combat role. No neutral Dúnadan-labelled image exists.','Keep a mature, watchful human face; remove helmet, quiver and visible mail; use grey-green travel layers.'),
 slot('New',None,'No clean female Dúnadan candidate with dark hair and neutral travel clothes.'))
add('rohirrim','Rohirrim','Human','Rohir; Eorlingas',
 'MUME explicitly describes tall, blond-haired, often blue-eyed horse people, stern but generous. Horsemanship is a cultural identity, not a requirement to depict a cavalry soldier.',
 'Tolkien’s horse culture supports travel-ready wool, leather and simple metal fastenings. Most are fair-haired, with individual exceptions.',
 'A modest horse-head clasp and wind-weathered hair can carry the cultural cue without a horse, lance or helmet.',
 'an adult human with a tall upright bearing, fair wind-weathered skin, flaxen hair, blue eyes and strong northern features',
 'a moss-green wool riding cloak over a cream linen collar and brown travel leather, with a small bronze horse-head clasp',
 'A man with tied-back flaxen hair and a short fair beard.',
 'A woman with a simple flaxen braid and the same warm riding layers.',
 'Avoid horned helmets, modern Vikings, shieldmaiden poses and full cavalry equipment as the sole cue.',
 ['rohirrim','lrohirrim'],
 slot('Reuse','Human-M-Rohirrim-Old.png','A credible older Rohir: weathered face, greying hair, mail and cloak, no raised weapon. Accepts some martial clothing; an unarmoured version is optional.'),
 slot('Reuse','Human-F-Rohirrim-2.png','Blond hair and mail/helmet suit the people, with no raised weapon. This is the stronger existing female default; unarmoured clothing would make it more neutral.'))
add('beorning','Beorning — human form','Human','Beornings; keep Bear form separate',
 'Fierce people of the northern Anduin Vale. All player-controlled Beornings in MUME can change into bears; their human portrait remains a separate need.',
 'Beorn is exceptionally strong, black-haired and bearded, in a woollen tunic. Use him as inspiration; the wider people are not all copies of him.',
 'Large human shoulders, coarse hair and substantial wool give an identity without a berserker costume. Female anatomy is an artistic extrapolation.',
 'a powerfully built adult human with very broad shoulders, thick dark brown hair, a sun-weathered face and steady brown eyes',
 'a heavy oatmeal wool tunic with a simple laced collar, a dark umber travelling mantle and a broad plain leather shoulder strap',
 'A man with a thick dark beard, heavy brows and long loosely tied hair.',
 'A woman with a broad strong face, thick hair in a practical loose braid and equally substantial shoulders.',
 'No bear ears, bear paws, halfway transformation, horned helmet or fur bikini. Do not require animal hides: wool is a strong alternative.',
 ['beorning','lbeorn','lbeornings'],
 slot('Adapt','Human-M-Barbarian.png','The broad dark-haired man is a good starting point, but exposed torso and snarling expression lean strongly toward barbarian.','Preserve dark hair and robust face; close the mouth, give a steady expression, and cover the torso and both shoulders with heavy wool and a plain mantle.'),
 slot('Adapt','Human-F-Barbarian.png','Strong face and thick red hair are usable individual choices; sleeveless red costume is not a neutral default.','Preserve the strong face and red hair if desired; cover both shoulders with the Beorning wool outfit and soften the fighting expression. Dark hair is an optional representative variant.'))
add('bn','Black Númenórean','Human / Shadow','BN; Black Numenorean',
 'MUME describes imposing height and angular human features, southern wanderers with Númenórean heritage. Their history includes mingling with other southern peoples.',
 'The name concerns history and allegiance, not a mandatory complexion. They should remain recognisably human rather than undead.',
 'Fine but travel-worn charcoal cloth and a restrained angular clasp distinguish them from ordinary road folk. A controlled expression works across professions.',
 'an imposing adult human with a long angular face, dark hair, deep-set brown eyes, a medium olive complexion and a proud controlled expression',
 'a high-collared charcoal travelling tunic, a weathered dark brown mantle and a discreet geometric bronze clasp, with modest leather reinforcement',
 'A man with swept-back dark hair, a strong jaw, natural human teeth and a living human complexion.',
 'A woman with loosely tied dark hair, a strong angular face and the same restrained travelling layers.',
 'No corpse face, Nazgûl void, glowing eyes, mandatory black skin, torch or wizard staff.',
 ['bn','lbn'],
 slot('Adapt','BN-M-Scout.png','Hood and dark layers work, but quiver and corpse-like snarl make it a weak neutral human default.','Remove quiver; restore natural living skin and human teeth; close the snarling mouth while preserving angular features and the hooded silhouette.'),
 slot('Adapt','BN-F-Scout-2.png','Excellent angular human face and earthy dark layers; quiver is the main class cue.','Remove quiver and arrows. Preserve the face, hair, hood and dark mantle.'))
add('noldor','Noldorin Elf','Elf','Noldo; Noldor; Noldorin',
 'Finwë’s people, associated with deep lore and craftsmanship. MUME’s passive magical sensitivity does not need a magical prop.',
 'Most Noldor have dark hair; golden-haired individuals, notably Finarfin’s descendants, are valid exceptions. Grey eyes are a useful choice rather than a universal rule.',
 'Fine blue-grey cloth, a discreet worked-metal clasp and crisp workmanship can distinguish them without court regalia.',
 'an adult Elf with an ageless composed face, strong elegant facial planes, grey eyes, fair skin and dark hair, with the visible pointed-ear convention of this token set',
 'a finely made slate-blue travelling cloak over a charcoal tunic, narrow restrained geometric trim and a small worked-silver clasp',
 'A man with long dark hair loosely bound back and a clean-shaven, composed face.',
 'A woman with long dark hair loosely bound back and a clean-lined, composed face.',
 'Use dark brown or black hair for these defaults, as requested. No blond hair, mage props or royal crown. Ear shape follows the artwork, not a settled Tolkien rule.',
 ['noldor','lelves'],
 slot('Adapt','Elf-M-Noldor.png','Keep this neutral male portrait, but correct the blond hair to dark brown or black. The owner has confirmed the existing hair colour was an oversight.','Change the blond hair to rich near-black or very dark brown, preserving visible warm highlights and ink detail. Preserve the face, eyes, expression, green cloak, clasp, framing and true alpha.'),
 slot('Adapt','Elf-F-Noldor.png','Keep this neutral female portrait and correct the blond hair to the same dark family as the male.','Change the blond hair to rich near-black or very dark brown, preserving visible warm highlights and ink detail. Preserve the face, eyes, expression, green cloak, clasp, framing and true alpha.'))
add('sindar','Sindarin Elf','Elf','Sinda; Sindar; Sindarin',
 'Grey Elves of Telerin descent, found from the western Havens to Thranduil’s halls. Craft and leadership features do not impose a profession.',
 'Usually dark-haired; silver hair is an exception, not what Grey Elf means. Culture overlaps with both woodland and western communities.',
 'Use softly worked grey-green fabrics and modest leaf-shaped metalwork. These palette choices are artistic organisation, not a racial uniform.',
 'an adult Elf with an ageless attentive face, dark chestnut hair, calm grey eyes, fair skin and the token set’s pointed ears',
 'a soft grey-green travelling cloak over a plain muted brown tunic, fastened with a modest silver leaf clasp',
 'A man with long dark chestnut hair tucked behind the ears and a composed clean-shaven face.',
 'A woman with long dark chestnut hair, a natural parting and an equally composed face.',
 'No mandatory silver hair, grey skin, crown, bow or silver plate armour.',
 ['sindar','lelves'],
 slot('Reuse','Elf-M.png','Neutral chestnut-haired male with green cloak and no profession-defining prop. A good direct Sindarin match.'),
 slot('Reuse','Elf-F-Sindar.png','Neutral dark-haired female with green cloak and simple travel layers. A good direct match.'))
add('silvan','Silvan Elf','Elf','Wood Elf; Silvan',
 'Wood Elves of Lórien and Mirkwood, with a strong affinity for forest movement and tracking. Archery is prominent in MUME, but a default need not carry a bow.',
 'Nandorin/Silvan traditions support a close relationship to living woods; dark hair is a reasonable representative choice.',
 'Olive and bark-brown fabric, simple leaf stitching and practical hair distinguish woodland clothing from the more finished Noldorin palette.',
 'an adult Elf with an ageless keen face, dark brown hair, hazel-grey eyes, a lightly weathered complexion and this set’s pointed ears',
 'a bark-brown travel tunic with an olive-green short mantle and hood resting behind the neck, subtle leaf stitching and a simple wooden clasp',
 'A man with practical half-tied dark hair, sharp alert features and a clean-shaven face.',
 'A woman with practical half-tied dark hair, sharp alert features and the same forest travelling clothes.',
 'No bow, quiver, face paint, antlers, leaves growing from the body or compulsory archer pose.',
 ['silvan','lsilvan'],
 slot('Adapt','Elf-M-Warrior-2.png','Dark hair and strong elven face are useful; spear and fitted armour make it a class portrait.','Remove spear and shoulder armour; replace quilted armour with bark-brown cloth and an olive mantle. Preserve the adult dark-haired face.'),
 slot('Adapt','Elf-F-Scout.png','Already an excellent woodland figure; bow, arrows and visible hand specify a scout.','Remove bow, quiver and the weapon-holding hand; retain the hooded woodland silhouette and dark-haired face.'))
add('halfelf','Half-elven','Half-Elf','Half-Elf; Half-elf; Peredhel; Peredhil',
 'MUME explicitly says playable Half-elves resemble Men more than Elves and may have Silvan or Sindarin ancestry. It does not enumerate those ancestries as separate selectable subraces.',
 'Tolkien’s Half-elven are rare family lineages; MUME deliberately broadens the playable idea. Neither film Elrond nor a single royal lineage should define every portrait.',
 'Human-weight facial proportions, restrained elven refinement and subtle ears are useful. Give these two their own identities instead of relabelling the same elven pair.',
 'an adult human-looking Half-elf with balanced natural facial proportions, subtle elven refinement, dark brown hair, grey-green eyes and small gently tapered ears partly hidden by hair',
 'a practical smoke-grey wool cloak over a muted brown travelling tunic with a modest leaf-pattern clasp and a plain linen collar',
 'A man with slightly tousled tied-back hair and a mature, thoughtful face; very light stubble is an artistic option.',
 'A woman with a practical half-braid, a mature thoughtful face and the same cloth weight and shoulder coverage.',
 'No oversized ears, extremely narrow elven face, royal diadem or separate invented Noldorin/Sindarin/Silvan selectable half-elf categories.',
 ['halfelf','lhalfelf'],
 slot('New','Elf-M.png','Can remain a provisional generic fallback; its prominent ears and fully elven face do not meet the stronger MUME human-resemblance brief.'),
 slot('New','Elf-F-Sindar.png','Can remain a provisional fallback; make a new human-looking female for a distinct Half-elven default.'))
add('longbeard','Longbeard','Dwarf','Longbeards; Durin’s Folk',
 'Durin’s people, associated with Khazad-dûm and Erebor, resilience, mining and a history of wandering.',
 'Dwarven stature and beards are important. Tolkien material describes women as closely resembling men, including beards in explicit texts. The owner now requires beautifully cared-for, elaborately braided beards on every female dwarf portrait.',
 'A particularly long well-kept beard and travel-worn blue wool are useful artistic shorthand, without requiring mining equipment.',
 'a short, stocky adult Dwarf with a broad face, deep-set brown eyes, strong shoulders and a substantial dark brown beard',
 'a travel-worn deep blue wool mantle over a brown tunic, a plain leather collar and a small geometric iron clasp',
 'A man with heavy brows, a long divided beard and practical tied-back hair.',
 'A woman of the same sturdy people with a broad face and beautifully cared-for dark brown hair and beard. Her long lustrous beard is elaborately arranged in symmetrical interwoven braids cascading over the chest, with neat smaller plaits feeding into the larger braids and a few discreet polished metal cuffs. Keep the braid structure readable at token size and gender differences subtle and natural.',
 'No pickaxe, wizard robe, oversized ceremonial crown or cartoon drinking props. The female portrait must have a full, beautifully groomed, elaborately braided beard; no beardless variant.',
 ['longbeard','llongbeard','ldwarves'],
 slot('Adapt','Dwarf-M-Mage.png','The long beard and blue cloak are promising. Hood, emblem and clean robe read as mage; no weapon needs removing.','Replace the star/sun emblem with a plain geometric clasp; add travel wear and a simple leather collar, preserving the beard and blue mantle.'),
 slot('New','Dwarf-F-Warrior.png','Useful stocky face reference, but beardless and already a better Firebeard candidate. No distinct bearded Longbeard woman exists.'))
add('firebeard','Firebeard','Dwarf','Firebeards',
 'MUME explicitly makes these Dwarves relatively slim and athletic, with a weaponsmithing tradition and a fierce temper.',
 'One of Tolkien’s seven houses, paired historically with the Broadbeams in the Blue Mountains. The name alone does not prove all their hair must be red.',
 'Copper-red hair is a convenient visual choice, and matches existing assets. A leaner dwarven shoulder line matters more than forge props.',
 'an adult Dwarf with a compact athletic build, broad dwarven face, bright brown eyes and copper-red hair; preserve dwarven weight without the exceptional breadth of a Broadbeam',
 'a russet travelling mantle over a close-woven brown wool tunic, a well-maintained leather shoulder yoke and a small dark iron clasp',
 'A man with a full copper-red beard tied in two simple sections and a firm alert expression.',
 'A woman with thick copper-red braids, a strong face and a full lustrous copper beard, beautifully maintained and elaborately woven into multiple interlaced plaits with precise clean partings and a few discreet polished copper cuffs. Keep her compact, practical and athletic, with a clear braid silhouette at token size.',
 'No compulsory red hair presented as canon, blacksmith hammer, anvil, soot covering the face or raging combat pose. The female portrait must have a full, beautifully groomed, elaborately braided beard; no beardless variant.',
 ['firebeard','lfirebeard','ldwarves'],
 slot('Adapt','Dwarf-M-Warrior.png','Red beard and compact face are a good fit. Helmet and mail can stay for an armoured variant; lighten them for a neutral traveller.','Preserve red hair, beard and face; remove helmet and replace mail/plate shoulders with a russet mantle and maintained leather.'),
 slot('Adapt','Dwarf-F-Warrior.png','Red braids and an athletic dwarven face are a strong base. A full, beautifully maintained and elaborately braided beard is a required correction.','Preserve the face, copper-red scalp braids and strong dwarven proportions. Add a full lustrous copper beard, beautifully groomed and elaborately woven into multiple interlaced plaits, with clean partings and a few discreet polished copper cuffs. Give her russet travelling cloth and light leather, retaining comparable shoulder coverage and an intelligible braid silhouette at token size.'))
add('broadbeam','Broadbeam','Dwarf','Broadbeams',
 'MUME explicitly describes exceptionally heavy-set Dwarves, great armourers with deliberate, calm bearing and well-maintained armour.',
 'One of the Blue Mountain houses paired with the Firebeards. Tolkien does not supply a complete facial template or compulsory hair colour.',
 'The broadest dwarven shoulders, deep chest, calm expression and carefully maintained small iron fittings are the distinguishing choices.',
 'an exceptionally broad, heavy-set adult Dwarf with a deep chest, very wide shoulders, a broad calm face, dark hair and steady brown eyes',
 'a heavy charcoal wool travelling coat with a maintained leather shoulder yoke, modest iron edging and a plain sturdy clasp',
 'A man with a wide dark beard, neatly ordered braids and a calm deliberate expression.',
 'A woman with the same great breadth, a calm deliberate expression and beautifully maintained dark hair and beard. Her full broad beard is elaborately arranged in a fan of symmetrical interwoven braids, smaller neat plaits joining larger ones, with a few discreet polished iron or silver cuffs. Keep its substantial volume and clean patterned silhouette visible at token size.',
 'Do not distinguish this house only by wearing full plate. No tiny waist, glamorised armour or wild berserker expression. The female portrait must have a full, beautifully groomed, elaborately braided beard; no beardless variant.',
 ['broadbeam','lbroadbeam','ldwarves'],
 slot('New','Dwarf-M-Warrior.png','Could be broadened as an adaptation, but it is the same face proposed for Firebeard. A separate broader individual avoids duplicated defaults.'),
 slot('New','Dwarf-F-Warrior-2.png','Helmet, axe and essentially the existing red-haired female identity provide little distinct Broadbeam character. Prefer a new, much broader individual.'))
add('harfoot','Harfoot','Hobbit','Harfoots',
 'MUME describes the smallest and shortest hobbits, browner skin, no beards and no footwear. Nimbleness should read through proportion, not a drawn dagger.',
 'Tolkien’s Prologue supports the same build, complexion and beardlessness. Their regular clothes need not resemble a nomadic screen adaptation.',
 'Keep clearly adult hobbit proportions: a compact round face and short neck. Slightly richer skin colour is a relative literary cue, not one exact swatch.',
 'a small adult Hobbit with compact shoulders, a round expressive mature face, warm brown skin, dark brown curls, brown eyes and no facial hair',
 'an olive travelling cloak over a rust-brown wool waistcoat and a plain cream linen collar, with a simple wooden button',
 'A man with neat short curls, a compact rounded face and a quietly alert expression.',
 'A woman with short gathered curls, a compact rounded face and the same everyday travelling layers.',
 'No beard, child proportions, compulsory ragged nomad costume, big ears copied from Elves or oversized human armour.',
 ['harfoot','lhobbit'],
 slot('Adapt','Hobbit-M-Adventurer.png','Round cheerful face reads clearly as a hobbit. Light reddish complexion, sword hilt and breastplate need changes for a representative neutral Harfoot.','Preserve adult rounded face and curl silhouette; give warm brown skin and dark brown curls; remove sword hilt and breastplate; add plain waistcoat and cloak.'),
 slot('Adapt','Hobbit-F-Cleric.png','Brown curls and relatively warm skin are useful. Remove the torch and cross-shaped pendant; keep the adult round face.','Remove torch, hand and religious pendant; use an olive mantle and plain waistcoat; retain curls and make the complexion warm brown.'))
add('stoor','Stoor','Hobbit','Stoors',
 'MUME’s heftiest hobbits, at home near marshes and rivers. The only hobbit group able to grow facial hair.',
 'Tolkien adds broader builds and larger hands and feet. Facial hair is possible, not a requirement for every individual, and a huge dwarf beard is unnecessary.',
 'A broad adult face and solid short shoulders communicate Stoor ancestry within a bust crop. Riverproof-looking wool/leather is an artistic clothing choice.',
 'a broad heavy-set adult Hobbit with a short sturdy neck, wide cheeks, brown curls, brown eyes and a weathered healthy complexion',
 'a dark teal wool travelling jacket over an undyed linen collar and a simple brown weatherproof leather shoulder cape, with plain horn buttons',
 'A man with short curls, a modest chin beard and sideburns rather than an enormous dwarven beard.',
 'A woman with a wide mature face and tied-back brown curls; facial hair is not needed as a female identifier.',
 'No Gollum anatomy, compulsory fishing rod, boat, dwarf beard or lean elven face.',
 ['stoor','lstoor'],
 slot('Adapt','Hobbit-M-Warrior-older.png','Its beard makes it a credible Stoor individual; armour, sword and pipe dominate, and the face is rather human-like.','Preserve age and beard character but reduce the beard to modest chin hair; broaden cheeks slightly; remove sword and pipe; replace plate with river-travelling wool and leather.'),
 slot('New',None,'No clearly heavy-set adult female hobbit with a broad face and neutral clothes.'))
add('fallohide','Fallohide','Hobbit','Fallohides; historical Fallohid spelling',
 'MUME’s taller, slimmer, fairer and least common hobbit group, more open to travel.',
 'Tolkien adds fairer hair and a fondness for trees and woodland; beardless. Taller is relative to other hobbits, not a human body with a young face.',
 'A narrower adult hobbit face, light curls and a softly finished green cloak give a readable contrast with Harfoot and Stoor.',
 'an adult Hobbit with a slightly longer slimmer face and narrower shoulders than other hobbits, fair skin, light sandy curls, clear hazel eyes and no beard',
 'a soft fern-green travelling cloak over a warm beige waistcoat and cream linen collar, with a simple polished wooden clasp',
 'A man with loose sandy curls, a mature curious face and gentle confidence.',
 'A woman with loose sandy curls tied behind the neck, a mature curious face and the same travel outfit.',
 'No human-sized body, child face, elven ears, glowing herb bundle or obligatory thief tools.',
 ['fallohide','lfallohide'],
 slot('Adapt','Hobbit-M-Younger-Traveller.png','Good traveller outline, but the youthful face is close to a child and the hair is brown. Use only after making him clearly adult and fairer-haired.','Keep hood and general clothing silhouette; mature facial proportions to an adult, lighten curls to sandy, and replace chainmail with a beige waistcoat.'),
 slot('Adapt','Hobbit-F-Cleric 2.png','Neutral green hood and reddish curls are promising; the sun/star pendant and elongated near-human proportions weaken a default match.','Remove the pendant; lighten curls to sandy; give a mature, gently narrower hobbit face and short neck. Preserve green cloak.'))
add('tarkhnarb','Tarkhnarb','Orc','Uruk-Tarkhnarb; Goblin-town Orc',
 'The common Goblin Gate tribe, allied with Sauron’s other forces. Tunnel life, shared equipment and herbs are stronger leads than invented tribal anatomy.',
 'Tolkien provides broad orcish forms, not a description of this MUME tribe. Do not import an Isengard film uniform as evidence.',
 'Use the set’s muted olive-green orc convention, broad brow and worn patchwork leather. No exclusive tribal pigment is established.',
 'an adult Orc with a heavy low brow, broad flattened nose, strong jaw, restrained crooked lower tusks, pointed ears, dark eyes and muted olive skin matching the existing set',
 'a soot-brown wool hood resting behind the head, a patched dark leather travelling jerkin and a plain scavenged iron clasp',
 'A male Orc with short uneven dark hair, a heavy brow and a watchful closed-mouth expression.',
 'A female Orc with tied-back uneven dark hair, equally strong orcish features and a watchful closed-mouth expression.',
 'No automatic white hand, towering film Uruk-hai physique, giant tusks, skull staff, drawn blade or sexualised female anatomy.',
 ['tarkhnarb','orcs','lorc'],
 slot('Reuse','Orc-M-Snaga.png','Neutral closed-mouth orc with subdued equipment and no weapon. A plausible generic Tarkhnarb; Snaga is not a fourth selectable tribe.'),
 slot('Reuse','Orc-F-Snaga.png','Neutral closed-mouth orc in worn leather with no weapon. A plausible counterpart and generic Tarkhnarb.'))
add('morruhk','Morruhk','Orc','Uruk-Morruhk; Morruhk-hai; repo typo Mohruuk',
 'A small western Misty Mountain tribe allied with the Tarkhnarb. MUME specifically identifies ritual scarification, keen smell and warg expertise.',
 'This tribal identity is MUME material, not a separate Tolkien-documented people. Generic orc lore does not add an authoritative scar pattern or skin colour.',
 'The useful specific cue is a restrained, repeatable scar arrangement. Proposed two short parallel cheek scars are an art convention, not an official pattern.',
 'an adult Orc with a broad sensitive nose, low brow, strong jaw, small uneven lower tusks, pointed ears and muted olive skin, with two short healed parallel ritual scars on each cheek',
 'a worn umber travelling jerkin, a close wool neck wrap, a plain leather mantle and a simple iron buckle, with practical repairs',
 'A male Orc with a short dark crest, strong nostrils and an alert closed-mouth expression.',
 'A female Orc with a short dark crest, equally strong nostrils and an alert closed-mouth expression.',
 'No warg in frame, riding weapon or invented compulsory tribal tattoo. Do not use a mohawk alone as proof of Morruhk ancestry.',
 ['morruhk','orcs','lorc'],
 slot('Adapt','Orc-M-Mohruuk.png','Already intended as Morruhk and neutral in pose. Correct the output filename to Orc-M-Morruhk.png; the old spelling is retained here only to identify the source. Make the ritual scars readable at token size.','Retain face and short dark crest; add subtle healed ritual cheek scars; keep practical leather and muted olive skin. Deliver under the corrected filename Orc-M-Morruhk.png.'),
 slot('Adapt','Orc-F-Mohruuk.png','Matching intended pair. Correct the output filename to Orc-F-Morruhk.png and make the scarification readable. No class prop needs removal.','Retain face and short dark crest; add the same restrained healed ritual cheek scars as the male; preserve comparable practical leather coverage. Deliver under the corrected filename Orc-F-Morruhk.png.'))
add('zaugurz','Zaugurz','Orc','Uruk-Zaugurz; renegade faction',
 'A hardened northern tribe, hostile to the Tarkhnarb and their allies as well as the Free People. Snow movement and resistance to cold support a distinct travel outfit.',
 'MUME-specific tribe. No Tolkien source fixes their tribal face, skin colour or jewellery. Cold origins do not imply white or blue skin.',
 'Heavy patched wool, a high collar and a rough fur-edged mantle show northern life without giving them a warrior-only identity.',
 'an adult Orc with weathered muted olive-brown skin, a heavy brow, broad nose, angular scarred cheeks, small tusks and dark eyes',
 'a thick patched charcoal wool tunic beneath a rough fur-edged brown travelling mantle, a high neck wrap and scavenged leather shoulder straps',
 'A male Orc with close-cropped uneven dark hair, a hard-set jaw and an alert controlled expression.',
 'A female Orc with practical tied-back dark hair, equally weathered strong features and an alert controlled expression.',
 'No obligatory pale skin, snow background, berserker weapon, Tarkhnarb/Sauron badge or bare-armed winter costume.',
 ['zaugurz','orcs','lorc'],
 slot('Adapt','Orc-M-Renegade.png','Bald scarred individual can suit a Zaugurz, but sword, bare arm and combat pose are poor defaults. Renegade is suggestive, not proof of tribe.','Preserve bald scarred adult orc face; remove sword and raised arm; close mouth; add thick patched wool, high collar and fur-edged travel mantle.'),
 slot('Adapt','Orc-F-Scarred.png','Weathered scarred face is a useful base, but it lacks a northern outfit and is snarling. Scars alone do not establish tribe.','Preserve face and hair; close mouth to a controlled expression; replace thin exposed layers and shoulder armour with thick wool and a fur-edged mantle.'))
add('cave','Cave Troll','Troll','Cave; Cave-troll',
 'Huge cavern-dwelling trolls with dark green scales and flat toeless feet. MUME distinguishes cave-adapted recovery and powerful bashes.',
 'The greenish scaled arm at Moria provides a useful literary basis. Feet cannot be used as a visible identity cue in head-and-shoulders artwork.',
 'Expose dark green scale texture at neck and cheek; huge shoulders and a low brow distinguish them from orcs. Armour is an option, not necessary anatomy.',
 'an enormous adult Troll with a massive low-browed head, broad blunt nose, thick dark green scaled neck and shoulders, small deep-set eyes and heavy jaws',
 'a plain thick dark leather shoulder wrap over a rough charcoal wool collar, leaving cheek and neck scales visible',
 'A male Troll with sparse coarse dark hair, a huge heavy face and an alert closed-mouth expression.',
 'A female Troll with coarse dark hair tied loosely back, an equally massive face and an alert closed-mouth expression.',
 'No miniature orc proportions, toeless feet inserted into the portrait, glowing eyes or obligatory heavy plate. Female details are artistic inference.',
 ['cave','lcave'],
 slot('Reuse','Troll-M-Cave-Armoured.png','Large bald green/scaled troll and neutral pose fit. Armour gives a martial flavour but no raised weapon; a strong existing default candidate.'),
 slot('Reuse','Troll-F-Cave-Armoured.png','Matching large green troll in worn armour and a neutral pose. Works directly; an unarmoured alternative would reduce class emphasis.'))
add('hill','Hill Troll','Troll','Hill; Hill-troll',
 'Scaled trolls of hills and moors, often hammer-wielders. For the default, the hard hide matters more than depicting the hammer.',
 'Tolkien describes large man-like, hard-scaled hill-trolls. Differences from cave forms are not a complete fixed head taxonomy.',
 'Use a blunt rugged face, hard mottled olive-grey hide and weathered coarse clothing. Exact colour and head shape are proposed visual differences.',
 'a huge adult Troll with a broad blunt face, heavy brows, small deep-set eyes, hard mottled olive-grey scales, a thick neck and very broad shoulders',
 'a weathered earth-brown hide mantle over a coarse dark wool collar, secured with a plain leather thong',
 'A male Troll with sparse coarse hair, a huge blunt nose and a guarded neutral expression.',
 'A female Troll with coarse dark hair bound back, a huge blunt nose and equally heavy hill-troll proportions.',
 'No raised hammer, leather-smooth human skin, giant orc ears as the only cue, or prettified female anatomy.',
 ['hill','lhill'],
 slot('Reuse','Troll-M-Hill-1.png','Already a rough scaled, hide-clothed hill troll, with no visible weapon. Open mouth is expressive but still usable as the existing default.'),
 slot('Adapt','Troll-F.png','A possible hill-traveller base, but the club, reaching hand, smooth warm skin and dynamic pose obscure the troll subtype.','Remove club and reaching hand; square up shoulders; close mouth; add hard mottled olive-grey scale texture to neck and cheeks; keep rough travel hide.'))
add('mountain','Mountain Troll','Troll','Mountain; Mountain-troll',
 'MUME specifically calls them the tallest and wildest trolls, with great strength and efficiency moving large obstacles and rams.',
 'Tolkien mentions mountain-trolls at Grond but gives very little anatomical description. MUME’s size distinction is usable; exact colour and hair are art choices.',
 'A higher cranium, longer neck-to-shoulder line and great upright mass suggest height in a bust. Do not simply shrink the head to fit a tall full body.',
 'an immense adult Troll with a tall heavy cranium, deeply set eyes, a rugged broad face, massive upright shoulders and weathered ochre-olive thick hide',
 'a thick ochre-brown rough hide mantle over a coarse wool collar, fixed with a simple broad leather tie',
 'A male Troll with sparse dark hair, a huge high-browed head and a controlled severe expression.',
 'A female Troll with coarse dark hair tied back, an equally huge high-browed head and a controlled severe expression.',
 'No ram, raised club, rock background, stone elemental anatomy or claim that ochre skin is established Tolkien lore.',
 ['mountain','lmountain'],
 slot('Adapt','Troll-M-Mountain.png','Already the right paired design and rough clothing; visible club creates a fighting pose.','Remove club and raised hand; keep the face, ochre-olive hide and rough mantle; use a steady closed-mouth expression.'),
 slot('Adapt','Troll-F-Mountain.png','Already a matching female mountain-troll design; club and snarl need toning down.','Remove club and raised hand; keep hair, facial structure, hide colour and rough mantle; use a steady closed-mouth expression.'))

# Individual performance cues are proposed art direction, separate from sourced lore.
PERSONALITY = json.loads((BASE_DIR/'prompts/character-personality.json').read_text())
assert set(PERSONALITY['categories']) == {d['key'] for d in D}
def individual_cues(c):
 return f"Personality subtext: {c['subtext']} Expression: {c['expression']} Posture within the tight crop: {c['posture']} Gaze: {c['gaze']}"
# Remove repeated mood instructions from older subject prose before adding individual cues.
FIXED_MOODS = [
 ('a clean-shaven, composed face', 'a clean-shaven face'),
 ('a clean-lined, composed face', 'a clean-lined face'),
 ('a composed clean-shaven face', 'a clean-shaven face'),
 ('an equally composed face', 'a clean-lined face'),
 (' and a firm alert expression', ''),
 (' and a calm deliberate expression', ''),
 ('a calm deliberate expression and ', ''),
 (' and a quietly alert expression', ''),
 (' and a watchful closed-mouth expression', ''),
 (' and an alert closed-mouth expression', ''),
 (' and an alert controlled expression', ''),
 (' and a guarded neutral expression', ''),
 (' and a controlled severe expression', ''),
]
for d in D:
 d['personality_theme'] = PERSONALITY['categories'][d['key']]['theme']
 for field in ['male','female']:
  for old,new in FIXED_MOODS: d[field] = d[field].replace(old,new)

# Prompts are fully assembled for independent use, even when a slot can be reused.
rows=[]
for d in D:
 for sex,label in [('M','male'),('F','female')]:
  desc=f"Subject: {d['name']}, {label}: {d['physical']}. {d['male' if sex=='M' else 'female']} Clothing: {d['clothes']}. Preserve the facial and body traits of this people in both sexes. Additional direction: {d['avoid']}"
  c=PERSONALITY['categories'][d['key']][sex]
  d[sex]['personality']=c
  desc+=' Cultural background for this example: '+d['personality_theme']+' These performance cues are individual art direction, not universal racial temperament. '+individual_cues(c)
  d[sex]['prompt']=BASE+'\n\n'+desc+'\n\n'+NEG
  if d[sex]['edit']: d[sex]['edit_prompt']=EDIT+'\n\n'+d[sex]['edit']+'\n\nFor the requested individual expression/posture, use these cues in place of the source mood: '+individual_cues(c)+'\n\n'+NEG
  else:d[sex]['edit_prompt']='No edit required.' if d[sex]['status']=='Reuse' else 'Generate using the complete subject prompt; use the candidate only as a face/style reference.'
  rows.append(dict(category=d['name'],family=d['family'],gender=sex,recommendation=d[sex]['status'],candidate=d[sex]['file'] or '',assessment=d[sex]['note'],personality_subtext=c['subtext'],expression=c['expression'],posture=c['posture'],gaze=c['gaze'],suggested_output=(f"Orc-{sex}-Morruhk.png" if d['key']=='morruhk' else f"{d['key']}-{sex}.png"),prompt=d[sex]['prompt'],edit_prompt=d[sex]['edit_prompt'],sources=' | '.join(S[k][1] for k in d['sources'])))
(BASE_DIR/'prompts/mume-subrace-prompts.csv').write_text('',encoding='utf-8')
with (BASE_DIR/'prompts/mume-subrace-prompts.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(rows)
audit=json.loads((OUT/'image-audit.json').read_text())
with OUT.joinpath('mume-token-image-audit.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=list(audit[0]),lineterminator="\n");w.writeheader();w.writerows(audit)
(BASE_DIR/'prompts/mume-subrace-plan.json').write_text(json.dumps(dict(date='2026-12-12',repo='Sunnyl75/Character-Tokens-v3.0',commit='ff1351e0434fff54dcfd47a67f55e25202fb5660',prompt_revision='individual-personality-1',personality_policy=PERSONALITY['variation_policy'],master_prompt=BASE,negative_prompt=NEG,edit_template=EDIT,categories=D,sources=S),ensure_ascii=False,indent=2))
print('Categories',len(D),'slots',len(rows),'recommendations',collections.Counter(r['recommendation'] for r in rows))
COUNTS=collections.Counter(r['recommendation'] for r in rows)
INTRO='''# MMapper subrace portrait plan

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

'''
STYLE_NOTES='''

### Individual personality and subtle variation

Each of the 42 player portrait prompts includes an individual personality subtext, expression, head/shoulder posture and gaze. The cultural theme draws on the category dossier; the performed emotional beat is proposed illustration direction, not a rule about every member. Male and female subjects have independent cues with comparable agency. Use small believable differences in brow, eyelids, mouth, chin angle and shoulder balance while retaining the approved head scale, crop and rendering.

The data lives in `prompts/character-personality.json`; the CSV exposes each cue in its own column. Existing reuses and the approved Firebeard are not queued for regeneration solely to match a new cue. Companion mobs retain their separate full-body standard.

### Subject and clothing policy

Append the chosen category’s male or female subject description to the master prompt, then append the exclusions. The CSV contains the assembled full prompts so nothing needs to be manually combined. The individual’s sex should change face, hair treatment and subtle anatomy without changing social status, armour coverage, confidence or apparent profession. Troll/orc sex differences are art choices where detailed descriptions are absent. All figures are adults.

A head-and-shoulders crop cannot show absolute height, barefoot hobbit feet, cave-troll feet or actual riding skill. Use shoulders, neck, face proportions and clothing, while acknowledging that closely related subraces will overlap. Do not force the distinction with a weapon or a costume stereotype.

The existing pointed elven ears are retained as this set’s visual convention. Tolkien’s exact ear shape is not settled by the passages used here. Olive-green orc skin is likewise the repository’s convention, not a tribal skin taxonomy.

**Female dwarves — confirmed requirement:** every female dwarf must have a full, beautifully cared-for, elaborately braided beard. Use lustrous healthy hair, precise clean partings, interwoven smaller and larger braids, and discreet polished braid cuffs. Longbeards can have long cascading plaits; Firebeards compact interlaced copper braids; Broadbeams a broad symmetrical fan of braids. These braid arrangements are art direction. They should look deliberately tended and culturally valued, with enough clear structure to read at token size. There is no beardless female alternative in this plan. Both current female dwarf assets (`Dwarf-F-Warrior.png` and `Dwarf-F-Warrior-2.png`) need this correction before being used as defaults.

### Focused edit template

'''
REVIEW_NOTES='''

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
'''
md=INTRO+f'**Proposed workload: {COUNTS["Reuse"]} direct reuses, {COUNTS["Adapt"]} adaptations, {COUNTS["New"]} new portraits across the 42 slots.** The two existing bear forms are additional reuses.\n\n'+'> '+BASE+'\n\nExclusions:\n\n> '+NEG+STYLE_NOTES+'> '+EDIT+'\n'+REVIEW_NOTES
md+='\n## Exact reuse and gap matrix\n\n| Category | Male | Female |\n|---|---|---|\n'
for d in D:
 def cell(s):return f"**{s['status']}** — `{s['file']}`" if s['file'] else f"**{s['status']}** — no clean candidate"
 md+=f"| {d['name']} | {cell(d['M'])} | {cell(d['F'])} |\n"
md+='\n## Research dossiers and complete prompts\n\nEach dossier separates verified MUME description, supplementary literary context and proposed illustration choices. Sources follow each dossier.\n'
for d in D:
 md+=f"\n### {d['name']}\n\nFamily: {d['family']}. Names and aliases: {d['aliases']}.\n\n**MUME evidence:** {d['mume']}\n\n**Literary context:** {d['lore']}\n\n**Proposed art direction:** {d['design']}\n\n**Avoid / qualifications:** {d['avoid']}\n\n"
 for sex,label in [('M','Male'),('F','Female')]:
  s=d[sex];md+=f"**{label} — {s['status']}**"+(f"; candidate `{s['file']}`" if s['file'] else '')+f". {s['note']}\n\n**Individual personality (art direction):** {individual_cues(s['personality'])}\n\n<details><summary>{label} full generation prompt</summary>\n\n{s['prompt']}\n\n</details>\n\n"
  if s['status']=='Adapt':md+=f"Focused edit prompt:\n\n{s['edit_prompt']}\n\n"
 md+='Sources: '+ '; '.join(f'[{S[k][0]}]({S[k][1]})' for k in d['sources'])+'.\n'
md+='\n## Sources and reading notes\n\n'
for k,(title,url,note) in S.items():md+=f'- [{title}]({url}) — {note}\n'
md+='\n## Audit deliverables\n\nThe visual HTML report includes all 125 source images as embedded previews with exact filenames. The image-audit CSV has dimensions, alpha statistics and SHA-256 for every source. The prompt CSV has 42 complete generation prompts, recommended action, candidate asset, focused edit guidance and source URLs. The JSON preserves structured category and style data.\n'
OUT.joinpath('mume-subrace-portrait-plan.md').write_text(md,encoding='utf-8')

# HTML is self-contained: embedded source previews, no external scripts or image requests.
e=html.escape
def thumb(name,size=128):
 if not name:return ''
 p=ROOT/name
 im=Image.open(p).convert('RGBA');im.thumbnail((size,size));b=io.BytesIO();im.save(b,format='PNG',optimize=True)
 return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
def pic(name,size=128):return f'<img width="{size}" height="{size}" src="{thumb(name,size)}" alt="{e(name)}" loading="lazy">' if name else '<span class="missing">New portrait</span>'
def paragraph(label,t):return f'<p><strong>{e(label)}</strong> {e(t)}</p>'
def refs(d):return '<p class="sources">Sources: '+' · '.join(f'<a href="{e(S[k][1])}">{e(S[k][0])}</a>' for k in d['sources'])+'</p>'
css='''*{box-sizing:border-box}body{margin:0;color:#292d30;background:#f5f2ec;font:16px/1.6 system-ui,-apple-system,sans-serif}main{max-width:1160px;margin:auto;padding:32px 24px 80px}header{padding:36px 0 26px;border-bottom:2px solid #384c42}h1{font-size:clamp(30px,5vw,49px);line-height:1.12;letter-spacing:-1.2px;max-width:800px}h2{font-size:27px;margin-top:44px}h3{font-size:23px;margin:8px 0}p{max-width:96ch}a{color:#275c4b}code{font-size:.87em;overflow-wrap:anywhere}table{border-collapse:collapse;width:100%;font-size:14px}td,th{padding:12px;text-align:left;border-bottom:1px solid #d5d7d1;vertical-align:top}th{background:#e5e9e1}td small{display:block}.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:28px 0}.stat{padding:15px;border:1px solid #d2d7ce;border-radius:10px;background:#fffdf8}.stat b{display:block;font-size:29px;color:#294c3d}.tag{display:inline-block;padding:2px 8px;border-radius:14px;font-size:12px;font-weight:700;background:#e1e5df}.Reuse{background:#d5e9d8;color:#254c32}.Adapt{background:#f5e3ba;color:#72531b}.New{background:#dce6f4;color:#2c4b74}.note{padding:18px 22px;border-left:4px solid #94734a;background:#eee7da}.prompt{padding:18px;background:#fffdf8;border:1px solid #d7d9d1;border-radius:8px;white-space:pre-wrap;font:14px/1.65 ui-monospace,SFMono-Regular,monospace;overflow-wrap:anywhere}.anchors,.gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:14px}.asset{padding:10px;background:#e5e5e3;border:1px solid #ccc;border-radius:8px;text-align:center;min-width:0}.asset img{object-fit:contain;max-width:100%;height:auto}.asset figcaption{font:12px/1.4 ui-monospace,monospace;overflow-wrap:anywhere}.asset figure{margin:0}.dossier{margin:22px 0;padding:24px;background:#fffdf8;border:1px solid #d4d7ce;border-radius:12px;scroll-margin-top:20px}.pair{display:grid;grid-template-columns:1fr 1fr;gap:22px}.candidate{display:flex;gap:14px;align-items:flex-start}.candidate img{background:#e5e5e3;border-radius:7px;flex-shrink:0}.sources{font-size:13px;color:#58625b}details{margin:16px 0}summary{cursor:pointer;font-weight:600}input{font:inherit;width:100%;padding:12px 16px;border:1px solid #aeb9ad;border-radius:8px;background:#fff;margin:12px 0 24px}nav{display:flex;gap:10px;flex-wrap:wrap;margin:18px 0}nav a{font-size:14px;padding:5px 11px;background:#e3e8df;border-radius:15px;text-decoration:none}.missing{display:flex;align-items:center;justify-content:center;width:128px;height:128px;background:#e0e6ed;border-radius:8px;color:#41576f;font-size:13px;text-align:center}.hidden{display:none!important}.muted{color:#687067;font-size:14px}.tablewrap{overflow:auto}@media(max-width:720px){main{padding:20px 15px}.stats{grid-template-columns:1fr 1fr}.pair{grid-template-columns:1fr}.dossier{padding:16px}.candidate{display:block}.candidate img{float:left;margin:0 12px 8px 0}}@media print{body{background:white;font-size:10pt}main{max-width:none;padding:0}input,nav,.noprint{display:none}.dossier{break-inside:avoid}.prompt{font-size:8pt}.gallery{grid-template-columns:repeat(5,1fr)}details{display:block}}'''
h='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>MMapper subrace portrait plan</title><style>'+css+'</style><main>'
h+='<header><p class="muted">MAPPER • CHARACTER TOKENS • RESEARCH & ART DIRECTION • 12 DECEMBER 2026</p><h1>A complete subrace portrait set, built from what you already have.</h1><p>21 character categories. Male and female coverage. A repeatable comic portrait style, exact reuse candidates, and a sourced prompt for every slot.</p><p class="muted">Repository: <a href="https://github.com/Sunnyl75/Character-Tokens-v3.0">Character-Tokens-v3.0</a> • main @ ff1351e0434fff54dcfd47a67f55e25202fb5660<br>Research and prompt plan; the generated Firebeard examples accompany this report.</p></header>'
h+='<div class="stats">'+''.join(f'<div class="stat"><b>{n}</b>{label}</div>' for n,label in [(125,'PNGs visually reviewed'),(42,'character portrait slots'),(COUNTS['Reuse'],'direct reuses'),(COUNTS['Adapt']+COUNTS['New'],'adaptations or new portraits')])+'</div>'
h+='<nav><a href="#coverage">Coverage</a><a href="#style">Style prompt</a><a href="#matrix">Reuse matrix</a><a href="#dossiers">Research & prompts</a><a href="#gallery">Existing images</a><a href="#sources">Sources</a></nav>'
h+='<p class="muted">Current mount filenames follow the subsequently confirmed Mount-Species-Variety rule. See MOUNT-NAMING.md and the filename migration table; baseline image content is unchanged.</p><section id="coverage"><h2>Coverage and evidence</h2><p>The 21 categories combine playable subraces with stand-alone identities that need a default. They are not 21 top-level races. The two existing bear forms are separate from the 42 human-form/other character slots.</p><div class="tablewrap"><table><tr><th>Family</th><th>Portrait categories</th><th>Slots</th></tr>'
for fam,names,n in [('Human peoples','Eriadorian, Dúnadan, Rohirrim, Beorning (human), Black Númenórean',10),('Elves','Noldorin, Sindarin, Silvan',6),('Half-elves','Half-elven',2),('Dwarves','Longbeard, Firebeard, Broadbeam',6),('Hobbits','Harfoot, Stoor, Fallohide',6),('Orcs','Tarkhnarb, Morruhk, Zaugurz',6),('Trolls','Cave, Hill, Mountain',6)]:h+=f'<tr><td>{fam}</td><td>{names}</td><td>{n}</td></tr>'
h+='</table></div><p>Official MUME help establishes playable categories and game-specific traits. Tolkien sources, consulted through a cited secondary reference, add literary appearance. Clothing palettes, individual faces and unsupported sex differences are clearly marked art direction.</p><p>Do not add Vanyar, Avari, Dunlendings, Haradrim, Easterlings, Snaga, Forest Trolls, Olog-hai, the other four dwarven houses, or separate half-elf ancestries as selectable player subraces on this evidence. MUME’s public help explicitly lists three orc tribes and three playable troll strains. Actual GMCP spellings still need checking before implementation.</p><p class="sources"><a href="https://mume.org/help/races">MUME races</a> · <a href="https://mume.org/help/orcs">Orc tribes</a> · <a href="https://mume.org/help/trolls">Troll strains</a> · <a href="https://docs.mume.org/about/m9">MUME IX additions</a></p></section>'
h+='<section id="style"><h2>The repeatable style</h2><p><strong>Detailed full-colour inked fantasy illustration with painterly interior modelling.</strong> Use confident near-black contours, finer interior marks, warm highlights, earthy colours, realistic anatomy and a strongly readable face. The prior oil paintings are the ancestry of the style; a fresh oil-painting request would drift from the current set.</p><p>All 125 source files are 256 × 256 RGBA with true transparency. No byte-identical duplicates were found. Their transparent-pixel fractions run from 21.7% to 69.7%. This verifies alpha existence, not perfect edge quality.</p><div class="anchors">'
for n in ['Elf-M.png','Elf-F-Sindar.png','Hobbit-M-Adventurer.png','Orc-M-Snaga.png','Dwarf-F-Warrior.png','Troll-M-Hill-1.png']:
 h+='<div class="asset"><figure>'+pic(n)+'<figcaption>'+e(n)+'</figcaption></figure></div>'
h+='</div><p>Attach two or three appropriate approved anchors when generating. Copy rendering and composition; take subject anatomy and clothes from the category brief. Avoid using the anime-style Newman.png as a style anchor.</p><h3>Master prompt</h3><div class="prompt">'+e(BASE)+'</div><details><summary>Exclusions for all defaults</summary><div class="prompt">'+e(NEG)+'</div></details><details><summary>Focused edit template</summary><div class="prompt">'+e(EDIT)+'</div></details><p class="note">This is a reconstructed prompt, not a recovered historical original. A written prompt alone cannot guarantee the same style across model changes. Use the approved images and keep a calibration pair. Every prompt below is fully assembled and copy-ready.</p></section>'
h+='<section><h2>Decisions that matter</h2><ul><li><strong>Noldor:</strong> correct both existing portraits to dark brown or black hair. The owner confirmed their blond hair was an oversight; these two slots now require adaptation.</li><li><strong>Morruhk:</strong> correct the output names to Orc-M-Morruhk.png and Orc-F-Morruhk.png. The old Mohruuk spelling appears only as source provenance. Readable ritual scars are the documented visual distinction; the specific proposed pattern is artistic.</li><li><strong>Female dwarves:</strong> every female portrait requires a full, beautifully cared-for, elaborately braided beard: lustrous hair, clean interwoven plaits and discreet polished cuffs. No beardless alternative. Correct both existing female dwarf assets before using them as defaults.</li><li><strong>Related peoples overlap:</strong> height, bare feet and riding cannot be established in a bust. Do not invent rigid facial taxonomies or add class weapons to force separation.</li><li><strong>Black Númenóreans:</strong> portray living humans with imposing angular features. Their name is not a skin-colour instruction.</li></ul></section>'
h+=f'<section id="matrix"><h2>Exact reuse and gap matrix</h2><p><span class="tag Reuse">Reuse {COUNTS["Reuse"]}</span> <span class="tag Adapt">Adapt {COUNTS["Adapt"]}</span> <span class="tag New">New {COUNTS["New"]}</span> across 42 slots, plus two existing bear-form reuses.</p><p><strong>Reuse:</strong> a defensible current individual, sometimes with modest armour. <strong>Adapt:</strong> a good base requiring a specific change. <strong>New:</strong> no clean distinct candidate; any listed asset is only an optional reference.</p><div class="tablewrap"><table><tr><th>Category</th><th>Male</th><th>Female</th></tr>'
for d in D:
 h+=f'<tr><td><a href="#{d["key"]}">{e(d["name"])}</a></td>'
 for sex in ['M','F']:
  s=d[sex];h+=f'<td><span class="tag {s["status"]}">{s["status"]}</span><small>{e(s["file"] or "No clean candidate")}</small></td>'
 h+='</tr>'
h+='</table></div><p><strong>First production pass:</strong> Eriadorian M/F, Dúnadan M/F, Half-elven M/F, Broadbeam M/F, Longbeard F and Stoor F. These ten fill the clearest gaps. Required corrections also include dark hair for both Noldor, canonical Morruhk output filenames, and elaborate beautifully maintained beards for all female dwarves.</p><p><strong>Bear forms:</strong> keep Bear-M.png and Bear-F.png. The female ear hoop is an optional invented identifier. Their brown fur matches the repo; Beorn himself is a black bear in Tolkien. Bear forms do not replace human-form Beorning portraits.</p></section>'
h+='<section id="dossiers"><h2>Research dossiers and copy-ready prompts</h2><p>The descriptions define an example adventurer. They do not impose a uniform on every member. Every subject is adult; female and male clothes have comparable protection and coverage. Each has an individual emotional beat and small variations in expression, gaze and shoulder posture; these cues are art direction, not universal racial temperament.</p><input id="filter" type="search" placeholder="Filter categories, filenames or traits…" aria-label="Filter research dossiers">'
for d in D:
 h+=f'<article class="dossier" id="{d["key"]}"><p class="muted">{e(d["family"])} · {e(d["aliases"])}</p><h3>{e(d["name"])}</h3>'
 for label,k in [('MUME evidence.','mume'),('Literary context.','lore'),('Proposed art direction.','design'),('Avoid / qualifications.','avoid')]:h+=paragraph(label,d[k])
 h+='<div class="pair">'
 for sex,label in [('M','Male'),('F','Female')]:
  s=d[sex];h+=f'<div><h4>{label} <span class="tag {s["status"]}">{s["status"]}</span></h4><div class="candidate">'+pic(s['file'])+'<div>'+(f'<code>{e(s["file"])}</code>' if s['file'] else '')+f'<p>{e(s["note"])}</p></div></div><p><strong>Individual personality (art direction).</strong> {e(individual_cues(s["personality"]))}</p><details><summary>{label}: complete generation prompt</summary><div class="prompt">{e(s["prompt"])}</div></details>'
  if s['status']=='Adapt':h+=f'<details><summary>{label}: focused edit prompt</summary><div class="prompt">{e(s["edit_prompt"])}</div></details>'
  h+='</div>'
 h+='</div>'+refs(d)+'</article>'
h+='</section><section><h2>Later production checks</h2><ol><li>Generate one square portrait at a time with genuine transparent output enabled; deliver a 256 × 256 RGBA copy.</li><li>Approve a calibration pair. Match head scale, crop, eye placement, ink weight, light and saturation to the existing set.</li><li>Check actual alpha, interior opacity and antialiasing, then inspect over black, white and map colours. Check readability at 256, 64 and 32 pixels.</li><li>Keep original source files. Record canonical category, sex, source references, prompt revision, model and date in a manifest.</li><li>Confirm actual GMCP values before implementing filename aliases or defaults. No matching logic has been changed here.</li></ol></section>'
h+='<section id="gallery"><h2>All existing images</h2><p>The previews below are existing repository assets, not new generations. Filenames are exact. Related anatomy and class motifs were assessed visually; all 125 file formats and alpha channels were also checked programmatically.</p><details><summary>Open the full 125-image gallery</summary><div class="gallery">'
for a in audit:
 n=a['file'];h+='<div class="asset"><figure>'+pic(n,128)+'<figcaption>'+e(n)+f'<br>{a["transparent_fraction"]:.1%} fully transparent pixels</figcaption></figure></div>'
h+='</div></details></section><section id="sources"><h2>Sources and research limits</h2><p>Consulted 12 December 2026. Official pages were read directly where the search reader returned only a footer. Tolkien Gateway is a secondary reference with citations to the books; exact clothing, repeated scar patterns and unsupported sex differences are proposed artwork. No complete official male/female facial template exists for every people. Publicly documented playable identities are the scope; unlisted or future game changes remain outside this snapshot.</p><ol>'
for key,(title,url,note) in S.items():h+=f'<li><a href="{e(url)}">{e(title)}</a> — {e(note)}</li>'
h+='</ol><p>Repository reference: <a href="https://github.com/Sunnyl75/Character-Tokens-v3.0/tree/ff1351e0434fff54dcfd47a67f55e25202fb5660/Tokens">pinned source images</a> · <a href="https://github.com/Sunnyl75/Character-Tokens-v3.0/blob/ff1351e0434fff54dcfd47a67f55e25202fb5660/README.md">README and style history</a>.</p></section></main><script>document.getElementById("filter").addEventListener("input",function(){let q=this.value.toLowerCase();document.querySelectorAll(".dossier").forEach(el=>el.classList.toggle("hidden",!el.textContent.toLowerCase().includes(q)));});</script></html>'
OUT.joinpath('mume-subrace-portrait-review.html').write_text(h,encoding='utf-8')
# Validate counts, candidate paths and full standalone prompts.
assert len(D)==21 and len(rows)==42
assert len({(r['category'],r['gender']) for r in rows})==42
for r in rows:
 if r['candidate']:assert (ROOT/r['candidate']).is_file(),r['candidate']
 assert BASE in r['prompt'] and NEG in r['prompt']
assert all(x['width']==256 and x['height']==256 and x['alpha_min']==0 for x in audit)
print('Validated',[(p.name,p.stat().st_size) for p in OUT.iterdir()])

(BASE_DIR/'prompts/STYLE-PROMPT.md').write_text(
 '# Shared player-character avatar prompts\n\n'
 'Read [AVATAR-STANDARD.md](../AVATAR-STANDARD.md) first. Use the approved Firebeard image for tight head scale and crop. Companion mobs follow their separate full-body standard.\n\n'
 '## Master generation prompt\n\n'+BASE+'\n\n'
 '## Individual personality\n\n'
 'Append the category and individual cues from [character-personality.json](character-personality.json), then the exclusions. Every male/female slot has its own subtext, expression, posture and gaze. Cultural context comes from the dossier; individual moods are proposed art direction. Use subtle differences within the same tight crop. These cues do not require regenerating existing or approved images. The assembled CSV includes all cues.\n\n'
 '## Exclusions\n\n'+NEG+'\n\n'
 '## Focused edit template\n\n'+EDIT+'\n', encoding='utf-8')
