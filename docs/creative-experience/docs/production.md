# Production & Export

Naming grammar, format matrix and delivery rules — mirrors board `PX · Production & Export` (PaE).

## Naming grammar

```
CRV · <CLASS> · <NUM> · <ROLE> · <WxH> · <vN>
```

| Segment | Values |
|---|---|
| `CRV` | brand scope — always first |
| class | `ATM` `WP` `LS` `TK` `EV` `SO` `EN` `OB` `DA` `MI` `LAB` |
| number | `001–012` collection or study number |
| role | `MASTER` `VAR` `ADAPT` `PLATE` |
| size | pixel dimensions |
| version | `vN` — concepts stay `v1` |

Example: `CRV.ATM.001.MASTER.3840x2160.v1.png`

## Format matrix

| Class | Master | Screen | Print | Notes |
|---|---|---|---|---|
| ATM atmosphere | 3840×2160 PNG | any ratio | A1 plate | preset name = ID |
| WP wallpaper | 3840×2160 PNG | 10 device sizes | — | adaptation sheet per family |
| LS living screen | per-venue px | still + loop | — | 30 s ambient loops |
| TK ticket / pass | 180×60 mm | 1080×1920 | 600 gsm card | foil + numbered edition |
| EV event suite | A3 poster | 9:16 + 16:9 | A3 + totems | 4 families |
| SO social tile | 1080×1080 | 1:1 / 9:16 | — | dusk register only |
| EN spatial | elevation PDF | — | elevation | concept scale |
| OB objects | spec sheet | — | production | vendor handoff |
| DA study | 4096×2988 PNG | 4K frame | pigment print | edition of 100 |
| MI motion spec | storyboard | MP4 5 s | — | easing tables |

## Delivery rules

- Masters ship as lossless PNG-24 (or the native shader recipe inside the Paper file).
- Loops ship as 30 s seamless MP4 / WebM, ambience tier only.
- Print ships PDF/X-4, 300 ppi, tonal range checked on proof.
- Screens ship 1×/2× PNG + live shader recipe for signage players.
- Every deliverable lists its atmosphere preset in the manifest.
- Color: sRGB screen / FOGRA51 proof. Warm channel only — no cyan or navy.

## Proposed print treatments (tickets & passes)

gold foil · emboss/deboss wordmark · soft-touch laminate · translucent vellum (collector) · 600 gsm textured cardstock · marigold metallic edge ink · perforated keepsake stub · stamped editions 001–100 logged in manifest.

---

# Part II — Creative Agency Toolkit (v2.0)

## Key-visual naming grammar

`CRV·ATM·KV{nn}·{W×H}·v{#}` — one master KV, never per-platform redesigns.
Recompose for ratio; keep safe area at 8% of shortest edge. Example: `CRV·ATM·KV01·1080x1350·v2`.

| ID | Class | Boards | Notes |
|---|---|---|---|
| CE | creative direction | 15 · Creative Exploration | 6 named territories; pick per campaign |
| SO | social design | 16 · Social Studio | half-scale tiles export @2x to production size |
| CR | carousel system | 16 · Social Studio | cover + interior card masters |
| MO | motion concept | 17 · Motion Studio | storyboard = handoff spec; speed per motion matrix |
| VD | video sequence | 18 · Video Production | time-coded filmstrips; EC-01→03 end cards shared |
| AD | ad creative / campaign | 19 · Advertising | 15 KVs across 10 campaign types |
| WB | web/digital graphic | 20 · Website & Digital | ambient bgs use live shader recipes |
| PMK | product marketing | 21 · Product Marketing | messaging house governs all copy hierarchy |
| XL | lab experiment | 22 · Laboratory | 20 compositions; promote winners to AL |
| BG / EL | library element | 23 · Asset Library | 30 modular elements; tile size arbitrary |
| XP | export-ready | 24 · Export Sheet | KV masters in all 9 production dims |

## Toolkit production matrix

| Output | Dimension | Format |
|---|---|---|
| Square social | 1080×1080 | PNG / WebP @2× |
| Portrait social | 1080×1350 | PNG / WebP @2× |
| Story / Reel / TikTok | 1080×1920 | PNG still / MP4 9:16 |
| LinkedIn banner | 1584×396 | PNG @2× |
| Social sharing / OG | 1200×630 | PNG |
| Digital ad | 1200×628 | PNG / WebP |
| Landscape video | 1920×1080 | MP4 / WebM |
| YT thumbnail | 1280×720 | PNG @2× |
| 4K master | 3840×2160 | PNG sequence / ProRes |

## Motion handoff

Paper boards carry keyframes as filmstrip frames + spec chips. Implementation targets:
CSS/Web Animations for UI moments; the native `paper:shaders/*` recipes for ambient
fields (speed 0.18–0.4 loops); After Effects / Rive for kinetics and stingers;
Lottie JSON for loaders (MO-06). Easing vocabulary is fixed in MO-01 — no ad-hoc curves.

---

# Part III — Craft Expansion (v3.0) & SEEN (v4.0)

## Family register (IDX-02 grammar)

Every asset names as `[FAMILY]-[NN]` inside its page; families are unique across the file.

| ID | Class | Boards | Notes |
|---|---|---|---|
| CAP / VFX / GEN | capability & rendering | 32 · Rendering Lab | technique register + generative systems spec |
| SIG | visual signature | 33 · Visual Signatures | 15 elements × 4 interpretations; cite as `SIG-nn` |
| TYP | typography | 34 · Typography Lab | system, treatments, lockups |
| MAT | material | 35 · Material Lab | 15-material register + MAT-04 Register II `MAT-[NNN]-[FIN]` (016→035) |
| PKG | packaging | 36 · Packaging Studio | boxes, editions, objects |
| ~~OUT~~ | outdoor / urban | ~~37~~ — removed batch 12 | page retired — invented surface |
| ~~EXH~~ | exhibition | ~~38~~ — removed batch 12 | page retired — invented surface |
| CIM | city file | 39 · Cities in Motion | 12 cities, fixed film grammar |
| ~~BCT~~ | broadcast package | ~~40~~ — removed batch 12 | page retired — invented surface |
| DRP | seasonal drop | 41 · Seasonal Drops | 12 monthly drops + artifacts |
| MOT / MC | motion component | 42 · Motion Library | MC-001→008 reusable components + MOT-05 eighteen-family behavior register `MOT-[FAM]-NNN-[DUR]ms` |
| ~~COM~~ | commercial experience | ~~43~~ — removed batch 12 | page retired — invented surface |
| IDX | index | 44 · Discovery Index | master index + naming grammar |
| SPN | SEEN promo | 45 · Brand Promo | key art, campaign posters, teasers, seed system |
| SPX | SEEN experimental | 46 · Experimental Lab | eye forms, trilingual type, seed posters, motion/listening |
| SEED | SEEN story-seed | 45 · Make a SEEN | `SEED-[FEELING][FORM]-[LANG]-[NN]` (feeling × form × language) |
| EDT | editorial | 52 · Editorial | annual journal + newsletter |
| ~~POD~~ | podcast | ~~53~~ — removed batch 12 | page retired — invented surface |
| ~~CMY~~ | community | ~~54~~ — removed batch 12 | page retired — invented surface |
| ~~FLM~~ | film | ~~55~~ — removed batch 12 | page retired — invented surface |
| SHF | short-form video | 56 · Short-Form | 9:16 formats + grammar |
| ~~BRD~~ | broadcast network | ~~57~~ — removed batch 12 | page retired — invented surface |
| WPU | wallpaper universe | 58 · Universe Map | 16 families; `ATM-FAMILY-NNN-DEVICE-MODE` |
| SWC / CHR | wallpaper collection | 59 · Collections | 15 families + CHR-01→15 chromatic studies |
| MWS / WP | mobile wallpaper | 60 · Mobile Studio | rules + true-size 1290×2796 lock/home pairs; `WP-[FAMILY]-[NNN]` drops |
| WAS | wearable art | 61 · Wearable Studio | 12-face register + WP-SIG/WP-ATM faces; every face ships an AOD dimmed twin |
| DWS | desktop wallpaper | 62 · Desktop Studio | 4K/ultrawide/MacBook masters, notch-safe |
| TSS | tablet & spatial | 63 · Tablet & Spatial | orientation pairs + parallax environment plates |
| LSC / SCR / LSS | living screens | 64 · Motion Editions | SCR-01→15; ambient/slow/marathon loops + burn-in rules; LSS live studies |
| DDL / GEN | dynamic digital art | 65 · Art Lab | seed→ship pipeline; `GEN-[NAME]-[NNN]-LIVE` |
| CIE | internal editions | 66 · Internal Editions | weekly quiet drop → founder editions |
| SDE / DES | SEEN digital editions | 67–68 | edition system, storefront, drops, licensing |
| STL | sticker lab | 69–72 | kiss-cut sheets 01–03, patches, materials, packs |
| CHU / COL / FILM / CLP / SHT | character universe | 73–76 | The Fifteen, Ember bible, shorts slate, collectibles, usage law; CHU-08 sheets, CLP loops, SHT shorts |
| SNK | SANKOFA journal | 77–80 | A5 96pp quarterly; identity, covers 001–009, flatplan, Issue 002 spreads, digital/podcast |
| BHM | black history month | 81 | campaign key art, sticker/badge pack, pattern/material studies, motion + live shaders |
| PAT / GEO / ORG / HER / EXP | pattern laboratory | 82 | four-family register + production spec; `PAT-[FAM]-[NNN]` + Register III `PAT-[GEO\|ORG\|GEN\|ARC\|EDT\|INT\|OPT\|EXP]-NNN` |
| WPT | word pattern laboratory | 82 | `WPT-[REP\|RAD\|INT\|LAY\|DIS\|MSK\|MOD\|KIN\|CIR\|GEN\|SCL\|ANM]-NNN` |
| TEX / SUR | texture laboratory | 83 | 8-surface register + G1–G4 grain ladder; `TEX-SUR-NNN-[G]` + Register II TEX-SUR-009→024 |
| FRM | form laboratory | 84 | 7-form register + F1–F4 scale; `FRM-NNN-[F]-[PALETTE]` |
| LGT | light laboratory | 85 | 7-light register + shadow chart; strobe banned |
| BSSC | sub-brand | 86 | Bese Saka mark, palette, `BSSC-[SOC\|EVT\|BHM27\|MOT\|WRD\|PAT]-[NNN]` · materials `BSSC-MT-[NNN]-[FIN]` · live fields `BSSC-LSS-[NN]` |
| VRS | VERSE creative studio | 87 | editions `VRS-ED-[H\|G]-[NNN]` · textiles `VRS-PAT-[NNN]` · labels `VRS-LBL-[TYPE]-[NN]` · spec `VRS-SPC-[NNN]` · technical `VRS-TEC-[NNN]` · field notes `VRS-FN-[NNN]` · worlds `VRS-WLD-[NAME]-[NN]` · objects `VRS-[ACC\|FTW\|OBJ]-[NN]` · embroidery `VRS-EMB-[NN]` · films `VRS-FLM-[NNN]` |
| SCN | SEEN content universe | 88 | rebuilt batch 12 — app-true boards sourced from `seen-v1`: screen matrix (33 routes, `routes.ts`) · tokens (`seen-tokens.css`) · type (Fraunces/Inter/mono) · core tabs · story experience (preview→chapter→player) · 12-world catalogue (`storyDatabase.ts`) · creator pipeline · funding & collections · onboarding & governance |
| STU / WEB | studio kit & website assets | 91 | docs `STU-[REEL\|CAP\|PRP\|PTN\|RPT\|HND]-[NN]` · site assets `WEB-[CRV\|VRS\|SCN]-[TYPE]-[NN]` |
| SCH | SEEN character & register | 89 | eye `SCH-EYE-[STATE]-[NN]` (010–060) · motion `SCH-[GRT\|LST\|RDG\|CRU\|CLB\|BLK]` · screen register (33 routes, source routes.ts) |
| CBM / CAMP / IDT | cross-brand motion & campaigns | 90 | `[BRAND]-MOT-[NAME]` · `[BRAND]-IDT-[NNN]` · `CAMP-[NAME]-[BRAND]-[NN]` · The Year `YR-[MM]-[BRAND]-[NN]` |
| EXP | experimental collections | 92 | `EXP-[NN]-[NAME]-[NNN]` · 30-territory register · ≥4 concepts = established |

## Part VI production notes

- Wallpaper masters name as `ATM-FAMILY-NNN-DEVICE-MODE` (e.g. `ATM-EMBER-001-MOBILE-LOCK`); every mobile pair ships lock + home together.
- Watch faces ship true-size 410×502 with the AOD dimmed twin; desktop masters tier 4K → 3440×1440 → 2880×1800.
- Screensavers follow `SCR-[NN]-[DEVICE]-[DURATION]`; marathon loops ≥ 10 min for OLED/burn-in safety.
- Stickers ship as kiss-cut sheets (STL-02→04), patch/crest worlds (STL-05), or premium material editions (STL-07); animated variants stay in the digital tray (STL-06).
- Characters are non-verbal by law — no speech, mascot duty, costumes, forced crossovers, or reaction bait (CHU-07).
- SANKOFA is a 96-page A5 quarterly on 300gsm cover stock; covers are single-field artworks (SNK-04). Digital runs through the reading room (SNK-07); audio through 'the margin' podcast (SNK-08).
- Black History Month ships in an exhibition register — plates, names, numbers — in the warm palette only (no corporate Pan-African recolor). Families: `BHM-P-[NN]` posters, `BHM-S-[NN]` stickers (inherits Sticker Lab production law), `BHM-PT-[NN]` patterns, `BHM-MT-[NN]` materials, `BHM-BM-[NN]` motion/shaders. Patterns are inspired-by studies, not reproductions — cultural review required before production. Foil finishes in gold only.
- Festival and heritage studies boards (FEST-04, CH-02) name as `FPT-[NN]` / `FSH-[NN]` and `HPT-[NN]` / `HMT-[NN]` / `HSH-[NN]`; live shader studies follow the `GEN-*-LIVE` convention.
- v5.1 wallpaper families name as `WP-[FAMILY]-[NNN]-[SURFACE]`: WP-SIG-ORB/WEAVE/PORTAL, WP-CHAR-EMBER/DRIFT, WP-ATM-FIELD/MERIDIAN, WP-BHM-COIL. Mobile ships lock+home pairs, watch ships AOD twins, per MWS/WAS law. WP-ART-[NN] is the artist-series master register (page 02).
- v5.1 character & motion program: `CLP-[NN]` loop grammar (MO-07), `SHT-[NN]` character shorts (VD-06), `MIF-[NN]` ambient motion fields (MI-03), `LSS-[NN]` live screensaver studies (LSC-03), `CHU-08` The Fifteen sheets I–V, `MOT-03` loop components. Continuation boards keep their page families: SO-10, WB-05, TK-09, EV-08, MB-03, CO-02, EN-08, OB-08, LS-13, LAB-06, CC-02, VFX-03 (VFX-09→12).
- v5.2 continuation boards keep their page families: TK-10 (event access), MB-04 (member digital IDs), EV-09 (event screens), SO-11 (Instagram display), MAT-03 (finish register FIN-001→007), MOT-04 (motion behavior register — EMBER-EASE, SETTLE-BACK, AMBIENT-DRIFT, PULSE-1HZ).
- v5.2 laboratory registers are foundational specimens, not exhaustive counts: patterns name as `PAT-[GEO|ORG|GEN|HER|EXP]-NNN`; textures as `TEX-SUR-NNN-[G1-G4]`; forms as `FRM-NNN-[F1-F4]-[PALETTE]`; motion variants as `MOT-[FAM]-NNN-[DUR]ms`. Each register is designed to grow — new specimens append to the family's open numbering, never renumber.
- Heritage patterns (PAT-03, BSSC-PAT) are inspired-by studies governed by the heritage protocol: source cited, reuse tiered (open / attributed / restricted), cultural review required before production. Not reproductions.
- BSSC sub-brand ships in its own warm register — Kola Gold `#DAA710`, Ember `#7F3A1C`, Root `#2B1112`, Canopy `#504F26`, Sage `#CACEA5`, Bone `#EDE4D6` — alongside (not inside) the 68-token set. The Bese Saka four-nut mark is fixed-construction; lockups never re-space the nuts. Families: `BSSC-PAT-`, `BSSC-MOT-`, `BSSC-SOC-`, `BSSC-EVT-`, `BSSC-BHM27-`, `BSSC-WRD-`.
- v5.3 cross-brand expansion (pages 87–91) keeps three distinct personalities: CREOVA memory/light/rhythm (Ember Signal-led), VERSE fold/weave/transform (cloth palette Bone `#EDE4D6`, Canvas, Unbleached, Ink, Ember, Canopy; Kola Gold reserved), SEEN open/listen/reveal (Nightsky + feeling-colour iris). Shared motion infrastructure (EMBER-EASE, SETTLE-BACK, AMBIENT-DRIFT, PULSE-1HZ) is brand-agnostic; language registers are brand-specific.
- VERSE production law (page 87): no spec card may show unverified claims — "IN DEVELOPMENT" status where unverified; Guest Editions are co-authored and not open-call; `VRS-ED-[H|G]-[NNN]` for editions. Speculative garment concepts are never presented as existing inventory; no commerce, preorder or release announcement without approval and verified readiness.
- SEEN content law (page 88): every story title, creator name, episode number and reader reference is SAMPLE until commissioned/published — covers mark it on-board. App Store artwork is prepared, not published; "download" claims wait for a verified build. Creator invitations are named 1:1 sends, HELD until approved.
- SEEN character (page 89): the eye mark (horizontal almond + pupil disc) is extended from the existing brand vocabulary — the S.E.E.N invocation glow stays protected and unchanged; green glow is reserved for entry states only. One eye only, never paired, never a face or robot. Distinct from the proposed CREOVA Sankofa figure and the character-universe Fifteen.
- SEEN screen preservation (SCH-03): all 33 implemented routes from `src/app/navigation/routes.ts` are registered, none recreated as new product screens. Refinements are documented as existing → issue → proposal (R-01→R-04) and none are implemented without review.
- Cross-brand campaigns (CBM-03) are proposed registers, not activations: each generates channel- and brand-specific artwork — no identical asset repeated across brands. BHM27 and "The Future Has Roots" share a calendar but keep separate visual languages; activation requires explicit approval.
- Live-study extension (v5.3+): BSSC-07→10 append to page 86 in the BSSC register — `BSSC-PAT-007→012` continue the open numbering, `BSSC-MT-[NNN]-[FIN]` mirrors MAT-03 finish grammar, `BSSC-LSS-01→06` marathon loops inherit LSC-02 law. LSC-04 cross-brand fields (LSS-04 Unfurl/VERSE, LSS-05 Iris/SEEN, LSS-06 Root/FHR), LSC-05 seasonal quarter masters (LSS-07 Thaw, LSS-08 High Sun, LSS-09 Weave Home, LSS-10 Hearth) and VFX-04/05 shader fields (`GEN-WEAVE/IRIS/SEED/CANOPY/ROOT/MERIDIAN/MENTOR/COLUMN/BLOOM/THAW/SOLSTICE/HEARTH-[NNN]-LIVE`) carry a shared uniform contract — u_time wrapped to loop length, per-instance seed, brand token palette, ambient speed band 0.18–0.4, ≤8% brightness drift, reducedMotion serves a static first frame. All loops are styleframes + spec in Paper; playable renders are external items.
- The Year (CBM-04): the 52-week community programme names `YR-[MM]-[BRAND]-[NN]` — twelve monthly themes (Threshold, Roots, Craft, Voices, Earth, Light, Exchange, Harvest, Return, Archive, Warmth, Reflection) under quarterly rhythms GATHER/SHARE/BUILD/REMEMBER. Each month ships a fixed kit (poster, ident, prompt cards, LSS display loop, downloadable, event kit) with channel-specific crops — no identical cross-posted assets. Every month is PROPOSED until approved; a lead brand owns each register; heritage months follow the cultural review protocol; quarterly Field Notes review + community report card.
- Studio & website creative (page 91): client-facing docs name `STU-[REEL|CAP|PRP|PTN|RPT|HND]-[NN]` — Field note numbering, Nightsky ground, numbered register, A4 print + 16:9 screen masters, licensing ladder preview/client/exclusive. Concept work is labelled CONCEPT and never enters client documents. Site assets name `WEB-[CRV|VRS|SCN]-[TYPE]-[NN]` in desktop+mobile art-direction pairs — AVIF/WebP masters, motion fields serve a static first frame, alt-text spec ships with every asset, no style swaps on functioning pages.
- v5.4 Creative OS expansion wave: register boards append — never renumber. PAT-06 adds 40 specimens to open family numbering (GEO-009→013, ORG-004→008, GEN-005→007, ARC-001→003, EDT-001→002, INT-001→003, OPT-001→005, EXP-005→009). WPT-01 opens the word-pattern register `WPT-[FAM]-NNN` (12 families REP→ANM). MAT-04 adds MAT-016→035 under the `MAT-[NNN]-[FIN]` grammar; every material study ships swatch + macro + finish variants + lighting pair + motion spec + application note. TEX-03 adds TEX-SUR-009→024; heritage-adjacent textures inherit the PAT-03 review protocol; overlay opacity ceiling 40% on photography.
- MOT-05 (page 42) is the canonical 18-family behavior register: Breathe, Morph, Fold, Weave, Pulse, Orbit, Bloom, Fragment, Assemble, Flow, Illuminate, Refract, Evolve, Echo, Resonate, Drift, Magnetic, Unfold — each `MOT-[FAM]-NNN-[DUR]ms` on EMBER-EASE/SETTLE-BACK. Brand verb assignment: CREOVA Illuminate/Orbit/Echo/Drift, VERSE Fold/Weave/Unfold/Flow, SEEN Breathe/Refract/Resonate/Morph, BSSC Bloom/Assemble/Weave/Pulse, SANKOFA Illuminate/Fragment/Unfold. A family counts established at ≥3 experiments (one ambient loop, one transition, one hero). Styleframes/specs are not playable videos — playable output is external render or verified Paper-native animation, marked per asset.
- Experimental Collections (page 92): territories name `EXP-[NN]-[NAME]-[NNN]`; a collection counts established at ≥4 distinct authored concepts (not recolours). Successful concepts graduate to independent masters before translation into posters, patterns, materials, wallpapers, stickers, loops, editorial. Heritage-adjacent territories (Liquid Heritage, African Futures, Future Folklore) follow the PAT-03 cultural review protocol — inspired-by, source cited, review before production.
- BSSC laboratory extension (v5.4 wave 2): BSSC-11/12/13 append to page 86 — motion studies `BSSC-MOT-007→014` and idents `BSSC-IDT-[NNN]` under MOT-05 assigned verbs (Bloom/Assemble/Weave/Pulse); patterns `BSSC-PAT-013→018` continue open numbering with the 1024×1024 seamless-tile spec; word patterns `BSSC-WRD-007→012`; materials `BSSC-MT-009→016` restrict BSSC to warm metals (brass/bronze/ochre family — no chrome/silver). The Bese Saka mark is fixed-construction: motion may assemble/dissolve around it but never deforms the four-nut geometry. All BSSC lab artwork stays PROPOSED — not institutionally approved.
- LAB-07 (page 11) opens the interaction register II: `INT-[NN]` concepts continue INT-01→06 with event taxonomy (cursor, scroll, audio, tilt, hover, drag, keyboard, multi-touch, proximity, long-press) and a shared IDLE/HOVER/ACTIVE/RELEASE state map. AL-05 (page 23) extends reusable components EL-31→40: each new element ships a prop grammar (colour, scale, density, seed, speed, easing, aspect) consistent with §10 of the expansion brief. XL-26→30 (page 22) are territory studies — styleframes + spec only; each names its MOT-05 verb and EXP-territory lineage so later renders can trace the spec.
- v5.4 gap pass (wave 3): STL-09 (page 69) opens Pack III `STL-P[PACK]-[NNN]` — each cell is one independent die-cut; the dashed ring marks kiss-cut intent, not a production dieline. MWS-09/WAS-05 enforce device law: mobile masters 1440×3200 with top-200px safe margin and lock/home pairing; watch faces 410×502 with time-as-hero and AOD ≤8% luminance variants. LGT-03 `LGT-[TYPE]-[NNN]` keeps light as subject on black ground — warm sources only, 7FB5C4 as the sole counterlight. SO-12 carousel systems require cover + arc + CTA (single posts don't count as systems); SEEN titles stay SAMPLE, BSSC stays PROPOSED. MTX-01 `MTX-[NNN]` films are continuous single-transformations — macro lens, no scene cuts, external render; keyframe strips are the deliverable.

- v5.4 gap pass II (wave 4): sticker packs extend `STL-P[PACK]-[NNN]` — word chips quote authored brand language only (never stock quotes), and the ANIM tray `ANIM-[NN]` is Lottie-spec level, not playable output. Desktop masters 3840×2160 enforce dock-safe bottom-120px and menu-bar top-40px calm zones; centre of frame stays icon-legible. Tablet masters 2048×2732 are portrait-lead — landscape derives by recompose, never crop. TYP-04 treatments name their mechanism (stack, echo, decay, constellation) — distortion never drops below AA readability at use size. TEX-04 heritage-adjacent surfaces carry the asterisk + PAT-03 protocol. SCN-07 creator names are fictional SAMPLE data — swapped before publish.
- v5.4 gap pass III (wave 5): WPT-02 `WPT-[BRAND]-[FAM]-[NNN]` uses authored brand copy only — proverbs, creeds, atmosphere names, invite lines; pattern = structure + voice, never filler text. MAT-05 `MAT-[NNN]-[FIN]` ships warm + cool lighting pairs; cool metals (chrome/titanium/gunmetal) are CREOVA-only, BSSC draws the warm-metal family (brass/bronze/gold). STL-12 ANIM specs: 24fps base, JSON-annotated keyframes, shape layers only — loops land exactly on frame 1, bounce/rubber-band easings banned. MOT-06 `MCP-[NNN]` presets are one verb each with named knobs (speed, duration, easing, seed); seed-capable presets declare `seed` explicitly. WAS-06 face+AOD pairs share composition at ≤8% AOD luminance; complication corners stay empty. DWS-06 ultrawide 3440×1440 motifs sweep left→right (edges may carry density); MacBook 2560×1600 keeps the 24px notch band clear, centre-calm. LGT-04 `LGT-INT/SHD-[NNN]` maps input to a light property (origin, angle, warmth) never to content; shader studies name their uniforms — a spec without a uniform map is not a shader study.

## SEEN production notes

- SEEN palette lives alongside (not inside) the 68-token set: Nightsky `#0A0505`, Ember Signal `#DAA710`, Iris Rust `#7F3A1C`, Parchment `#EDE4D6`, Lens Moss `#CACEA5`, Alert Slate `#342F1F`.
- Scope: promo + experimental creative on pages 45–56, aligned to seen.creova.one — the invite-only trilingual (EN/FR/ES) story community, Beta January 2027. Page 88 is the exception: since Batch 12 it is the product-true register — screens, tokens, type, catalogue and flows sourced 1:1 from the shipped app (`seen-v1`: `src/app/navigation/routes.ts`, `src/styles/seen-tokens.css`, `src/app/data/storyDatabase.ts`). The 33 routes are also indexed for reference on SCH-03, page 89.
- Voice: "You're seen." hero line; Field note/001 labels; honest numbered editorial register — no hype adjectives.
- Story-seeds name as `SEED-[FEELING][FORM]-[LANG]-[NN]` (9 feelings × 3 forms × 3 languages = 27 combinations).
- Motion concepts (SPN-FILM-01→03, SPN-LOOP-01) are frame studies — playable loops require external render (Remotion/Rive); no playable video claimed.
- ~~BRD inherits BCT's broadcast package~~ — both pages retired in batch 12; MC-001→008 idents remain on page 42.

- v5.4 mixed media (wave 6): XL registers on page 22 are artwork-first boards — full-bleed cells, family key footer, captions as `XL-[NN] · NAME — technique`, never spec cards. Mosaic/collage pieces must read hand-assembled (torn edges, rotated sheets, stitch dashes); shader stills log seeds/uniforms for external render and are never counted as playable. SXL pieces inherit SEEN law — moss palette, SAMPLE artwork, no app screens. EXP-03 territory seeds mark `EXP-[TERR]-[NN]` study-level; Future Folklore glyphs are new inventions, never claimed heritage marks.

- v5.4 gap pass IV (wave 7): sticker mega sheets `STL-P[PACK]-[NNN]` scale to 30 cells — each cell stays one independent die-cut; kiss-cut intent rings never become production dielines. MAT-06 organic entries `MAT-[NNN]` are real-world texture studies; entries marked * (BIO-LUM, MEMORY ALLOY, AEROGEL) are speculative — study-level, never presented as producible. PAT-07 `PAT-TILE-[NNN]` ships 1024² masters + mono overlay + transparent variant; a tile only counts when the 3×3 repeat proof shows clean edge continuity. MWS-10 atmosphere masters are authored as lock/home pairs — lock carries horizon drama, home is the same seed ≤40% energy; top-200px clock margin and bottom-280px dock calm are law. EXP-04 seeds four territories — Emotional Weather avoids literal iconography, museum labels never name real institutions. LGT-05 environment studies keep sources plausible (sun, candle, moon, hearth — no neon, no strobe); blue stays counterlight ≤30%. SO-15 BHM register: warm palette only, heritage patterns reviewed, quotes stay authored. SCN-08 `SCN-ILL-[NNN]` chapter art is one illustration per turning point — never a UI frame. XL-71→94 shader stills continue the seed/uniform log; layout law — Paper frames can crush flexible footers on tall grids, so footers use fixed heights.
- v5.4 gap pass V (wave 8): layout audit — board density is part of acceptance; a filled artboard leaving >30% dead space fails verification the same as a placeholder. Device panels (phone/watch) stretch to the sheet's inner height. Tile proof panels must fit inside their cells: 3×proof-square + 2×gap + 2×padding ≤ cell inner box. Carousel slides fill the row band, never top-aligned stubs. Footer law reaffirmed: fixed heights on tall grids. If the host drops an artboard (missing node), recreate it at its last recorded position rather than renumbering.
