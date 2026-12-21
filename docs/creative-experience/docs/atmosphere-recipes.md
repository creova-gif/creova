# Atmosphere Recipes

All presets of the `Atmosphere` component (`Ca1`) in `CREOVA / Atmospheres — Signature Visual Asset Library` (`01MA6D6FVZ2QE7Z1ZPN9N53H4A`).

Two masters (origin, resonance) are faithful reconstructions of the phase-1 PDF page-12 assets — deterministic layered CSS gradients. Derivative presets use Paper's native shaders where the recipe benefits from live motion.

`motion` prop: `still` (speed 0) / `ambient` (0.18) / `expressive` (0.9). Applies to animated shader recipes; CSS masters are always still.
`grain` prop: 0–1 film-grain PerlinNoise overlay in `overlay` blend mode.

## Master reconstructions (CSS)

### `origin` — ATM-001 Origin
```
background:
  radial-gradient(115% 95% at 80% 28%, rgba(140,109,28,0.9) 0%, rgba(140,109,28,0.42) 32%, rgba(140,109,28,0) 60%),
  radial-gradient(75% 85% at 34% 55%, rgba(61,36,23,0.85) 0%, rgba(61,36,23,0) 65%),
  radial-gradient(95% 115% at 6% 50%, rgba(127,58,28,0.92) 0%, rgba(123,56,27,0.4) 38%, rgba(123,56,27,0) 65%),
  radial-gradient(85% 95% at 96% 55%, rgba(71,35,20,0.9) 0%, rgba(71,35,20,0) 58%),
  linear-gradient(180deg, #3F2A1A 0%, #3D2417 45%, #3C2216 75%, #3F2217 100%);
```
Sampled stops: espresso `#3D2417`, amber glow `#8C6D1C`, rust `#7F3A1C`, deep rust `#472314`.

### `resonance` — ATM-002 Resonance
```
background:
  linear-gradient(90deg, rgba(20,10,8,0.22) 0%, transparent 30%, rgba(255,196,90,0.05) 72%, transparent 100%),
  linear-gradient(180deg,
    #3E261F 0%, #462E21 8%, #6E5126 14%, #816C2D 20%, #5E4A24 26%,
    #483118 34%, #4F3019 41%, #633620 48%, #6E4022 54%, #8A5E28 61%,
    #9C732D 68%, #7C5C22 75%, #5B4217 83%, #4E4520 91%, #464021 100%);
```
Seven strata: oxblood `#462E21` → amber `#816C2D` → deep olive `#483118` → terracotta `#633620` → gold `#9C732D` → olive `#5B4217` → moss `#464021`.

### `origin-rotated`
The Origin master rotated as placed on PDF page 12 — stratified bands top→bottom (rust → amber glow → deep rust).

### `after-hours` — ATM-005
```
background:
  radial-gradient(58% 50% at 50% 64%, rgba(198,162,75,0.5) 0%, rgba(140,109,28,0.22) 38%, transparent 72%),
  linear-gradient(180deg, #1C0E0D 0%, #241310 55%, #1C0E0D 100%);
```
Restrained gold pool in near-black — the "candlelit room" register.

### `dawn` — ATM-006 (light register)
```
background:
  radial-gradient(120% 90% at 70% 18%, rgba(218,167,16,0.28) 0%, transparent 55%),
  linear-gradient(180deg, #EDE4D6 0%, #DDD2B4 34%, #CACEA5 62%, #CDBEAE 100%);
```

### `horizon` — ATM-008
```
background: linear-gradient(180deg,
  #2B1112 0%, #342F1F 38%, #574C20 52%, #8C6D1C 60%,
  #9C732D 64%, #6E4A20 70%, #3D2417 82%, #2B1112 100%);
```

## Shader recipes (`paper:shaders/<Name>`)

| Preset | Shader | Key props |
|---|---|---|
| `ember` (ATM-003) | `StaticMeshGradient` | colors `#8A4420 #2B1112 #B08727 #7B381B #5A2A18`, positions 4, waveX .55, waveY .8, mixing .72, grainOverlay .1 |
| `earth` (ATM-004) | `StaticMeshGradient` | colors `#504F26 #342F1F #8A7B4E #464021 #5B4217`, positions 4, waveX .6, waveY .7, mixing .72 |
| `signal` (ATM-007) | `ColorPanels` | colors `#8C6D1C #7F3A1C #2B1112 #C6A24B`, density 2, blur .12, fadeIn .9, fadeOut .4 |
| `paper` (ATM-009) | `PaperTexture` | colorPaper `#CDBEAE`, colorShadow `#88785A`, roughness .35, fiber .5, folds .25, wrinkles .5, drops .25 |
| `grain-field` (ATM-010) | `GrainGradient` | colors `#8C6D1C #7F3A1C #3D2417`, shape `wave`, noise .3, softness .6 |
| `perlin` | `PerlinNoise` | colorFront `#816C2D`, colorBack `#2B1112`, softness .35, octaveCount 3, scale 1.4 |
| `waves` | `Waves` | colorFront `#C6A24B`, colorBack `#2B1112`, frequency .5, amplitude 2.5, spacing 1.8, softness .4 |
| `dots` | `DotGrid` | colorFill `#C6A24B`, colorBack `#342F1F`, size 3, gap 26 |

## Collection keys (masters page)

| Sheet | Contents |
|---|---|
| ATM-001/002 | SPEC reconstruction analysis + variant tiles for the two masters |
| ATM-003 Ember | 4 ember variants — mesh, strata, vignette, pulse |
| ATM-004 Earth | 4 earth variants |
| ATM-005 After Hours | pool, vignette, beam, ember variants |
| ATM-006 Dawn | light-register variants |
| ATM-007 Signal | geometric ColorPanels + halftone/dither variants |
| ATM-008 Horizon | wide-field variants |
| ATM-009 Material | PaperTexture + grain emulsion variants |
| ATM-010 Motion | animated poster frames (ambient/expressive tiers) |

## SEEN product palette (v4.0, page 45)

The SEEN app ships its own surface palette beside the master token set — derived from, not replacing, the atmosphere stops.

| Token | Hex | Role |
|---|---|---|
| Nightsky | `#0A0505` | app background (dark-by-default) |
| Ember Signal | `#DAA710` | light/presence accent (= `--color-marigold`) |
| Iris Rust | `#7F3A1C` | secondary warmth (= `--color-atm-ember`) |
| Parchment | `#EDE4D6` | primary text/paper (= `--color-parchment`) |
| Lens Moss | `#CACEA5` | secondary text (= `--color-sage`) |
| Alert Slate | `#342F1F` | raised surfaces (= `--color-espresso`) |

UI grammar: one radius (20 px), glow-not-shadow, lens feedback on touch, count everything.
