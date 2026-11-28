# The Tiny Wisdom

An "anti-anxiety Tamagotchi": a tiny pixel cloud that mirrors you. It never gets sick, never guilt-pings and never breaks a streak. Based on the writing at [thetinywisdom.com](https://www.thetinywisdom.com).

> *"I am you, and you are me… let's figure it out together."*

This repo holds the product plan, the launch content and a playable prototype of the onboarding.

## What's here

| Path | What it is |
|---|---|
| [`plan.md`](plan.md) | The full plan: pillars, design rules, features, onboarding beats, day-to-day flow, art checklist and the decisions log |
| [`prototype/index.html`](prototype/index.html) | Playable prototype: the onboarding (Beats 1–8) and return visits (Day 2+). One self-contained file |
| [`prototype/3d/index.html`](prototype/3d/index.html) | **3D alternative of the onboarding (Beats 1–8):** the 3D Tiny You in a clearing where the grass and trees sway in the breeze, with glass UI for every bubble, card and choice. Loads three.js r128 from cdnjs |
| [`content/neighbor-stories-launch.md`](content/neighbor-stories-launch.md) | 33 draft neighbor stories, three per topic, adapted from the blog |
| [`content/blog-topics.md`](content/blog-topics.md) | All 157 blog posts sorted into 12 neighbor topics |
| [`previews/`](previews) | GIFs of the character animations |
| [`explorations/tiny-you-3d.html`](explorations/tiny-you-3d.html) | Three 3D directions for Tiny You (three.js): Soft Clay, Evening Mist, Folded Paper |
| [`explorations/tiny-you-mist-shapes.html`](explorations/tiny-you-mist-shapes.html) | Evening Mist in three shapes (Classic, Mochi, Tall), with hands and legs or legs only |
| [`explorations/tiny-you-shape-lab.html`](explorations/tiny-you-shape-lab.html) | Shape lab: generates numbered, asymmetric mist clouds to browse, keep and shuffle |
| [`explorations/tiny-you-from-pixel.html`](explorations/tiny-you-from-pixel.html) | **Current direction:** the pixel cloud's exact outline inflated into 3D Evening Mist, with hands and legs or legs only |
| [`explorations/grass-blades.html`](explorations/grass-blades.html) | Grass redo, step one: five blade shapes in one style (Ribbon, Curl, Leaf, Tuft, Dew), swaying, viewable as one blade, close up or at game scale |
| [`tools/stories_to_json.py`](tools/stories_to_json.py) | Turns the stories file into the JSON the prototype embeds |
| [`exports/pebble-pickup/`](exports/pebble-pickup) | Pebble pickup animation handoff for illustration: sprite sheets, frames, timing and a brief |

## Run the prototype

Open `prototype/index.html` in a browser. No build step and no dependencies (it loads two fonts from Google Fonts).

The 3D version is `prototype/3d/index.html`. It needs a connection the first time (three.js comes from cdnjs, the Nunito font from Google Fonts) and a browser with WebGL.

- **Phone:** drag anywhere to walk, tap to interact, flick up to look at the sky.
- **Desktop:** arrow keys or WASD to walk, Space to advance dialogue.

## Status

- Onboarding: playable, with the cloud character from the Cloud Crew sprite sheet.
- Day 2+: playable. Use **☀ Next visit** to come back after a day, a few days, weeks or months, at any time of day. Neighbors tell all 33 stories.
- World art (trees, props) is placeholder and drawn at a coarser pixel size than the cloud.
