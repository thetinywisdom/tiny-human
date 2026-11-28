# The Tiny Wisdom

An "anti-anxiety Tamagotchi": a tiny pixel cloud that mirrors you. It never gets sick, never guilt-pings and never breaks a streak. Based on the writing at [thetinywisdom.com](https://www.thetinywisdom.com).

> *"I am you, and you are me… let's figure it out together."*

This repo holds the product plan, the launch content and a playable prototype of the onboarding.

## What's here

| Path | What it is |
|---|---|
| [`plan.md`](plan.md) | The full plan: pillars, design rules, features, onboarding beats, day-to-day flow, art checklist and the decisions log |
| [`prototype/index.html`](prototype/index.html) | Playable onboarding prototype (Beats 1–8, plus a little free roam). One self-contained file |
| [`content/neighbor-stories-launch.md`](content/neighbor-stories-launch.md) | 33 draft neighbor stories, three per topic, adapted from the blog |
| [`content/blog-topics.md`](content/blog-topics.md) | All 157 blog posts sorted into 12 neighbor topics |
| [`previews/`](previews) | GIFs of the character animations |
| [`exports/pebble-pickup/`](exports/pebble-pickup) | Pebble pickup animation handoff for illustration: sprite sheets, frames, timing and a brief |

## Run the prototype

Open `prototype/index.html` in a browser. No build step and no dependencies (it loads two fonts from Google Fonts).

- **Phone:** drag anywhere to walk, tap to interact, flick up to look at the sky.
- **Desktop:** arrow keys or WASD to walk, Space to advance dialogue.

## Status

- Onboarding: playable, with the cloud character from the Cloud Crew sprite sheet.
- Day-to-day loop (return visits, neighbors, permission slips): designed in `plan.md`, not built yet.
- World art (trees, props) is placeholder and drawn at a coarser pixel size than the cloud.
