# Wild Zoo DS (Milestone 5)
Original zoo management game for Nintendo DS (BlocksDS). Top screen: 3D zoo. Bottom screen: touch menus.

## Modes
- Career: 5 scenarios with objectives (animals, species, reputation, money, visitors)
- Freeform: adjustable start money, everything unlocked, no objectives
- Challenge: 3 timed challenges (profit, visitors, welfare)

## Content
- 26 species in 7 research packs (research points + money unlock packs; lab = 3x speed)
- 7 terrain types, 16 buildings/objects (fences, trees, feeders, toys, shelters, stalls, shop, toilets,
  info center, first aid, education center, vet clinic, research lab)
- Animal needs and AI, habitat scoring, family bonds, breeding, disease, aging, fights
- Fences/feeders wear out and break; mechanics repair them
- Visitors with pathfinding and needs; staff: keepers, vets, janitors, researchers, mechanics, guides
- Loans, ticket price, 4 seasons, day/night, zoom camera, 3 save slots

## Interface, studio logo and intro
- Studio splash screen with an original paw emblem: set your own name with `#define STUDIO_NAME` in source/main.c
- Touch screen is fully graphical (own 5x7 font, icons, wood-and-gold panels): colour map, tool tabs with icons,
  Money, Staff, Lab (research) and Zoo (animal list with happiness/health bars) pages
- Original animated intro: dawn gradient, sun rising, animal parade, title slide-in, while the top screen orbits a living demo zoo.
  Touch or press any button to skip. The menu runs over the same demo zoo.

## Graphics
- Thin fences with posts and rails, stone paths with kerbs, grass patches, flowers, bushes, rocks, shimmering water with
  shore, lamps and benches, distant hills and pines
- Per-species 3D models built from solid parts (legs, tails, ears, trunks, tusks, manes, horns, fins, wings, beaks),
  cone trees and hip roofs
- A per-frame vertex budget drops optional detail instead of flickering (the DS limit is 6144 vertices)
- L+R+SELECT cycles polygon culling (off / back / front); all faces are wound counter-clockwise

## Audio
- Real PCM samples linked from `data/*.bin`: 5 animal call families (pitch-shifted per species), build, coin,
  chime, error, click, looping zoo music and crowd murmur
- Every sound is synthesized by `tools/make_audio.py` (original, no external samples). Re-run it to change them:
  `python3 tools/make_audio.py` (needs numpy)

## Controls
Touch map to build/place, L/R category, Up/Down item, Left/Right rotate camera, A zoom,
START cycles Map > Finance > Staff > Research, L+R+START title menu,
SELECT save, Y load, X slot, B music, L+R+SELECT culling mode.

## Build
`make` (needs BlocksDS) or push to GitHub: the workflow in `.github/workflows/build.yml` builds `wildzoo.nds`
(Actions tab -> latest run -> Artifacts). Pushing a tag such as `v1.0` also attaches the ROM to a release.
