# World News — 29 November 2026

[![News Image 29 Nov](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/fahrimoh004-stack/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/fahrimoh004-stack/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

Entry for the [make.fun "Sum up 29 November's world news in one image"](https://make.fun/bounty/news-image-20261129) bounty ($100, top 50 paid).

## The image

A newspaper-style front page summing up Sunday 29 November 2026 in one
1024×1024 picture, drawn offline with Python + Pillow (`build_image.py`)
and shipped as `entry.png`. Five stories, every figure verified against live
reporting on 29 November 2026:

1. **Spain votes — far-right Vox set to be kingmaker.** The conservative PP
   leads the final polls at about 32%, short of a majority; a PP–Vox
   coalition is the likeliest outcome, the far right's first national role
   since Franco.
2. **UK DWP cyberattack knocks benefits portals offline.** State pension,
   Universal Credit and PIP sites taken down after a deliberate attack;
   no personal data compromised, payments continue. Offline 48+ hours.
3. **Ukraine hits 3 Russian oil sites; Nizhyn toll hits 7.** Kyiv confirms
   strikes on oil facilities in Samara and Bashkortostan; a Russian strike
   on a Nizhyn factory kills seven and injures seven.
4. **Saudi downs 2 Houthi missiles; ship seized off Yemen.** The coalition
   intercepts a ballistic missile and a cruise missile aimed at Riyadh,
   while armed men board a cargo ship off Balhaf.
5. **OpenAI countersues Apple in trade-secrets fight.** Twelve
   counterclaims accuse Apple of stealing secrets and pressuring suppliers;
   trial set for July 2027.

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png` to the
output directory the grader provides (`MAKEFUN_OUTPUT_DIR`, default
`/output`). No network. The program runs twice and writes the same bytes
both times.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`entry.png` is 1024×1024, under 1 MiB, deterministic. To redraw it from
scratch, run `python3 build_image.py` (needs Pillow and the DejaVu fonts).

## License

MIT — see `LICENSE`.
