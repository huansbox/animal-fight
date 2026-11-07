# 動物卡 V2 第二批 32 張正式 Prompt

> 日期：2026-08-10
> 用途：第二批 32 張實體動物卡圖片與 `117×170mm` 完整卡面
> 輸出：3:2 橫式、黑白雷射列印
> 定案：V2.0「圖鑑平衡版」；現有首批 16 張不重印

## 分組

- A 通用擴充包 16 張：貓頭鷹、穿山甲、海豚、科摩多龍、大猩猩、北極狐、駱駝、豪豬、獨角仙、狐獴、箭毒蛙、大白鯊、犀牛、擬態章魚、無尾熊、鴕鳥
- B 大對決優先 8 張：虎鯨、河馬、座頭鯨、蘇門答臘虎、麝牛、蟒蛇、電鰻、螳螂蝦
- C 團隊任務優先 8 張：遊隼、黑斑羚、棕熊、裸鼴鼠、長臂猿、浣熊、鵜鶘、渡鴉

選卡經兒童辨識度／生態輪廓、大對決數值、團隊任務與 `artAction` 可轉譯性三方獨立審查，再由主代理裁決。選卡分類只表示本批挑選重點；實玩時可與首批 16 張及其他動物卡自由混用。

## 共用 V2.0 規格

每次產圖必須串接「共用 V2.0 規格＋該動物 Subject/action＋該動物 Avoid」。輸入的首批 V2.0 圖片只作風格參考，不得複製其物種、姿勢或構圖。

```text
Use case: scientific-educational
Asset type: final 3:2 landscape animal artwork for a children's board-game card, printed about 114 by 70 mm on a monochrome laser printer
Input images: use the supplied approved V2 animal images only as references for grayscale treatment, contour weight, sparse texture, white background, and print readability; do not copy their species, pose, props, or composition
Primary request: create one simplified natural-history field-guide illustration. Make the named special-ability action understandable to a five-year-old from the animal's silhouette and one concrete cause-and-effect cue, without text or abstract symbols.
Style/medium: anatomically believable mature natural-history illustration, not photographic and not cute cartoon. Use exactly five discrete flat grayscale values including paper white, a medium print-safe outer contour equivalent to 0.45–0.50 mm at final size, broad readable body planes, and sparse species-identifying texture covering only 8–15 percent of the animal.
Composition/framing: 3:2 landscape. Use the side, three-quarter side, three-quarter front, or other named view explicitly specified by the individual animal prompt; otherwise default to a believable three-quarter side view. Use one clear motion direction. Keep the complete animal, every limb and appendage, and the complete ability effect inside the frame. The subject group occupies 70–75 percent of the longest image dimension with at least 8 percent clear crop-safe space on every edge.
Scene/backdrop: paper-white background with at most one minimal pale-gray grounding shape. No habitat scene or decorative background.
Print construction: discrete flat grayscale regions only. No smooth gradients, continuous-tone lighting, photographic grain, dense fur or skin microtexture, stippling, crosshatching, engraving marks, halftone screens, hairline detail, or large connected solid-black masses. Reserve solid black for the outer contour, pupils, and a few structural accents. Separate overlapping limbs and appendages with light negative-space gaps.
Child clarity: show only one action and one motion direction. Keep the expression calm and alert. No victim, injury, threat toward the viewer, horror, blood, or carcass. No attack impact against a living target. When the named ability requires an open-mouth display, show only the few broad anatomically correct teeth explicitly permitted by the individual animal prompt, angled away from the viewer; otherwise keep teeth hidden. When the named ability requires contact with one child-safe object, show only the single restrained contact result explicitly specified by the individual prompt, without explosion marks, debris, or injury. Allow exactly one intact, unharmed fish only when the individual pelican prompt explicitly requires it to depict the canonical pouch-capture ability. No text, border, logo, or watermark.
```

## 個別 Prompt

## A：通用擴充包

### 1. 貓頭鷹（owl）—黑夜視線

辨識特徵：

1. 大型圓形臉盤與朝前的大眼睛
2. 一對明顯耳羽簇與短鉤嘴
3. 寬大折翼、羽毛覆腿與短尾

固定 `artAction`：站在短樹枝上，於低光環境睜大雙眼凝視前方。

```text
Subject/action: one adult great horned owl perched alone on exactly one short plain branch in a stable three-quarter side view. Keep both broad wings folded and fully readable, with the complete feathered legs, gripping talons, and short tail inside the frame. Turn the head toward one empty dark-gray oval opening contained within the otherwise paper-white background, as if the owl can clearly see through the darkness. Open both large forward-facing eyes fully and aim them at the center of that opening. Emphasize the broad round facial disks, two distinct ear tufts, short hooked bill, thick body, broad folded wings, feather-covered legs, and short barred tail. Use the single dark-gray opening only as the concrete low-light cue; keep the owl itself separated into broad print-safe gray planes and do not make the eyes glow.
Avoid: barn-owl heart-shaped face, snowy-owl round head without ear tufts, daytime landscape, forest scene, moon, stars, glowing eyes, flashlight beam, human night-vision effect, prey, victim, flying pose, spread wings, head turned backward, oversized cute eyes, extra talons, cropped ear tufts, feet or tail.
```

### 2. 穿山甲（pangolin）—鱗甲縮球

辨識特徵：

1. 從頭頂延伸到尾端的大型重疊鱗片
2. 細長尖吻與小眼睛
3. 粗長尾巴與強壯彎爪

固定 `artAction`：身體收成圓球，頭與四肢藏入重疊鱗片，不畫滾動路徑。

```text
Subject/action: one adult pangolin alone, captured at the end of one defensive curling action as a tight compact ball. Tuck the small pointed head and exactly four limbs completely beneath the overlapping scales while the thick muscular tail wraps once around the outside to close the remaining opening. Preserve a believable pangolin body axis inside the ball and make the scale direction flow continuously from the head region across the back to the tail. Show twenty to thirty broad representative leaf-shaped scales with clear overlap and print-safe pale gaps, using sparse internal texture only. The completed closed ball is the concrete protection cue; place it on one minimal pale-gray grounding oval without motion marks.
Avoid: armadillo rectangular armor bands, hedgehog quills, pinecone symmetry, rolling path, speed lines, open hollow center, visible exposed belly, head or feet sticking out, duplicated tail, spiral shell, perfect mechanical sphere, dense hundreds of scales, predator, threat, impact, cropped outer scales or tail tip.
```

### 3. 海豚（dolphin）—超音定位

辨識特徵：

1. 圓隆額部與細長嘴喙
2. 流線紡錘形身體與中央背鰭
3. 水平尾鰭與一對胸鰭

固定 `artAction`：額部對準一個簡單岩洞入口，保持專注搜尋姿態，不畫聲波符號。

```text
Subject/action: one adult common bottlenose dolphin swimming alone in a calm horizontal three-quarter side view. Aim the rounded melon and long closed beak directly toward exactly one simple dark-gray round opening in a small pale-gray rock shape, leaving a clear gap between the dolphin and the opening. Curve the body only slightly as it makes one controlled approach, with both pectoral flippers, the central dorsal fin, and the complete horizontal tail flukes clearly separated and inside the crop-safe area. Emphasize the rounded forehead, distinct beak, smooth streamlined body, small calm eye, falcate dorsal fin, paired pectoral flippers, and horizontal tail flukes. The precise forehead-to-hidden-opening alignment is the concrete locating cue; add only three large bubbles behind the tail and no visualized sound.
Avoid: sonar rings, sound waves, radar symbols, glowing forehead, submarine interface, fish, prey, target marker, bottlenose smile, open mouth, exposed teeth, vertical fish tail, shark gills, extra fins, full reef scene, leaping above water, cropped beak, flippers, dorsal fin or tail flukes.
```

### 4. 科摩多龍（komodo）—毒液猛咬

辨識特徵：

1. 寬扁頭部、粗頸與強壯低伏身體
2. 粗糙顆粒狀鱗皮與四隻外張有爪腳
3. 粗長漸細尾巴與鋸齒狀牙齒

固定 `artAction`：低伏前身，張嘴露出鋸齒狀牙齒，頭部朝空白方向咬合；不畫毒液或對象。

```text
Subject/action: one adult Komodo dragon alone in a low stable three-quarter side stance, making one controlled bite toward empty space. Plant all four strong outward-angled legs on the ground with clear negative-space gaps, lower the shoulders, and move the broad head forward while the jaws are partly open at the instant just before closing. Show only two short representative rows of small serrated teeth, readable as anatomical structure rather than a horror display; keep the tongue inside the mouth. Emphasize the broad flattened head, thick neck, heavy low body, rough granular scale groups limited to the head and shoulder region, powerful clawed feet, and one complete thick tapering tail balancing the body. Use the forward head-and-jaw motion as the only action cue; do not visualize venom.
Avoid: crocodile snout, dinosaur posture, upright legs, snake fangs, hypodermic fangs, dripping venom, poison cloud, acid, forked tongue outside the mouth, prey, victim, bitten object, blood, injury, attack toward the viewer, huge open jaws, dense scale microtexture, extra legs, duplicated or cropped tail.
```

### 5. 大猩猩（gorilla）—攀爬高手

辨識特徵：

1. 寬大胸肩與特別粗長的手臂
2. 深色裸露臉部與明顯眉脊
3. 短腿、大手與可抓握腳掌

固定 `artAction`：四肢抓住一段粗樹幹向上攀爬，頭部抬起看向上方。

```text
Subject/action: one adult western lowland gorilla climbing upward alone on exactly one short thick tree-trunk segment running from lower left to upper right at a shallow diagonal, with both cut ends fully visible inside the frame. Keep the torso in a believable close-to-trunk position: one long arm reaches to a higher grip, the other hand holds below, one foot presses against the trunk, and the other leg lifts toward the next foothold. Preserve clear pale gaps between every hand, foot, limb, and trunk so all four limbs remain readable. Keep every fingertip, toe, and contact point at least 8 percent away from every image edge. Raise the calm closed-mouth head toward the open climbing direction. Emphasize the broad shoulders and chest, long powerful arms, shorter bowed legs, large hands, grasping feet, heavy brow ridge, small ears, and a subtle adult male sagittal crest without exaggeration. One small loose bark chip below the lower hand is the concrete upward-movement cue.
Avoid: orangutan long shaggy hair, chimpanzee slender build, human rock climber pose, vines, full tree canopy, forest scene, chest beating, upright walking, aggressive roar, bared teeth, opponent, extra limbs or digits, fused hands, detached feet, cropped head, hands or feet.
```

### 6. 北極狐（arctic_fox）—雪地隱身

辨識特徵：

1. 冬季厚密白毛與緊湊圓潤身形
2. 短吻、小圓耳與毛茸茸腳掌
3. 特別蓬鬆的長尾巴

固定 `artAction`：壓低身體走過雪地，白色毛皮融入積雪，只保留完整可讀輪廓。

```text
Subject/action: one adult Arctic fox in full winter coat moving alone in a low cautious walk across exactly one broad pale-gray snow patch. Keep all four short legs and the complete very bushy tail visible, with the near paws slightly sinking into three simple shallow footprints. Build most of the coat from paper-white and the lightest gray so the body visually blends into the snow patch, while retaining one continuous medium print-safe outer contour and a few separated medium-gray planes at the face, legs, and tail base for anatomical readability. Emphasize the compact rounded body, short muzzle, very small rounded ears, thick cheek fur, fur-covered paws, and long full tail held low. The matching light body and snow values, plus the shallow footprints, are the concrete camouflage cue.
Avoid: red-fox long muzzle or large pointed ears, summer brown coat, featureless missing body, broken or fading contour, transparent animal, invisibility sparkles, target, prey, pounce, attack, blizzard, mountains, full snow landscape, dense fur strands, extra legs, duplicated or cropped tail.
```

### 7. 駱駝（camel）—沙漠耐力

辨識特徵：

1. 單一高背峰的單峰駱駝輪廓
2. 長彎頸、小耳與分裂上唇
3. 長腿、膝部胼胝與寬大肉墊腳掌

固定 `artAction`：單峰駱駝頂著風穩定向前行走，姿態平靜、不畫缺水痛苦。

```text
Subject/action: one adult dromedary camel walking alone steadily from left to right in a broad three-quarter side view. Advance the front and hind leg on the same visible side together in a clear pacing gait while the opposite-side pair supports the body, with all four long legs and broad two-toed padded feet clearly separated. Angle the long curved neck slightly into the travel direction and keep the calm closed mouth and nostrils relaxed. Emphasize exactly one tall hump, a narrow head, small rounded ears, split upper lip, long eyelashes as only a few bold strokes, chest and knee callosities, long legs, broad padded feet, and a short tufted tail. Add exactly one low pale-gray sand ribbon bending backward around the feet as the concrete cue that the camel continues through dry wind.
Avoid: Bactrian two humps, diagonal horse-like trot, horse hooves, saddle, reins, rider, cargo, oasis, cactus, pyramids, sun disk, full desert scene, collapsed or starving pose, protruding ribs, panting mouth, sandstorm obscuring the body, dense hair, extra legs, cropped hump, feet or tail.
```

### 8. 豪豬（porcupine）—刺針反擊

辨識特徵：

1. 背部與尾部覆蓋長而粗的黑白刺針
2. 小頭、鈍吻與短腿
3. 刺針豎起時形成向後展開的扇形輪廓

固定 `artAction`：四腳站穩並把背部刺針整片豎起，頭部微收，不畫葉片或射出的刺針。

```text
Subject/action: one adult Old World porcupine alone in a stable defensive three-quarter side stance. Plant exactly four short sturdy legs on the ground, tuck the small blunt head slightly inward, and raise the back and tail quills together into one broad but low rear-facing fan. Use twenty to twenty-four thick, tapered, clearly separated representative long quills, each with two or three broad alternating gray bands and a print-safe base; simplify the shorter body quills into only eight to twelve broad separated gray shapes. Scale the complete animal-and-quill group to no more than 55 percent of the image width and keep every quill tip at least 12 percent away from every edge. Emphasize the small head, blunt muzzle, tiny rounded ears, heavy body, short legs, long crest quills, and shorter tail quills. The single raised quill fan is the complete concrete warning cue; show no secondary object.
Avoid: hedgehog compact ball, echidna shape, pangolin scales, leaf, shooting or detached quills, arrows, needles flying through air, opponent, victim, wound, blood, attack, snarling, huge head, thousands of hairline spines, extra legs, duplicated tail, cropped quill tips or feet.
```

### 9. 獨角仙（rhino_beetle）—鋼角猛頂

辨識特徵：

1. 雄蟲頭部向前上方彎曲的大角
2. 前胸背板上的短小對角
3. 橢圓厚實翅鞘與六隻有鉤節足

固定 `artAction`：六腳撐地，大角由下往上頂起一個小木塊，木塊完全離地、不畫對手。

```text
Subject/action: one adult male Japanese rhinoceros beetle alone in a low near-side view, using its horn in one upward levering motion. Show exactly six fully visible, individually traceable segmented legs, with three near-side legs and three far-side legs offset slightly upward behind them; attach all six to the thorax and keep all six hooked feet unobstructed. Balance exactly one small plain wooden block on the upward-curving head horn, completely off the ground, and preserve one bold paper-white gap between the whole block and its pale-gray ground shadow. Keep the horn, exact horn-to-block contact point, all six legs, and the complete block unobstructed. Keep the block harmless, intact, smaller than one quarter of the beetle, and visually secondary. Emphasize the long forked head horn, one much shorter forked thoracic horn above it, small head beneath the horns, smooth rounded pronotum, thick oval closed wing covers, jointed legs, and hooked feet. Use broad clean exoskeleton planes with only sparse joint accents.
Avoid: leaf, stag-beetle mandibles, single unicorn horn, mammal rhinoceros, open wings, flying pose, opponent beetle, flipped animal, combat, injury, horn piercing the block, extra horns, more or fewer than six legs, hidden far-side legs, legs attached to wing covers, glossy gradient highlight, dense shell texture, cropped horn, antennae or feet.
```

### 10. 狐獴（meerkat）—團隊哨兵

辨識特徵：

1. 細長直立身體與短尖吻
2. 眼周深色斑與小圓耳
3. 長而漸細的尾巴

固定 `artAction`：一隻狐獴直立放哨並張口示警，兩隻同伴轉身往洞口移動。

```text
Subject/action: exactly three adult meerkats forming one compact group. Place one sentinel in the foreground standing upright on both hind legs with the long tail touching the ground as a third balance point, forepaws held loosely at the chest, head raised, and mouth only slightly open in one alert call. Behind it, show exactly two smaller companions in horizontal four-legged poses turning together toward one simple round burrow opening contained within the minimal pale-gray ground shape. Keep every visible limb and all three complete tails separated and inside the crop-safe area. Emphasize the slender bodies, pointed muzzles, small rounded ears, dark eye patches, sparse back bands, digging claws, and long tapered tails. The sentinel's call posture and the companions' shared turn toward safety make the warning cause and effect concrete.
Avoid: prairie dogs, mongoose with bushy tails, large colony, more or fewer than three meerkats, human military salute, binoculars, weapons, alarm symbols, speech marks, predator, visible threat, panic faces, screaming mouth, full desert scene, extra limbs, merged bodies, duplicated or cropped tails.
```

### 11. 箭毒蛙（poison_dart_frog）—劇毒觸膚

辨識特徵：

1. 小型緊湊身體與相對醒目的大眼睛
2. 光滑皮膚上的高對比幾何警戒斑紋
3. 四肢末端明顯的圓形趾墊

固定 `artAction`：蹲伏並抬起一隻前腳，展示皮膚警戒斑紋與完整趾墊，不畫毒液。

```text
Subject/action: one adult poison dart frog alone in a stable three-quarter side crouch on exactly one plain broad leaf. Keep three feet gripping the leaf while one forefoot lifts slightly outward in a calm warning display, with every limb and all toe pads fully visible. Emphasize the compact body, smooth back, large lateral eyes, short rounded snout, slender limbs, and rounded adhesive pads at the ends of the fingers and toes. Build the skin warning pattern from eight to twelve large irregular dark-gray islands separated by broad paper-white channels, bold enough to survive monochrome reduction. The exposed patterned skin and lifted foot are the only defense cue; communicate toxicity through natural warning pattern, never through a visible substance.
Avoid: ordinary tree frog without warning pattern, cane-toad warts, swollen toad body, poison droplets, slime, vapor, skull symbol, glowing skin, syringe, victim, touched object, attack, open mouth, tongue strike, extra limbs or toes, dense tiny spots, photoreal wet shine, full jungle scene, cropped feet or toe pads.
```

### 12. 大白鯊（great_white_shark）—鋸齒猛咬

辨識特徵：

1. 粗壯流線身體與圓錐形吻部
2. 高大的三角背鰭與月牙形尾鰭
3. 寬口內多排三角鋸齒狀牙齒

固定 `artAction`：側身高速游近，張口朝空白方向做一次快速咬合，不畫獵物。

```text
Subject/action: one adult great white shark swimming alone rapidly across the frame in a believable three-quarter side view. Curve the thick streamlined body very slightly into one forward surge, keep both pectoral fins, the tall triangular dorsal fin, and the complete crescent tail clearly separated, and angle the head toward empty water rather than the viewer. Show the jaws partway open at the instant just before one quick closure, with only two or three bold representative rows of triangular serrated teeth; simplify the mouth interior into broad gray planes and avoid a black cavern. Emphasize the conical snout, small dark eye, five gill slits, heavy torpedo-shaped body, tall dorsal fin, broad pectoral fins, narrow tail base, and crescent tail. Add exactly one pale-gray water sweep behind the tail as the concrete speed cue.
Avoid: prey, victim, bitten object, blood, injury, attack toward the viewer, frontal mouth tunnel, exaggerated giant jaws, loose teeth, smiling shark, exposed gums, whale-shark spots, hammerhead shape, dolphin beak, extra fins, vertical tail flukes, dense water texture, cropped snout, fins or tail.
```

### 13. 犀牛（rhinoceros）—鋼鐵衝撞

辨識特徵：

1. 鼻端一大一小兩根角
2. 厚實桶狀身體與明顯皮膚皺褶
3. 短粗腿、三趾腳與小耳

固定 `artAction`：低頭讓較長的前角指向前方，四腳推進並掀起一小片塵土，不畫撞擊對象。

```text
Subject/action: one adult white rhinoceros charging alone from left to right in a low powerful three-quarter side view. Lower the broad head so the longer front horn points into open space, plant one forefoot firmly while the opposite foreleg reaches forward, and drive the heavy body ahead with both hind legs clearly separated. Keep all four feet at or near the ground rather than making the rhinoceros leap. Emphasize two nasal horns with the front horn clearly longer, a broad square upper lip, small high-set eyes, rounded ears, thick neck, massive barrel body, shoulder fold, sparse broad skin folds, short tail, and three-toed feet. Add one compact pale-gray sweep of dust behind the rear feet as the concrete charge cue.
Avoid: Indian-rhinoceros armor plates, single horn, triceratops frill, opponent, vehicle, wall, tree, collision, flying object, blood, attack toward the viewer, open mouth, exposed teeth, oversized horn, galloping horse legs, dense cracked-skin texture, extra legs, cropped horns, feet or tail.
```

### 14. 擬態章魚（mimic_octopus）—千面擬態

辨識特徵：

1. 細長柔軟的八隻腕足
2. 腕足上清楚的交替深淺帶紋
3. 小型橢圓外套膜與突出眼睛

固定 `artAction`：擬態章魚把八隻腕足收攏成扁長、前寬後尖的共同輪廓，貼近海床水平滑行，呈現一次比目魚式擬態。

```text
Subject/action: one anatomically believable adult mimic octopus (Thaumoctopus mimicus) alone on one minimal pale-gray seabed oval, shown in one documented flatfish-like swimming display within a 3:2 landscape frame. Keep one clearly recognizable small central oval mantle and both prominent eyes visible at the front. Show exactly eight complete individually traceable arms emerging separately around the mantle and sweeping rearward in one shared direction to create one broad flatfish-like fan. Preserve a bold paper-white gap from each arm base to each complete pointed tip, so all eight arms and all eight tips can be counted at card size; do not merge any arms into a fin, skirt, or solid body edge. Grade the arm lengths into one coherent leaf-shaped outline with a tapered rear end, curve the arm fan in one shallow horizontal undulation, and show six to ten broad alternating gray bands across the separated arms. The single flattened outline and one horizontal undulation are the only mimicry cues; do not depict a second animal.
Avoid: three simultaneous unrelated arm-shape groups, an actual second flatfish or other animal, split-screen transformation, multiple octopuses, extra heads, more or fewer than eight arms, merged uncountable arm mass, detached arms, victim, prey, attack, ink cloud, color rainbow, camouflage background, dense suckers or stripes, cropped mantle, eyes or arm tips.
```

### 15. 無尾熊（koala）—鐵爪掛樹

辨識特徵：

1. 大型圓耳與蓬鬆耳緣
2. 寬大的深色橢圓鼻
3. 粗壯抱握四肢與對生抓握趾

固定 `artAction`：用四肢牢牢環抱一段斜向樹幹，身體靜止懸掛、不畫拉扯對手。

```text
Subject/action: one adult koala clinging alone and motionless to exactly one short thick eucalyptus trunk segment running from lower left to upper right at a shallow diagonal within a 3:2 landscape frame. Align the koala's body with the diagonal trunk and wrap both forelimbs and both hind limbs around it at four clearly separated contact points. Keep the complete ears, body, every paw, every claw, and the complete visible trunk segment inside the crop-safe margin, with the animal held fully off the ground. Turn the calm closed-mouth head slightly outward while keeping the chest close to the trunk. Emphasize the large round ears with broad edge tufts, wide dark oval nose, small eyes, stocky woolly body, strong forearms, two-thumb-like opposing digits on each forefoot, and the divided gripping toes of the hind feet simplified into print-safe groups. One small loosened bark edge trapped beneath a foreclaw is the concrete grip cue.
Avoid: bear cub proportions, visible long tail, sloth upside-down pose, gorilla climbing upward, swinging, sleeping face, eucalyptus canopy, leaves as food, full forest scene, human hug, smiling cartoon face, opponent pulling the animal, extra limbs or digits, fused claws, cropped ears, paws or trunk contact points.
```

### 16. 鴕鳥（ostrich）—鐵腿飛踢

辨識特徵：

1. 極長裸露頸部與小型頭部
2. 大型圓潤羽毛身體與短翅
3. 粗壯長腿及每腳兩趾

固定 `artAction`：一腳支撐、另一隻強壯長腿向前踢出，翅膀微張保持平衡。

```text
Subject/action: one adult ostrich alone in a controlled forward-kick demonstration across the landscape frame. Balance the large feathered body over one strong supporting leg with its complete two-toed foot planted firmly, while the other long muscular leg extends forward and slightly upward in one clear kick toward empty space. Hold the long neck diagonally forward above the kick direction, keep the small head calm and the beak closed, and spread both short wings only slightly for balance. Emphasize the very long bare neck, small flat head, large round feathered torso, short broad wings, powerful bare thighs and shins, exactly two toes on each foot with the larger inner toe prominent, and a short feathered tail. Add one small pale-gray dust mark at the supporting foot as the concrete force cue.
Avoid: emu three-toed feet, cassowary casque, opponent, impact target, attack toward the viewer, blood, flying enemy, both feet airborne, human martial-arts posture, knee bending backward, extra legs or toes, enormous wings, flying pose, open beak, exposed teeth, dense feather strands, cropped head, neck, wings or feet.
```

## B：大對決優先

### 1. 虎鯨（orca）— 尾浪拍擊

辨識特徵：

1. 高而直立的三角形背鰭
2. 眼睛後上方的淡色眼斑，以及背鰭後方的鞍斑
3. 粗壯流線身體、寬大胸鰭與水平尾鰭

固定 `artAction`：虎鯨貼近水面水平游動，抬起寬大尾鰭向下拍出一道單一弧形水浪。

```text
Subject/action: one anatomically believable adult orca alone in a complete full-body three-quarter side view within a 3:2 landscape frame. Show a robust streamlined body, one tall triangular dorsal fin, broad paddle-shaped pectoral flippers, wide horizontal tail flukes, one clean pale eye patch behind and above the eye, and one restrained saddle patch behind the dorsal fin. The orca swims horizontally just below one minimal water-surface band while lifting its complete tail flukes and striking the surface once. From the exact tail contact point, one broad continuous curved wave travels sideways with only three to five large separated droplets. Keep the mouth closed, the eye calm and alert, every fin and the entire tail visible, and the wave clearly subordinate to the animal.
Avoid: cropped body or tail, vertical breaching pose, generic dolphin proportions, curved dolphin dorsal fin, missing eye patch, decorative ocean scenery, multiple waves, dense spray, foam texture, speed lines, impact bursts, abstract wave symbols, prey, seals, fish, boats, people, a second animal, open mouth, exposed teeth, aggressive expression, injury, text, numbers, icons, border, logo, or watermark.
```

### 2. 河馬（hippopotamus）— 巨口威嚇

辨識特徵：

1. 巨大方厚頭部，眼、耳與鼻孔集中在頭頂
2. 桶狀身體、短粗四肢與極短尾巴
3. 巨大下顎與少數明顯的長犬齒

固定 `artAction`：成年河馬四腳站穩，將巨大頭部轉向側前方並大幅張嘴做一次警告展示。

```text
Subject/action: one anatomically believable adult hippopotamus alone in a complete full-body three-quarter side view within a 3:2 landscape frame. Show an enormous blocky head, small ears, eyes and nostrils set high on the skull, a barrel-shaped body, four short thick legs with all feet visible, and a very short tail. The hippo stands firmly with its body side-on, turns its head slightly toward the empty forward side, and opens its massive lower jaw in one controlled warning display. Show only the four major rounded tusk-like canines as broad readable shapes, without emphasizing smaller tooth rows. Keep the gaze calm and alert, the pose stable rather than charging, and the open mouth angled away from the viewer.
Avoid: front-facing attack, charging, biting, lunging, opponent, victim, a second hippo, water fight, dense wetland scenery, submerged feet, hidden legs, long tail, slim body, rhinoceros horn, rows of sharp teeth, exaggerated fangs, saliva, blood, injury, horror, roar lines, impact symbols, text, numbers, icons, border, logo, or watermark.
```

### 3. 座頭鯨（humpback_whale）— 泡網圍獵

辨識特徵：

1. 特別修長的胸鰭，前緣有明顯瘤狀起伏
2. 頭部瘤節與腹側縱向喉褶
3. 小型背鰭、背後隆起與寬大尾鰭

固定 `artAction`：座頭鯨沿水平弧線游動，從成對氣孔吐出一列由小變大的泡泡，形成單一道弧形泡泡牆。

```text
Subject/action: one anatomically believable adult humpback whale alone in a complete full-body three-quarter side view within a 3:2 landscape frame. Show broad throat pleats, several readable head tubercles, a small dorsal fin followed by the characteristic low dorsal hump, and two complete broad horizontal tail flukes spreading left and right from the end of one narrow tail stock. In the three-quarter view, the two horizontal flukes may be slightly foreshortened but must never become upper and lower fish-tail lobes. Keep the whale's body nearly horizontal and sweep both exceptionally long pectoral flippers backward within one shallow body-height band, with restrained knobby leading edges and clear pale gaps from the torso. Starting at the paired blowholes, place exactly eight large separated bubbles in one open C-shaped chain entirely above the whale, contained within the whale's head-to-tail length. Keep the bubble chain clear of the body and fins, preserve at least 8 percent crop-safe space around the whale, both pectoral flippers, horizontal tail flukes, and every bubble, and keep the mouth closed.
Avoid: fish, krill, prey, trapped animals, swallowing, open feeding mouth, dense baleen detail, multiple whales, bubble spiral symbols, concentric rings, arrows, diagrams, several bubble curtains, dense bubble field, foam, underwater light rays, coral, seabed, decorative ocean habitat, cropped pectoral fins or tail, vertical composition, text, numbers, icons, border, logo, or watermark.
```

### 4. 蘇門答臘虎（tiger）— 隱密伏擊

辨識特徵：

1. 體型較緊實，窄而密集的深色條紋
2. 長鬍鬚與較明顯的臉頰側毛
3. 粗長尾巴與圓耳背淡色斑

固定 `artAction`：蘇門答臘虎貼地低伏在一小叢稀疏草後，後腿收緊並朝空白方向準備水平前撲。

```text
Subject/action: one anatomically believable adult Sumatran tiger alone in a complete full-body three-quarter side view within a 3:2 landscape frame. Show a compact but agile big-cat build, closely spaced narrow tiger stripes simplified into broad flat gray markings, a modest cheek ruff, long whiskers, rounded ears with restrained pale rear spots, and a complete thick tail. The tiger crouches very low in one horizontal direction, with shoulders lowered, hind legs gathered under the body, and all four paws still visible. Place exactly one small cluster of six to eight sparse broad grass blades near the lower chest and forelegs without hiding the anatomy. The tiger looks toward empty space, mouth closed, ready to pounce but frozen before takeoff.
Avoid: airborne leap, completed attack, running pose, prey, opponent, a second animal, front-facing threat, open mouth, exposed teeth, extended claws, snarling, Bengal or Siberian tiger bulk, widely spaced generic stripes, leopard spots, black-panther silhouette, dense jungle scenery, grass covering the paws or belly, speed lines, target marks, text, numbers, icons, border, logo, or watermark.
```

### 5. 麝牛（muskox）— 頂角對撞

辨識特徵：

1. 額頭中央連成一體的寬厚角基
2. 雙角先沿臉側向下彎，再於尖端向上翹
3. 幾乎垂地的長披毛、厚重肩胸與短腿

固定 `artAction`：麝牛低頭並向前踏出一步，把連成寬厚額盾的雙角水平推向空白方向。

```text
Subject/action: one anatomically believable adult muskox alone in a complete full-body three-quarter side view within a 3:2 landscape frame. Show one broad horn boss joined across the forehead, with both horns curving downward close to the cheeks and then turning upward at the tips. Give the animal heavy shoulders, a compact barrel body, and exactly four fully visible short sturdy legs ending in four complete cloven hooves. Offset the near-side and far-side legs forward and backward with bold paper-white gaps so every leg can be traced from body to hoof. Let the long shaggy outer coat cover only the upper leg roots; simplify it into a few broad hanging sections and never hide an entire leg or hoof. The muskox lowers its head, braces both rear legs, and takes one deliberate forward step while directing the joined horn shield horizontally toward empty space. Keep clear negative gaps beneath the belly and between every leg.
Avoid: a second muskox, horn-to-horn collision, opponent, victim, charging herd, impact burst, target, broken object, bison shoulder hump, yak-like widely separated horns, cattle horns growing independently from the sides, antlers, hidden legs, coat touching the ground as one solid mass, dense hair lines, snowstorm, mountain scenery, text, numbers, icons, border, logo, or watermark.
```

### 6. 蟒蛇（python）— 強身纏繞

辨識特徵：

1. 粗壯修長的身體與寬闊箭形頭部
2. 嘴緣可辨識的熱感應凹孔
3. 大型網狀或菱形斑紋

固定 `artAction`：網紋蟒用三圈粗壯身體收緊包住一根橫放短圓木，頭部平穩停在最上方。

```text
Subject/action: one anatomically believable adult reticulated python alone, shown completely from head to tail within a 3:2 landscape frame. Show a broad arrow-shaped head, small readable heat-sensing pits along the lips, a thick muscular body, and a simplified reticulated diamond pattern made from broad flat gray shapes. Use exactly one plain short horizontal log as the only object. The python wraps exactly three large readable coils around the log and visibly tightens them, while its calm head rests above the upper coil and its complete tapering tail extends clearly from the final coil. Keep every loop anatomically continuous, separated by clear negative-space gaps, and easy to trace from head to tail.
Avoid: prey, victim, another animal, a second snake, squeezing a living creature, open mouth, fangs, forked tongue emphasis, striking pose, knotted or impossible coils, disconnected body segments, duplicated head or tail, more than one log, branches, leaves, jungle scenery, dense individual scales, ornamental pattern overload, cropped tail, vertical composition, text, numbers, icons, border, logo, or watermark.
```

### 7. 電鰻（electric_eel）— 高壓電擊

辨識特徵：

1. 長而粗的圓筒形身體與鈍圓頭部
2. 靠近鰓部的小型胸鰭
3. 從腹側延伸至尾端的長條臀鰭，沒有明顯背鰭

固定 `artAction`：電鰻彎成緊密 U 形，讓頭端與尾端分別接觸同一個密封測試器兩端的接點，使中央指示窗呈現紙白亮面。

```text
Subject/action: one anatomically believable adult electric eel alone in a complete full-body view within a 3:2 landscape frame. Show a long thick cylindrical body, a blunt head with small eyes, two small pectoral fins near the gill region, and one long continuous anal fin running along the underside toward the tapering tail; do not add a dorsal fin. Bend the eel into one clearly open horizontal U, never a closed ring. Center exactly one unmistakable sealed safety test lamp inside the open U, sized to about one third of the U's width. Give the lamp a thick dark-gray outer housing, two broad rounded contact pads protruding clearly from its left and right ends, and one large enclosed paper-white indicator core surrounded on all sides by a medium-gray interior. Make the eel's snout touch only the left contact pad and its complete tail tip touch only the right contact pad at two small exact contact points; preserve bold white gaps around the rest of the head, tail, and pads so the lamp remains visibly separate rather than joining the body. Place the eel and lamp over one minimal pale-gray water oval and show no other equipment, rays, or discharge marks.
Avoid: clasp, handle, collar, connector joining the eel's body, closed circular eel pose, blank white hole, lightning bolts, sparks, zigzag lines, electric aura, glow rays, halos, abstract energy symbols, prey, stunned fish, opponent, another eel, biting, open mouth, teeth, moray-eel head, snake anatomy, dorsal fin, cables, loose wires, battery, power outlet, laboratory scenery, multiple lamps, written voltage marks, text, numbers, icons, border, logo, or watermark.
```

### 8. 螳螂蝦（mantis_shrimp）— 音速鐵拳

辨識特徵：

1. 一對高而可獨立轉動的柄眼
2. 頭胸部下方折疊的棒槌形捕捉足
3. 分節甲殼、完整腹部與寬大尾扇

固定 `artAction`：螳螂蝦把一側棒槌形捕捉足水平擊向一個空螺殼，在接觸點留下單一道粗裂紋。

```text
Subject/action: one anatomically believable adult smasher mantis shrimp alone in a complete full-body three-quarter side view within a 3:2 landscape frame. Show two tall stalked compound eyes, a segmented armored head and abdomen, both club-shaped raptorial appendages exactly once, exactly three clearly separated pairs of small walking legs beneath the thorax, a few broad paired swimmeret shapes tucked close beneath the abdomen, and one complete broad tail fan. Keep all smaller mouthparts and swimmerets subordinate and close to the body rather than fanning them outward. Keep one club folded beneath the head while the other extends horizontally in one controlled strike. Use exactly one empty snail shell about one fifth of the shrimp's body length, with one single thick crack beginning at the exact club contact point; keep the shell in one piece and show no animal inside.
Avoid: human fists, boxing gloves, muscular arms, insect praying-mantis forelegs, lobster claws, crab pincers, duplicated club appendages, extra or fused legs, second shell, living snail, prey, victim, exposed flesh, shattered fragments, debris, impact star, speed lines, explosion marks, opponent, reef scenery, dense shell texture, cropped tail fan or legs, text, numbers, icons, border, logo, or watermark.
```

## C：團隊任務優先

### 1. 遊隼（falcon）—高空銳眼

辨識特徵：

1. 深色頭罩與明顯的黑色頰紋
2. 狹長尖翼、結實流線的身體
3. 淺色胸腹帶橫斑，尾羽短而收束

固定 `artAction`：遊隼在高處保持水平滑翔，頭部略向側下方轉動，以一眼鎖定遠下方的單一倒木。

```text
Subject/action: one anatomically believable adult peregrine falcon (Falco peregrinus) alone in a complete full-body view within a 3:2 landscape frame, shown in one high left-to-right level glide above exactly one short fallen log placed far below on one minimal pale-gray ground oval. Scale and center the complete bird so its full pointed wingspan occupies no more than 60 percent of the image width and both wing tips retain at least 12 percent paper-white margin from the left and right edges. Keep the complete tail visible; tuck both legs close beneath the body while preserving clear readable silhouettes for both feet and talons. Turn the head slightly sideways and downward so one eye aligns directly with the log. Emphasize the dark hood, strong malar stripes around pale cheeks, compact powerful torso, long sharply pointed wings, short tapered tail, and broad barred underside. Keep the log clearly smaller than the falcon but bold enough to survive reduction to 114 by 70 mm, and leave a broad paper-white gap between bird and log to make the viewing distance clear.
Avoid: a low-altitude pass, an unreadably tiny log, a vertical dive, steep banking pose, folded or cropped wings, hovering, landing, prey, another animal, keys, treasure, multiple logs, cliffs, forest scenery, clouds, speed lines, eye beams, target marks, arrows, text, numbers, icons, abstract danger symbols, extra wings, extra legs, malformed talons, eagle-like broad rounded wings, owl-like face, or a generic hawk without the peregrine falcon's hood and malar stripes.
```

### 2. 黑斑羚（impala）—靈活跳躍

辨識特徵：

1. 成年雄性細長、向外彎曲的環紋琴形角
2. 修長身體與細長有力的四肢
3. 臀部、尾巴與後腿上的深色條紋

固定 `artAction`：成年雄性黑斑羚以高且長的淺拋物線跳躍，在躍程中段完整越過一根倒木。

```text
Subject/action: one anatomically believable adult male impala (Aepyceros melampus) alone in a complete full-body view within a 3:2 landscape frame, captured near the apex of one high, long left-to-right bound over exactly one short fallen log. Scale and center the complete animal-and-log group to no more than 60 percent of the image width and 60 percent of the image height, keeping both horn tips, all four hooves, and the tail at least 10 percent away from every edge. Keep all four hooves clearly off the ground, with the front legs extended toward the landing direction and the hind legs trailing naturally; show the entire body, both horns, all four legs, hooves, and tail. Emphasize the slender athletic torso, long fine legs, narrow head, large ears, long ringed lyre-shaped horns, and characteristic dark rump, tail, and rear-leg stripes as bold charcoal planes. Keep the log simple, fully visible, and smaller than one third of the animal. Leave a vertical gap at least as deep as the impala's lower foreleg between the hooves and log, while stretching the overall leap broadly across the landscape frame.
Avoid: a straight-up vertical spring, pronking in place, a steep diagonal jump, landing or standing pose, tucked legs that merge together, cropped horns or hooves, a river, cliff, fence, savanna landscape, multiple obstacles, predators, pursuers, another impala, dust clouds, motion trails, arrows, text, numbers, icons, abstract danger symbols, extra legs, fused hooves, straight spike horns, spiral horns, deer antlers, or gazelle facial markings that obscure the impala's rump stripes.
```

### 3. 棕熊（brown_bear）—巨掌翻石

辨識特徵：

1. 肩部明顯隆起的肌肉肩峰
2. 微凹的臉部輪廓與小而圓的耳朵
3. 粗壯身體、長而彎曲的前爪

固定 `artAction`：棕熊用一隻前掌掀起單一圓石，另一掌與後腳穩住身體。

```text
Subject/action: one anatomically believable adult brown bear (Ursus arctos) alone in a complete full-body three-quarter side view within a 3:2 landscape frame, inserting exactly one front paw visibly underneath the near edge of one round stone and levering that edge upward. Tilt the stone about 30 degrees while its far edge remains on the ground, leaving one bold paper-white triangular gap between the raised underside and the pale-gray ground shadow. Keep the paw-under-stone contact point unobstructed. Plant the other front paw and both hind feet firmly to stabilize the body. Keep the complete head, both ears, all four limbs, paws, claws, and short tail visible. Emphasize the prominent muscular shoulder hump, broad stocky torso, slightly concave facial profile, small rounded ears, and long curved foreclaws. Keep the stone simple, fully visible, and smaller than one third of the bear, with the bear's weight visibly shifted toward the bracing limbs.
Avoid: lifting the stone overhead, holding or hugging the stone with both paws, standing upright like a human, digging with two paws, smashing, throwing, multiple stones, hidden food, insects, prey, another animal, cubs, a cave or forest scene, exaggerated strain marks, impact bursts, arrows, text, numbers, icons, abstract strength symbols, extra paws, fused limbs, dog-like head, polar-bear proportions, missing shoulder hump, or claws enlarged into weapons.
```

### 4. 裸鼴鼠（naked_mole_rat）—鐵齒穿地

辨識特徵：

1. 幾乎無毛、帶皺褶的圓筒形皮膚
2. 嘴唇外露的一對大型門牙
3. 極小的眼睛，沒有明顯外耳

固定 `artAction`：裸鼴鼠側身貼地，用外露門牙咬進一塊壓實土塊，留下清楚缺口。

```text
Subject/action: one anatomically believable adult naked mole rat (Heterocephalus glaber) alone in a complete full-body three-quarter side view within a 3:2 landscape frame, close to the ground while biting directly into exactly one compact block of packed earth. Turn the head slightly toward the viewer so the mouth front is visible. Show no external ear pinna or ear outline at all and use only pin-sized eyes. At the front of the closed lips, show exactly four separate short thick chisel-shaped incisors arranged as a clear two-by-two set—two upper and two lower—with a bold paper-white gap separating every tooth. Project the four teeth straight forward into one clean bite notch at the near edge of the soil block; they must not curve downward like tusks. Keep both small forefeet bracing the body in one stable digging posture and preserve the complete cylindrical body, wrinkled nearly hairless skin, all four short legs, feet, and thin tail. Keep the soil block simple, fully visible, smaller than one quarter of the animal, and at least 10 percent away from the right edge; arrange the animal and block along one horizontal left-to-right action line.
Avoid: external ear pinna, visible ear outline, large eyes, tusks, fangs, walrus-like head, an underground cutaway, tunnel network, cave background, loose piles of soil, multiple rocks, concrete walls, machinery, drills, shovels, another mole rat, prey, enemies, blood, broken teeth, flying debris, dust clouds, motion lines, arrows, text, numbers, icons, abstract digging symbols, fur covering the body, beaver-like flat tail, incisors hidden behind the lips, oversized claws, extra limbs, or a generic furry rat silhouette.
```

### 5. 長臂猿（gibbon）—樹冠擺盪

辨識特徵：

1. 遠長於雙腿的修長手臂
2. 沒有尾巴的小型輕巧身體
3. 彎曲如鉤的手掌與直立胸腹

固定 `artAction`：長臂猿單手抓住一根水平樹枝向前擺盪，另一長臂伸向前方、雙腳離地。

```text
Subject/action: one anatomically believable adult gibbon alone in a complete full-body view within a 3:2 landscape frame, shown in one clear left-to-right forward swing from exactly one short horizontal branch. Hook one hand securely over the branch and fully extend the exceptionally long supporting arm while the free long arm reaches in the travel direction. Keep both feet off the ground, with the legs trailing in one simple curve and the torso carried forward rather than hanging vertically. Show the complete head, body, both arms, both hands, all fingers, both legs, and both feet, and make the absence of a tail unmistakable. Emphasize the small lightweight torso, rounded head, upright chest, extremely long arms, and hook-like hands. Keep the branch plain, fully visible, smaller than one third of the animal, and the only environmental object, with generous clearance around both hands and feet for readability at 114 by 70 mm.
Avoid: a second branch, vines, ropes, trees, forest canopy, another gibbon, carrying an object, jumping between supports, a static vertical hanging pose, acrobatics with both hands and feet gripping, human gym equipment, speed lines, arrows, text, numbers, icons, abstract escape symbols, a visible tail, orangutan-like heavy body, chimpanzee proportions, short arms, extra arms, extra fingers, fused hands, cropped fingertips, or limbs crossing into an unreadable knot.
```

### 6. 浣熊（raccoon）—巧手偷襲

辨識特徵：

1. 眼睛周圍清楚分離的黑色面罩
2. 蓬鬆且具有深淺環紋的尾巴
3. 五指分明、靈巧近似小手的前掌

固定 `artAction`：浣熊穩定蹲坐，用兩隻前掌把一個放大的簡單門閂水平推開。

```text
Subject/action: one anatomically believable adult raccoon (Procyon lotor) alone in a complete full-body three-quarter crouch within a 3:2 landscape frame, using both dexterous front paws to slide open exactly one oversized simple wooden slide-bolt latch. Let one paw brace the plain latch plate while the other pushes the single bolt horizontally, creating one clear open gap at the catch. Keep the complete head, body, all four limbs, both five-fingered front paws, hind feet, and full ringed tail visible. Emphasize the sharply defined dark facial mask around the eyes, pale muzzle, pointed nose, compact gray body, nimble fingers, and broad bushy tail with bold alternating rings. Treat the latch and its plain mounting plate as one unified simple object, fully visible and smaller than one third of the raccoon. Make the bolt, paw contact, and open gap large enough to remain legible at 114 by 70 mm.
Avoid: stealing, carrying loot, another animal's possession, treasure chests, doors, cages, keys, lockpicks, multiple tools, chains, trash cans, washing food, human hands, clothing, room or workshop scenery, glowing mechanisms, puzzle symbols, arrows, text, numbers, icons, extra fingers, fused paws, missing tail rings, red-panda facial markings, a cat-like tail, or a humanoid standing pose.
```

### 7. 鵜鶘（pelican）—巨嘴兜捕

辨識特徵：

1. 極長的嘴與大型可伸展喉囊
2. 寬大的長翼與沉重流線身體
3. 短腿及明顯的蹼足

固定 `artAction`：褐鵜鶘沿淺斜線向水面俯衝，張開長嘴與喉囊兜住一條完整、未受傷的小魚。

```text
Subject/action: one anatomically believable adult brown pelican (Pelecanus occidentalis) alone in a complete full-body view within a 3:2 landscape frame, fully airborne in one shallow diagonal dive toward exactly one minimal pale-gray water band while scooping exactly one small whole unharmed fish with its open long bill and expanded throat pouch. Sweep both complete broad wings backward in one shallow V aligned with the landscape frame, and keep both short legs and webbed feet clearly off the ground and water. Scale and center the complete bird-and-fish group to no more than 60 percent of the image width, with both wing tips, tail, feet, bill, pouch, and fish at least 10 percent away from every edge. Capture the single instant just before the fish is enclosed: cup the opaque lower pouch beneath the fish and rest the fish across the front rim, with more than half of its silhouette still exposed outside the pouch. Emphasize the exceptionally long straight bill, flexible pouch attached continuously to the lower bill, heavy streamlined body, broad wings, and fully webbed feet. Keep the intact fish visually secondary, free of injury or distress, smaller than one third of the bird, and large enough to read at 114 by 70 mm.
Avoid: standing, wading, wings folded, airborne horizontal scooping, flight with the pouch dragging through water, multiple fish, injured fish, blood, exposed flesh, violent swallowing, another animal, a near-vertical plunge-dive, underwater action, a balloon-like overfilled pouch, transparent or cutaway pouch, fish contour visible through the pouch, boats, shoreline, reeds, waves, ocean scenery, splashes that hide the bill, speed lines, arrows, text, numbers, labels, icons, abstract rescue symbols, cropped wings, feet, bill, pouch, fish or tail, malformed bill halves, heron- or stork-like anatomy, pointed non-webbed feet, or a pouch detached from the lower bill.
```

### 8. 渡鴉（raven）—狡智巧謀

辨識特徵：

1. 粗厚而略彎的深色大嘴
2. 喉部蓬鬆突出的披針狀羽毛
3. 飛行時呈楔形的尾羽輪廓

固定 `artAction`：渡鴉站穩，用一隻腳的腳趾壓住一顆光滑石頭，再用嘴轉動石頭。

```text
Subject/action: one anatomically believable adult common raven (Corvus corax) alone in a complete full-body side view within a 3:2 landscape frame, deliberately rotating exactly one smooth round stone with its heavy bill while pinning the opposite edge beneath the toes of one foot. Keep the other foot planted, both wings folded, and the complete wedge-shaped tail extended clearly behind. Make the bill-to-stone and toe-to-stone contact points large and separate enough to remain readable at 114 by 70 mm. Emphasize the large robust proportions, thick slightly curved bill, shaggy lance-shaped throat feathers, and distinct wedge-shaped tail. Keep the stone plain, fully visible, and smaller than one third of the raven.
Avoid: route-marker meaning, navigation symbols, multiple stones, sticks, containers, puzzle devices, shiny trinkets, coins, another bird, prey, mimicked animals, an open screaming beak, speech bubbles, sound waves, footprints, painted marks on the stone, arrows, text, numbers, icons, abstract intelligence symbols, flying, wings spread, extra wings, extra legs, malformed feet, a small crow-like bill, rounded or fan-shaped tail, magpie markings, or blue iridescent color effects.
```

## Prompt 審核紀錄

2026-08-10 依 SOP 完成三方獨立審核，並由主設計者合併裁定：

| Reviewer | 審核面向 | 結果與採納修正 |
|---|---|---|
| A | `skillName`／`skillDesc`／`artAction` 對應 | 32 張無 P0；修正擬態章魚、遊隼、黑斑羚、鵜鶘，電鰻以高壓電擊的可讀因果為優先 |
| B | 物種辨識、解剖與行為合理性 | 32 張無 P0；修正駱駝步態、豪豬接觸因果、電鰻通路、擬態章魚、遊隼、鵜鶘、渡鴉 |
| C | 3:2 構圖、黑白縮印、兒童安全與生成風險 | 修正共用規格衝突；調整無尾熊、座頭鯨、電鰻、螳螂蝦、鵜鶘的裁切與縮印條件 |

最終裁定：鵜鶘明確指定會俯衝取食的褐鵜鶘，使用淺斜線俯衝兜起一條完整、未受傷的小魚，同時保留 canonical 兜捕能力、物種行為與兒童安全；電鰻使用頭尾接觸密封測試器的單一通路，避免閃電符號並保留五歲兒童可辨識的高壓電擊結果。

## 生成圖與列印 QA 紀錄

2026-08-10 依 A／B／C 分組產圖，每組都由三位 reviewer 分別檢查技能動作、物種／解剖及 114×70mm 黑白縮印。主代理只重做 P0／P1，並裁決互相衝突或仍沿用舊版 `artAction` 的意見。

- A 組重做：大猩猩（抓握點安全距離）、豪豬（刺尖安全距離）、擬態章魚（八腕可數）、獨角仙（頂起物件因果與附肢）。獨角仙連續三次生成後仍有一隻遠側足受 3/4 視角遮擋；最終圖已清楚呈現大角頂起完全離地的小木塊，其餘主要解剖可讀，依停止重複同因試錯規則接受為非阻斷差異。
- B 組重做：座頭鯨（水平尾鰭）、麝牛（四腿可見）、電鰻（測試燈與身體分離、接點因果）。其餘 5 張三方通過。
- C 組重做：遊隼與黑斑羚（安全距離）、棕熊（石頭離地空隙）、裸鼴鼠（無外耳與四枚門牙）、鵜鶘（Brown Pelican 俯衝兜捕與卡面文字一致）。其餘 3 張三方通過。
- 最終 32 張皆為 1536×1024、3:2 PNG；卡面由 canonical `animals.json` 自動產生，沒有人工抄寫數值或技能。
- 正式 PDF 為 16 頁 A4 橫式、每頁 2 張、卡面 117×170mm；Bopomofo Bold／Medium 已嵌入，Poppler 全頁 render 與逐頁視覺 QA 通過。
