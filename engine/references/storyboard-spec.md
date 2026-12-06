# Storyboard spec

`episodes/<slug>/storyboard.json` says *what* is on screen and *on which word* it happens.
`build_timeline.py` turns it into frames and checks the pacing.

```json
{
  "slug": "whale-wakes",
  "theme": "dark",
  "tail": 0.9,
  "emphasis": ["fee?", "Sixty cents.", "Not one coin"],
  "scenes": [
    {"anchor": "The fee", "component": "Shot", "theme": "light", "transition": "zoom",
     "props": {"src": "mempool-fee.png", "url": "mempool.space/tx/…", "cam": [{"x": 0.5, "y": 0.6, "zoom": 1.15}, {"x": 0.42, "y": 0.7, "zoom": 1.9}],
               "marks": [{"beat": 1, "kind": "box", "x": 352, "y": 430, "w": 74, "h": 40}], "source": "mempool.space"},
     "beats": ["fee", "Sixty"]}
  ]
}
```

## Top-level fields

| Field | Meaning |
|---|---|
| `theme` | Default scene theme, `"dark"` or `"light"`. |
| `tail` | Seconds held after the last word (default 0.5). ~0.9 gives the ending room. |
| `emphasis` | Phrases whose caption words get the selection box (all occurrences). Consecutive words share one box. |
| `captionStyle` | `"kinetic"` (in-frame phrase at the top), `"pill"` (small dark pill near the bottom, words light up as spoken, emphasis in the accent colour: the breakdown look), `"band"` (v1 bottom captions) or `"none"`. `captionY` moves the pill (default 1330). |
| `captionScrim` | `true` puts a soft dark (or, on light scenes, white) panel behind each kinetic caption page. Use it when 3D sets put bright, busy detail (photo walls, signs) behind the caption band at y ≈ 250 (6 Dec 2026: the-screenshot failed review on unreadable captions over a tile wall). |
| `header` | `{"title", "date"}`: fixed line at the top of every frame, e.g. `{"title": "THE $6.3B BINANCE HACK", "date": "29 OCT 2026"}`. |
| `chapters` | `[{"anchor", "label"}]`, 4–6 one-word labels: the chapter bar under the header, with a dot that travels as the story goes (Edu, 30 Oct 2026, after watcher.guru's Binance reel). Not a "timeline" in the Ruler sense. |
| `defs` | Shared props, used by a scene with `"props": {"$use": "<key>", ...overrides}`. One Iso3D world defined once, used by several scenes. |

## Scene fields

| Field | Meaning |
|---|---|
| `anchor` | Word/phrase where the scene starts (see Anchors). |
| `component` | One of the components below. |
| `props` | The component's props. Asset paths (`src`, `logo`) are file names in `episodes/<slug>/assets/`. |
| `beats` | Anchors for the component's beats, in spoken order. |
| `theme` | `"dark"` / `"light"` for this scene. Alternate in runs of 1–3. |
| `transition` | Entrance: `pop` (default), `whip` (blurred horizontal whip; also whips the previous scene out), `zoom` (zoom-through), `rise`, `cut`. |
| `moving` | `true` if the component animates continuously (particles, counters, scans, maps). Counts as motion for the pacing check. |
| `long` | `true` to allow a continuous camera shot longer than 4 s (warning instead of error). |

## Anchors

| Form | Meaning |
|---|---|
| `"tiny charge"` | First match of this phrase *after the previous anchor* (case- and punctuation-insensitive). |
| `{"anchor": "one", "occurrence": 2}` | 2nd match after the previous anchor. |
| `{"anchor": "charge", "at": "end"}` | Land at the end of the phrase. |
| `{"word": 37}` | Word index from `print_words.py`. Only when a phrase is ambiguous. |

Scene anchors move forward; a scene's beats are matched from its own anchor and must fall before
the next scene starts. **Item `i` of a component appears on beat `i`**; extra items cascade 6 frames
apart. Order items in the order they're spoken.

## Components

Everything sits on a 1000×900 stage drawn under the caption band (canvas y ≈ 430–1410).
Coordinates below are stage coordinates unless noted. All v2 components are theme-aware.

### Evidence
**Shot**: a real screenshot in a browser frame that tilts in. The camera moves to `cam[i]` on beat i
(`x`,`y` = focus as 0–1 of the image, `zoom` ≥ 1). `marks` draw on their beat, in the **image's own pixels**:
`box` (Figma-style selection), `underline` (marker stroke), `circle` (hand-drawn ring), `spot` (dim everything else).
`src`, `url`, `chrome` ("browser"|"card"|"none"), `width` (default 920), `maxHeight`, `cam[]`, `marks[]`, `source`, `tilt`.
`url` is the page's real address, a true prefix of it, or the bare domain. Never tidy the slug to match a new headline
(30 Oct 2026: a typed Al Jazeera slug that didn't exist failed the review; sites often keep the old slug after a headline update).
`size` is filled in automatically.

**Quote**: a paraphrased claim card with attribution (use instead of faking an article).
`source`, `text`, `mark` (substring to highlight on beat 1), `stamp` (e.g. a year, beat 2).

### Numbers
**BigNumber**: a counter. Beats: [start count (+logo, chip), land, label]; with one beat it lands on it.
`value`, `prefix`, `suffix`, `decimals`, `logo`, `chip`, `label`, `tone` (accent|good|alert|text).

**Growth**: bars that grow per beat, plus a multiplier badge on the next beat. `items[{label, value, display}]`, `badge`.

**Ruler**: a timeline ruler. Edu, 29 Oct 2026: "there's always some sort of timeline": don't use it by default. Show dates on the
object itself (a stamp on the document, a tag on the 3D scene) and keep Ruler for reels where the span of years *is* the point. The playhead glides to `marks[i]` on beat i, and the `span` bracket appears on the next beat.
`from`, `to` (decimal years), `marks[{at, label, sub}]`, `span{a, b, label}`.

**Checklist**: a title/counter, then rows on beats, then all badges stamp on the following beat.
`title`, `counter{to, suffix}`, `rows[{left, right, badge, tone}]`, `note`.

**PriceTrack** (4 Nov 2026, midterm dip-and-bounce reel): a REAL price series (e.g. CoinGecko hourly, saved in the episode's
`data/`) drawn as a line. On beat i the line extends to point `draw[i]`; `split` colours the line before/after an index (alert →
good by default); `marks[{i, label, sub, tone, beat, side}]` pin a labelled box to a point (`side`: above | below | left | right |
below-right). `values`, `title`, `logo`, `source`, `prefix`, `xLabels[{i, text}]`. Data, not illustration: say where it came from in `source`.

**PriceLine**: an illustrative jittery line. Label on beat 0, struck through on the last beat. `label`, `strike`.

### Mechanism and illustration
**ParticleShape**: ~1,000 glowing dots assemble into a shape on beat 0, a label lands on beat 1,
and they optionally `split` into clusters at targets on the last beat. `shape` ("whale" | "fish" | "circle" | any SVG path d),
`label`, `sublabel`, `count`, `tone`, `formed` (start assembled), `split[{x, y, label}]`.

**Flow**: nodes (with real `logo` files or `icon` emoji) and arrows. Reveal order via `order`; an entry can
be an array to reveal several together. `nodes[{id, label, sub, x, y, logo, icon, tone, size, badge, cross}]`,
`edges[{from, to, label, dashed, flow, tone}]`, `order`.

**RouteMap**: a real world map (Natural Earth) with animated routes, a ship riding the line, pins and a camera.
`legs[{route: "uk-cn" | "cn-uk" | [[lon,lat]…], beat, dur, ship, label, color}]`, `pins[{name, lon, lat, beat, hide, side}]`,
`cam[{beat, lon, lat, zoom}]` (a cam on beat 0 is the opening shot), `bbox`.

**Mempool**: an isometric 3D pool of pending transactions. `mode: "fill"` (rain in, label, highlighted tx drops in)
or `"scan"` (beam reads every tile, counter). `label`, `highlight`, `reader`.

**TxWall**: a scrolling wall of transactions; flashes on middle beats; the highlighted tx slides in on the last beat.

**Phone**: a lockscreen; one notification slides in per beat (newest on top). `time`, `date`, `notifs[{app, title, body, icon, iconBg}]`.
Use generic app names, never a real company's alert.

**SeaScene**: a trawler on a moving sea; the net hauls a cod up on beat 0, a location pill on beat 1. `place`.

**ColdChain**: beats [catch, frozen, packed, shipped]. The fish lands on a blast-freezer tray; frost crystals
grow while the digital readout drops to `temp` and mist rises; it's packed into a carton (flaps fold,
tape runs, FROZEN stamp); the cartons load into a refrigerated container whose doors swing shut and lock.
`label` (pill, e.g. "Refrigerated container"), `temp`.

**Filleting**: beats [arrive, thaw, cut, peel]. A close-up on the board: the frozen fish lands; ice melts into
droplets and a puddle; gloved hands cut behind the head, then saw along the spine (scale flecks);
the fillet peels off, flips to the flesh side and lands on a tray, leaving the skeleton.

**PinBones**: tweezers pull pin bones from the flesh side of the fillet, evenly between the first and last beat. `count`, `label`.

**Scale** (left pan, right pan, tip; the side with more coins drops), **Souvenir** (fish & chips + passport stamps per beat),
**Quote** (above). Drawings live in `src/lib/illustrations.tsx` (Cod, Trawler, CargoShip, Container, Worker, FishChips)
and `src/lib/fishArt.tsx` (detailed cod: skin side, flesh side, skeleton, head, frost growth, nitrile gloves, fillet knife).
Add your own there, and build scenes as staged sequences: each beat should trigger a visible physical change.

**BatteryCell**: a cutaway of a rechargeable cell — layered graphite (left), metal-oxide lattice (right), liquid, a dashed separator wall,
10 Li⁺ ions and an optional outer wire with a `phone` or `plug`. `actions[i]` fire on beat i: `left|right|liquid|wall|ions` (reveal; hide them first via `hide`),
`wire|phone|plug`, `charge`/`discharge` (ions cross; electrons run the wire), `split` (highlighted ion drops its electron), `block` (electron bounces off the wall),
`home` (dashed arrow + `homeLabel`), `cycle` (rocks back and forth), `meter` (charge %), `label:<n>`, `cam` (no-op, a beat for `cam[]`).
Props: `ions` (left|right) or `ionStart` 0–1, `dur`, `cam[{beat, x, y, zoom}]` (beat -1 = opening shot), `labels[{text,x,y,tone}]`, `leftLabel`, `rightLabel`, `highlight`.
ParticleShape also has a built-in `battery` shape.

### 3D (default look since 2026-10-26 — Edu wants realistic, detailed visuals like the Keyframes reels)
Real-time Three.js scenes (`src/three/`, via `@remotion/three` + react-three-fiber + drei + postprocessing).
Each one is a full-bleed canvas under the caption with a Lightformer studio rig (no HDRI download), bloom, subtle
chromatic aberration, film grain and vignette, a beat-driven camera (`cam[{beat, pos, look, fov, dur}]`, beat -1 =
opening shot, plus slow push-in + handheld drift), `tags[{text, x, y, to, tone, size}]` (2D labels in 1080×1920 px,
shown by `label:<n>` actions; `to` draws a leader line) and an optional `caption` (e.g. "Magnified illustration").
All four take `actions[i]` fired on beat i, like BatteryCell.

**Phone3D**: a generic unbranded smartphone built in layers (hollow titanium frame, front glass + lock screen with a
battery widget, mid-frame, foil battery pouch with label, logic board + shield can, camera modules, back glass with
camera bump). `spin` (rotY → spinTo), `open` (back glass lifts away), `explode` (layers separate in depth), `wall`
(battery seam glows), `path` (electrons run battery → board), `screen` (wakes; pct → pctTo), `cable` (USB-C plugs in),
`heat` (pouch swells + glows, smoke + embers; `heat0` to start hot). Props: `rotY`, `rotX`, `opened`, `exploded`,
`screenOn`, `wall`, `pct`, `pctTo`, `back` (back-glass colour). Front view rotY≈0.3; back view rotY≈2.7.

**Cell3D**: magnified Li-ion cross-section: copper foil | graphite sheets (hex texture) | electrolyte | porous separator
| metal-oxide lattice (instanced) | aluminium foil; 18 glowing Li⁺ ions; gold outer wire with electrons. `build`,
`wire`, `charge`/`discharge` (`dur`), `restless`, `split` (atom drops its electron), `block` (electron bounces off the
separator, red ring), `pass` (ion slips through a pore), `pierce` (metal burr through the separator), `short`
(electrons pour through the hole), `heat`, `focusL`/`focusR`/`focusWall`/`focusNone` (latest wins). Props: `ions`
(anode|cathode), `ionStart`, `wire`, `hole`, `heat0`. Default camera frames the whole cell; the highlighted ion sits
at about (-1.63, -0.2, 0) for close-ups.

**Hair3D**: a human hair (cuticle scales) above a separator film, to scale (`hair`, `film` in µm). `hair`, `film`.

**Swarm3D**: rows×rows phones (default 36² = 1,296) dropping onto a plane under fog, with an optional logo card,
`title`, a counter (`value`, `suffix`) that lands on the `count` beat, and `sub`. Fly the camera up with `cam`.

Rendering: WebGL needs `Config.setChromiumOpenGlRenderer('swangle')` (set in remotion.config.ts). It is software
rendering: about 2–3 s per 1080×1920 frame on 2 cores, so a 33 s reel takes about 40–50 min. QA with
`python3 tools/qa_frames.py episodes/<id>` (one still per scene, ~4 min) instead of the full draft video.
Text on canvases uses the system Inter; tags are SVG overlays, so there are no font downloads at render time.

**Pool3D**: a mempool — a glass basin of ~160 glowing transaction cubes coloured by fee rate (deep blue = low, cyan, amber = high),
for any "pending transactions / block building / bots watching" beat. Actions: `fill` (cubes rain in), `count` (counter `value`
lands, with `sub`; `\n` breaks lines), `send` (your white outlined cube flies in), `sort` (cubes lift by fee: a fee terrain),
`block` (top `blockSize` cubes fly up and pack into a new block), `chain` (new block links to the chain), `wait` (your cube pulses
amber), `bump` (your fee jumps: turns amber and lifts), `bots` (violet watcher drones with reading beams; read cubes flash),
`scan` (a violet scan plane sweeps the pool), `big` (gold "big trade" cube drops into the front lane), `sandA`/`sandB` (bot cubes
slide in before/after it), `copy` (violet clone grows out of the big trade), `jump` (clone moves ahead), `label:<n>`, `cam`.
State props for later scenes: `you`, `chain`, `packed`, `sorted`, `botsOn`, `bigOn`, `cloneOn`. Bots are violet on purpose:
red/green are reserved for down/up moves on Sonar.

**Vault3D**: a gunmetal safe with a thick glass door (coins stay visible), a pile of gold coins and a gold key, for private-key /
self-custody / lost-coins beats. Actions: `build`, `key` (key floats in), `turn` (key into the lock, door swings open), `move`
(a few coins fly out), `lose` (key pulls out, tumbles away, breaks into sparks; door shuts), `lock` (frost + ice-blue ring),
`scan` (light sweep: anyone can see them), `try` (door rattles, keyhole flashes amber), `drain` (with `opened: true`: a stream of coins pours
out of the door for the rest of the scene, the pile empties and a red alarm beacon pulses: a hack draining an exchange's hot wallet), `label:<n>`, `cam`. State props:
`opened`, `keyGone`, `frozen`; `plate` (text on the top plate), `coins`, `scale` (0.62). Frame it with look y ≈ -0.5, camera z ≈ 8–9.
**Drive3D**: a generic unbranded encrypted USB drive with 10 attempt lights. Actions: `drive`, `ten` (lights on), `lockout`
(ghost padlock), `used` (first `used` lights turn amber), `left` (remaining pulse), `label:<n>`, `cam`. Camera z ≈ 15–17.
Added 9 Nov 2026 (ironkey reel): `open` (the shell lifts and tilts back, showing the board: a secure chip that holds the
encryption key, a flash chip with the data), `wipe` (the secure chip flashes red and goes dark, every light turns red: key erased);
props `red` (used lights red, not amber), `usedLit` (used lights already lit), `opened`. Whole drive face in portrait: cam
`{pos: [0, 0.25, 10.6], look: [0, -0.08, 0], fov: 30}` (the light row fills the width); opened board: `{pos: [0, 3.4, 12], look: [0, 0.3, 0]}`.
**Coin3D** also has `lost` (frost sweeps over `lost` coins' worth of stacks, counter switches to the lost amount, `lostText`)
and `filled: true` (stacks start full, no `stack` beat). Keep `sub` matched to the number it sits under.

**Character3D**: a stylised "designer toy" person (big round head, hoodie, mitten hands) as the stand-in for a real person in
a story (Edu, 29 Oct 2026: "the guy's a character"). Never a likeness; put "3D stand-in" in the name card's `note` once.
Arms are two-bone IK, so poses are hand targets. Actions: `enter` (walks in from the left, turns to camera), `wave`, `card`
(name card from `card: {name, role, note, y}`, keep y ≤ 1350), `type` (at the laptop; with `desk: true`), `coins` (coins pop
from the laptop onto a pile; `count` = the beat the pile and `counter: {to, suffix, x, y, size}` finish), `hacked` (with `desk: true`: the laptop glows red and pulses, a compromised machine), `hold` (a drive in
both hands), `two` (a drive in each hand), `facepalm`, `shrug`, `look` (+ `look: "left"|"right"|"down"`), `idle`, `label:<n>`,
`cam`. Props: `pose` (start pose), `x`, `turn`, `colours: {top, legs, skin, hair}`. Portrait framing: standing full figure
cam ≈ `{pos: [0, 0.85, 8.8], look: [0, 0.15, 0], fov: 30}`; at the desk ≈ `{pos: [2.7, 1.15, 10], look: [0.45, -0.1, 0.6]}`.
**Drives3D**: two generic 2.5-inch laptop hard drives in an open wooden desk drawer with clutter. Actions: `drawer` (slides
out), `glow` (drive A amber), `pick` (drive A flies out), `swap` (shell game ×3), `stick` (hand-written sticker on A: `sticker`),
`key` (gold key rises from A), `label:<n>`, `cam`. A tag with `at: "a"|"b"` points at that drive (`dy` = height above it,
~290). `solo: true` = one drive on a dark pedestal (cam ≈ `{pos: [0, 1.75, 4.9], look: [0, -0.15, 0], fov: 32}`).
Drawer cam ≈ `{pos: [0, 6.6, 3.0], look: [0, 0, 0.1], fov: 34}` (top-down: the drawer is wider than portrait allows).
**Landfill3D** (rebuilt 29 Oct): a mound covered in instanced lumpy bin bags, boxes, tyres, cans and planks, with the 2.5-inch
LaptopDrive. Actions as before (`drive`, `drop`, `bury`, `ping`, `scan`, `fence`, `deny`, `own`, `key`).
Faster QA: `node stills.mjs <outDir> <frame> <frame> ...` in reel-studio renders many stills from one bundle (qa_frames uses it).

**Iso3D** (30 Oct 2026, the breakdown look): one clean isometric world on a dark slab, an orthographic camera that glides between its
parts, and sentence-case label pills with leader lines. Build the story's mechanism as places in one world (the vault, the laptop, the
system, the check, the key, the coins) and let consecutive Iso3D scenes move the camera through it: they read as one continuous shot.
Define the world once in `defs` and `$use` it; carry state forward with `state` (`alert`, `good`, `frozen`, `links`, `moved`).
Props: `world {w, d}` (default 12 × 7), `objects [{id, kind, at: [x, z], size, tone, icon, text, rot}]` with kind `server | block |
doc | key | vault | laptop | coins | pawn | pad | wall`, tone `alert | good | accent | ice | warm | muted`, block screen `icon`
`check | key | warn | lock | cross | coin | eye | sign`; `hidden [ids]`; `links [{id, from, to, style: dashed | beam, tone}]`;
`movers [{id, kind: doc | coin, path: [ids or [x, z]], dur}]`; `labels [{text, at, side: left | right | up, dx, dy, tone}]` (pills
are kept on screen automatically); `cam [{beat, target: [x, y, z], zoom, dur}]` (zoom ≈ 65 for the whole slab, 110–130 close).
Actions: `show:<id>`, `hide:<id>`, `alert:<id>` (turns red), `good:<id>` (green), `freeze:<id>` (ice), `pulse:<id>`, `link:<id>`
(draws a dashed line or a glowing beam), `move:<id>` (a document or coin travels its path), `label:<n>`, `cam`.
Colour means something: red = the attacker or what went wrong, green = what looked legitimate or what's safe, warm = money moving.
Pawns are abstract people (no faces): label them ("engineer", "3D stand-in" is not needed for a pawn).
Added 31 Oct 2026 (bitcoin-one-dollar): `off:<id>` / `state.off` (a machine switched off: lights out, body dark; e.g. miners
quitting one per word), block icons `bolt | clock | puzzle`, and `tags` (big kit tags in 1080×1920 px, shown by `tag:<n>`) so the
hook number can sit over the world on beat 0.

**Odometer** (1 Nov 2026, 184-billion-bug): a mechanical mileage counter whose wheels creep up to the maximum, then roll over to
near zero: integer overflow, "the total wrapped around". Beats: [appears and creeps up, roll-over (wheels spin, flash, `after`
text), label on the last beat]. Props: `digits` (8), `from`, `to` (default 10^digits + 1 → shows 00000001), `title` (on the housing),
`max` (chip above), `after` + `afterTone`, `label` + `labelTone`. Theme-aware; reads well on light.

**Title**: big kinetic text, one line per beat. Use sparingly. `lines`, `accent`, `size`.

**Walk3D** (2 Nov 2026, Edu: "make the person walking around like a third person observation"): the `scenario` format's world. One
grounded, adult-proportioned person (walk cycle driven by distance, so feet don't slide) on a built street at dawn (shops, lamps,
parked cars; stops from `stops[{x, kind: cafe|bank|home|kiosk|shop, sign}]`, defaults: café x 9, bank 13, home 21, Lightning kiosk 29.5).
The camera `cam[]` is RELATIVE to her (follows as she walks) unless `camAbs`. Note the 9:16 frame is narrow: keep `look` within ~±0.6
of her x or she leaves the frame, and never key a camera move that passes through her (go round, not across). Actions: `walk`
(from → to over walkDur), `jump` (to jumpTo), poses `phone|pay|cup|slump|search|idle`, `face`, phone screens
`pending|paid|locked|zero|bolt|refund` (pending/paid also as a ring over her head), `drop` (12-word card blows into the drain), `arc`
(Lightning arc to the kiosk), `funnel` (payments from every window squeeze through one gate), `sour`, `shutter`, `card`, `pin:<n>` /
`hide:<n>` (labels pinned to 3D points, `rel` to her by default), `label:<n>`, `cam`. Props: from, to, walkDur, jumpTo, face, z,
queue + queueX (people in line), screen, card, pins, tags. First used in `../episodes/2026-11-02-bitcoin-only-money/`.
Added 15 Nov 2026 (internet-down reel): `blackout` (windows, signs and lamps go out building by building; night sky with stars;
`dark0: true` starts dark), phone screens `offline` (NO INTERNET) | `nosee` (NO NEW BLOCKS) | `signed` | `stuck` (NOT SENT) | `sat`
(NEW BLOCK), a wall `dish: [x, y, z]` aimed at a `sat: [x, y, z]` satellite (keep it over the street, z ≈ 1.5, or the façades hide it),
`beam` (cyan beam + glowing block cubes travel down) and `ping` (dish LED blinks, phone → NEW BLOCK). Looking-up shot that frames
satellite, beam and dish: camAbs `{pos: [17.6, 1.0, 6.0], look: [21.6, 7.4, -0.8], fov: 56}` with dish [21.4, 3.5, -1.95], sat [23.6, 12.5, 1.5].

**Trader3D** (2 Nov 2026, the TRUMP-sniper reel): a grounded, adult-proportioned person (Walk3D's build, seated) at a desk at night:
three monitors, keyboard, mouse, mug, desk lamp, office chair, a window onto a city. The screens show `props.screens[state]` =
`{head, big, sub[], tone: accent|good|alert|warm|muted, chart: flat|up|spike|down, feed[]}` (centre: the state; left: a candle chart;
right: a feed list). Generic: any trader / analyst / developer-at-a-desk story. Actions: `type`, `mouse`, `click`, `lean` (leans
back, hands behind head), `idle`, `look` (head turns to +x), `screen:<state>` (all monitors switch, with a flash), `count` (counter
overlay `counter: {from, to, prefix, suffix, y, size, label}`), `card`, `label:<n>`, `hide:<n>`, `cam`. Props: `screen` (start
state), `card`, `tags`, `caption` (e.g. "3D recreation · details: <source>"), `colours`, `lamp`. Cameras (absolute): side, face lit
`{pos: [2.2, 1.42, 1.05], look: [0, 1.06, 0.18], fov: 32}`; over the shoulder, screens readable `{pos: [-0.55, 1.42, -0.85], look:
[0.07, 1.12, 0.99], fov: 31}` (portrait can't fit a whole monitor up close, so read screens over the shoulder); wide `{pos: [2.6,
2.0, -2.2], look: [0, 0.9, 0.4], fov: 34}`. Screen text auto-shrinks to fit; keep `big` under ~16 characters.

**Quantum3D** (2 Nov 2026, quantum-vs-Bitcoin): the `object` format's quantum computer: a generic dilution-refrigerator
"chandelier" (gold stages, rods, looping coax cables, copper heat-exchanger coil, qubit package with a chip facing +z) in a
removable silver can, plus an optional padlock on a pedestal and a frosted cover. No brand. Actions: `open` (can lifts away),
`cool` (lower stages frost, blue glow), `ghost` / `solid` (turns into a cyan wireframe blueprint: "doesn't exist yet"), `chip`
(the chip's `qubits` light up one by one, default 105), `beam` (chip → padlock; stops at the cover if covered), `crack` (shackle
pops, lock turns red, sparks), `cover` (frosted cover drops over the lock), `spin`, `label:<n>`, `hide:<n>`, `cam`. Props:
`opened`, `ghost0`, `lock`, `lockAt` ([1.45, 0.75, 0.6]), `covered`, `cracked`, `qubits`, `tags`, `caption`. Cameras: hero `{pos:
[4.0, 2.0, 5.3], look: [0, 1.2, 0], fov: 38}`; chip `{pos: [0.05, 0.17, 0.92], look: [0, 0.12, 0.16], fov: 30}`; lock `{pos: [2.5,
1.15, 2.7], look: [1.0, 0.62, 0.45], fov: 36}`. First used in `../episodes/2026-11-04-quantum-bitcoin/`.

**Actor3D** (17 Nov 2026, the "genius" skit): real rigged characters with faces (VRM models in `public/models/`, CC0), posed
by named poses, on a coloured studio floor or at a desk with a monitor. Use it wherever a person is on screen.
Props: `actors` `[{id, model, at, yaw, tall, pose, hidden, look}]` (the cast: `suit` = `Bizdude.vrm`, 1.75 m, at the origin;
`stonks` = `StonksReporter.vrm`, 1.6 m, at `[0.46, 0, -0.32]`, yaw -0.18), `set` (`"desk"` | `"studio"`), `mood` (`day` yellow,
`teal`, `pink`, `blue`, `night`, `doom` dark red), `screens` `{[state]: {head, big, sub, tone, chart}}` + `screen` (the monitor;
keep `big` to one short word or number), `cam`, `tags` (add `"raw": true` to keep a tag's own letter case, e.g. an address),
`stamp` `{text, x, y, size, tone, rot}` (a word slammed on screen; put it low, y ≈ 1450, over the monitor's back), `shift`.
Actions, one per beat, `"a+b"` for several on one beat: `<id>:<pose>` (relax, genius, proud, panic, cheer, clap, `jump` =
jumping with his hands clapping over his head, `dance`, type, click, lean, point, shrug, think, facepalm, slump, wave, `beg` =
hands clasped at the chest, `phone` = a phone at his ear, `scroll` = reading a phone held in front of him, `away` = arm out
to his side pointing at the door), `<id>:in` / `<id>:out`, `<id>:look:<deg>`, `<id>:talk:<seconds>` (mouth
moves: use it on a `[id]` line of the script), `screen:<state>`, `mood:<name>`, `stamp`, `shake`, `label:<n>`, `hide:<n>`, `cam`.
Cameras that work (suit at the origin, facing +z):
- face over the monitor `{pos: [0.3, 1.52, 2.35], look: [0, 1.5, 0], fov: 30}`
- both faces `{pos: [0.6, 1.36, 3.15], look: [0.22, 1.42, 0], fov: 38}`
- first person at the screen `{pos: [0, 1.4, 0.07], look: [0, 0.92, 0.82], fov: 74}` with `"shift": 60` (his hands, the keyboard
  and the whole screen; hide the other actor). A landscape monitor can't be read over a shoulder in a vertical frame.
- wide `{pos: [2.0, 1.55, 3.6], look: [0.2, 1.0, 0.25], fov: 40}`
A hat (5 Dec 2026, the western skit): `"hat": {"color", "band", "badge": true}` on an actor puts a wide-brimmed hat on his head (it follows the head bone; `badge` adds a gold star). Avoid the `slump` pose in close-ups with a hat: the brim hides the face.
Always `"moving": true`. Anchor a character's line with `{"word": n}` (from `print_words.py`) when the same word is also
narrated. To add a character, see `public/models/README.md`.
Sound (18 Nov 2026; Edu: "you can add like little sound effects... that'd be quite funny"): any scene can carry
`"sfx": [{"name": "trombone", "beat": 2, "offset": 0.2, "gain": 0.5, "dur": 1.5}]` next to its `props` (`beat` = index into
the scene's beats, or leave it out for the start of the scene; `offset` in seconds; `gain` and `dur` optional, `dur` only for
the looping ones). Names: `boom`, `slam`, `clap` (loops), `applause`, `ding`, `buzzer`, `cash`, `trombone`, `dun`, `whoosh`,
`scratch`, `crickets` (loops), `pop`, `rimshot`, `tick` (loops). In `Actor3D` scenes three are automatic: clapping while an
actor is in `jump` or `clap`, a `boom` on `stamp`, a `pop` on `<id>:in`; `"autoSfx": false` on the scene turns them off.
build_timeline.py prints nothing extra: check `timeline.json` → `sfx` if a sound seems missing. A beat can land after a
word instead of on it, for a gag inside a `[pause]`: `{"word": 41, "at": "end", "plus": 0.3}` (seconds).
Voices can be bent in cast.json (`pitch`, `glide`, `hold`, `drive`, `rasp`, `bite`, `thin`, `gain_db`; see tts_local.py), and a
cast entry with `"file"` plays a recording as its line. The cast's `squeak` is the off-screen "GET OUT!" for the last word
(the recording Edu supplied, `sfx/getout.mp3` on the media branch), `[squeak] GET OUT!`, after which the reel cuts dead
(`"tail": 0.3`). Nobody on screen says it: no `talk` and no pointing in that scene, just `shake`.
The `away` pose (an arm straight out to the side, pointing at the door) is for other moments: keep about a metre of room on that
side of the frame (e.g. cam `{pos: [0.3, 1.2, 6.6], look: [-0.05, 0.95, 0], fov: 30}` with him at x −0.4 and Stonks at 0.7).
A place for each story (18 Nov 2026; Edu: "something like a movie kind of thing"): don't shoot every skit in the yellow desk room.
- `"backdrop": "sky"` takes the back wall away: the floor runs to a horizon under a sky in the mood's colour, with stars and
  a moon when the mood is `night` or `doom`. Use it for anything outdoors (a street at night, a field, the sea floor in `blue`).
- `"props"`: set dressing from simple solids, `[{shape, at, size, color, rot, glow}]`. `shape`: `box` (size `[w, h, d]`),
  `cyl` (`[radius, height]`), `ball` (`[radius]`), `cone` (`[radius, height]`), `plane` (`[w, h]`, facing +z). `at` is the
  centre of the solid in metres (floor y = 0, so a 0.9 m high box stands at y 0.45); `rot` in degrees; `"glow": 1` makes it
  shine in its own colour (a lamp, a moon, a screen, fire). Build each thing from two to six solids and check the QA still:
  a market stall = a 1.5 × 0.9 × 0.55 box, a 1.8 × 0.1 × 1.0 red box 2.15 m up, two thin `cyl` poles; a campfire = a low dark
  `cyl` with an orange glowing `cone`; a judge's bench = a 2.2 × 1.7 × 0.5 box with a darker slab on top and the judge
  standing on a 0.55 m box behind it; a popcorn tin = a 0.16 × 0.3 `cyl` with a darker lid; a bed, a bin, a door, a safe.
  Keep props off the actors' spots, and behind or beside them rather than between them and the camera.
- Shots that work without the desk: full body `{pos: [0.6, 1.15, 4.7], look: [0, 0.9, 0], fov: 28}`; waist up
  `{pos: [0.5, 1.42, 2.5], look: [0, 1.28, 0], fov: 28}`; two people and their place, wide `{pos: [1.4, 1.5, 6.2],
  look: [0.2, 1.0, 0], fov: 34}` with the actors about 1.2 m apart, turned towards each other (`yaw` ±0.5).
- `jump` and `dance` need a full-body or wide shot (his feet leave the floor), and an actor who is not behind the desk.
- Text budget for a skit: at most 8 tags and 2 stamps in the whole reel, three words each (script-guide "Skits").

### v1 (dark-only cards, still available)
Stat, Steps, Compare, Terminal, Window, Diagram, Chart, Image.

## Adding a component
Create it in `src/scenes/`, register it in `src/scenes/index.ts`, take `({props, beats, durationInFrames})`,
read colours from `usePal()`, and drive reveals from `useReveal(beats, i)` / `revealFrame(beats, i)`.
Keep it in the template so later episodes can reuse it.

**Seed3D** (Wallet3D.tsx, 30 Oct 2026): a cream recovery-phrase card (12 numbered example BIP-39 words, "example words · not a
real wallet") on a walnut desk, a generic unbranded hardware wallet, an optional wall of 2,048 word tiles. Actions: `card`,
`write`, `glow`, `key` (gold key rises from the card), `wall`, `pick` (12 tiles fly onto the card), `device`, `restore`
(screen → "Wallet restored"), `copy` (the words lift off and fly away red), `two` (a second copy slides out), `label:<n>`, `cam`.
Props: `words`, `title`, `device`, `blank`, `wordsLit`. Whole card + device: cam ≈ `{pos: [0.47, 7.6, 7.2], look: [0.47, 0, 0.3], fov: 34}`.
**Letter3D**: a generic scam letter (IMPORTANT NOTICE, grey text, QR code, red box, hologram seal; no brand) in an envelope, and
a phone with a fake "Verify your wallet" page. Actions: `arrive`, `open`, `qr`, `deadline` (red stamp), `site`, `type`, `steal`,
`label:<n>`, `cam`. Props: `deadline` + `deadlineLabel` (only what the real letter said: a reviewer failed an invented
"IN 7 DAYS"), `opened`, `phone`. Always `caption: "Recreation"`. Tags over light objects: add `"pill": true` (dark backing; any 3D tag).
Character3D also takes `item: "letter"` (with `hold`) to hold a sheet of paper instead of a drive.

**AddressMatch** (3 Nov 2026, address-poisoning reel): two crypto addresses, one under the other, typed out character by
character (split over two lines, big mono), then the matching ends light up green and the different middle goes red.
Beats: [first address types in, second types in, ends glow (+ `endLabel` pill), middle marked (+ `midLabel` pill)].
Props: `a` / `b` `{label, text, tone: good|alert|accent|muted}`, `start` (matching chars after the prefix, 3), `end` (4),
`prefix` ("0x"), `split` (chars per line, 21), `size` (52). Use only real addresses from the explorer, never invented ones.
Quote also takes `stampTop` (stage y, default 600) so the stamp can sit below a long card instead of over its text.

**CoinSwarm** (4 Nov 2026, meme-coin reel): a crowd of coins that pops into existence, then mostly dies. With `names` it's a board
of labelled tiles (real coin names only, from a source); without, cols × rows glowing dots (e.g. 25×28 = 700 dots, 1 dot = 10,000
coins). `actions[i]` on beat i: `spawn` (random fast pop-in, counter starts), `count` (counter lands), `die` (all but `keep` go grey
and sink), `keep` (green `keepLabel` pill), `you` (tile `youIndex` turns red with `youLabel`), `label:<n>`. Props: cols, rows, names,
keep (count or index list), counter {to, prefix, suffix, label}, title, labels [{text, tone}], tone, formed (start spawned).
**HypeCurve** (4 Nov 2026): a hype cycle as a diagram, not data (say so in `note`): a queue of buyer dots walks in and the price line
climbs; `stop` empties the queue (`stopLabel`, e.g. "new buyers: 0"); `fall` plunges the line red. Actions `rise`, `stop`, `fall`,
`label:<n>`; props priceLabel, buyersLabel, stopLabel, note, labels [{text, x, y, tone}], risen.

**PegLoop** (13 Nov 2026, Terra/Luna reel): an algorithmic stablecoin's swap loop as a 2D machine: the stablecoin coin (left,
price tag), a SWAP box with a dashed loop arrow, the second coin (right, price tag), and (with `supply`) a dot field of the second
coin's supply that multiplies. Actions: `swap` (one token rides through and comes out as new LUNA), `dip` (tag flips to `dipText`,
red), `arb` (a token trip, tag flips back to `ustText` green, "+2¢ profit"), `run` (a stream pours through, arrows red, supply dots
multiply, tag flips to `runUstText`), `crash` (LUNA tag flips to `lunaToText`), `supply` (stamp `supply.text`), `label:<n>`.
Props: stable, other, ustText, ustTone, dipText, runUstText, lunaText, lunaToText, swapText, supply {text, label}, labels, note, ran.
Prices are tag flips between sourced values, never counters with in-between numbers. Max 3 scenes (e.g. mechanism / dip / run).
Voice respelling: `tts_local.py … --say episodes/<id>/say.json` with `{"UST": "U S T", "Do": "Doh"}` changes only what the voice
says; captions keep the written words (Kokoro read "UST" as "ust" and "USDC" as "usdk").

**CoinStacks** (17 Nov 2026, who-holds-bitcoin reel): "who owns how much" as piles of gold coins side by side, to scale (one coin =
`unit`, e.g. 50,000 BTC). Actions on beats: `add:<k>` (stack k builds coin by coin, number above + name/sub below), `hi:<k>` /
`all` (spotlight), `cust:<k>` (coins above `own` turn blue: "customers' coins"), `move:<k>` (top `moveCount` coins fly into a
"your wallet" slot, `wallet {x, label}`), `beat:<k>` (top coin bounces), `label:<n>`. Props: stacks [{label, sub, value, display,
tone, est, own}], unit, built (indices already standing, for continuity across scenes), title, labels [{text, tone, y}], maxCoins.
Define the stacks once in `defs` and reuse. 5 stacks is the max before bottom labels crowd (reviewer note); counts are sourced
display values, never in-between numbers.
