# The Tiny Wisdom — App Plan

**Brand anchor:** *The Tiny Wisdom* (`@thetinywisdom`, thetinywisdom.com)
**Core mantra:** *"It's not gonna be easy, but it's not impossible."*
**Companion premise:** *"I am you, and you are me… let's figure it out together."*

**Companion files**
- `content/blog-topics.md`: all 157 blog posts sorted into 12 neighbor topics
- `prototype/index.html`: playable onboarding prototype (Beats 1–8 + a little free roam)
- `content/neighbor-stories-launch.md`: **all 33 launch neighbor stories** (3 per topic group 1–11), plus cast personalities and review flags

---

## 1. Brand Foundation: The 5 Core Pillars

Every interaction, mechanic and line of copy ties back to at least one pillar. Three things are always off-limits: clinical therapy language, productivity obsession and punishing streaks.

1. **Nobody Knows What They're Doing.** Everyone is making up adulthood as they go. Taking away the shame of being confused, or feeling like an imposter, brings instant relief and connection.
2. **Dreams Take Detours.** Things rarely happen on our schedule or in the shape we pictured. The real formula is to stay consistent, adjust the plan and refuse to quit on yourself.
3. **Push Through the Cringe.** Perfectionism and the fear of looking stupid keep people frozen. Looking dumb while trying your best beats staying safe and never starting.
4. **Rest Is Not a Reward.** Rest is a basic human right, not a prize for finishing an endless to-do list. A quiet, "boring" 9-to-5 life is stable, valid and worth appreciating.
5. **One Pebble at a Time (Before Time Flies).** Overwhelm builds from small ignored annoyances, and regret builds from assuming there's always "later." Pick up one small pebble today, and look up to appreciate the present.

---

## 2. Core Direction: The "Anti-Anxiety Tamagotchi"

A **5×15 pixel mirror of the user**, not a needy pet.

- **Mirror, not maintenance.** The character is fine on their own. No guilt pings, no broken streaks, no regression. Only a warm welcome back.
- **Horizontal evolution.** The world grows from what the user chooses to do, never from streaks or "levelling up."
- **Visual style.** 5×15 pixel characters and environments, cozy retro/paper look, plenty of empty space, tactile micro-interactions.

### The core loop: journaling by tending Tiny You
**The main journaling act is talking with Tiny You.** Each entry is a short exchange: the cloud asks something small (or you just start), and you answer in a few words, or with one tap for your mood. It should feel like **growing and tending Tiny You, with no pressure**: every bit of attention helps it grow, and nothing you skip ever takes anything away.

- **Showing up is enough.** A visit, a tap, one word or one mood all count. Little progress is better than no progress.
- **Every day you share something becomes a cloud in the sky,** including mood-only days (as smaller clouds). The sky is your journal.
- **Special kinds of entry** sit alongside the daily one: the **pebble** (something that's bugging you, carried until done or let go), the **neighbor prompt** (grows a flower) and the **time capsule** (a letter to future you).
- In onboarding, the pebble is just the first taste of talking to the cloud. **It is not the main journaling act.**

### How Tiny You grows (never needs you, never goes backwards)
1. **Keepsakes in the clearing.** When you share a small good thing, you can tag it with a tiny icon (coffee, cat, rain, book…). It appears in the clearing, or Tiny You carries it around for a while. The clearing slowly fills with your life.
2. **It learns your words.** It hums things you wrote, names a star after your cat, says *"like your lunch outside"* weeks later. Only for entries you've said it may bring up; by default it doesn't.
3. **New habits from time together.** After some visits it starts humming; later it lies on its back watching the sky; later it makes tea when you sit. Driven by visits, never by how much you wrote, and never announced as an unlock.
4. **Grooming without words.** Stroke Tiny You with your finger and it reacts with different expressions (art prepared by Brian). A way to show up on days with nothing to say.

**Not doing:** no fluffiness or size growth, no mood-tinted "weather" on the character, no meters (hunger, energy), no growth from word counts, no visible levels or stages.

### Encouragement
- **About what you wrote** (*"You've noticed a lot of small good things lately."*) and **that you came back** (*"Good to see you."*). Rare, specific and true.
- **Never milestones or numbers:** no streaks, no counts, no "30 clouds!", no calendar grid with empty days.

### World structure
- **Ground (the present).** A grass clearing ringed by trees. This is where the character walks, sits, carries a pebble, gets mail and meets neighbors.
- **Sky (memories and perspective).** Pebbles you've let go float up as pixel clouds. Sealed Time Capsules show as golden stars. Swipe up to look.

---

## 3. Design Rules (non-negotiable)

1. **Nothing piles up.** A month away means *one* warm welcome, not a backlog of slips, neighbors or events.
2. **One event per visit, at most.** Each time the app opens, the clearing has at most one thing happening.
3. **Rest is never a reward.** Permission Slips are never earned. They find you.
4. **Sessions last 30 seconds to 3 minutes.** Opening the app should feel like glancing out a window.
5. **The world only grows.** Things get added. Nothing decays, and nothing is ever taken away.
6. **No scheduled rituals (v1).** Nothing tied to a calendar that a user could "miss." Only rhythms that happen whether or not you show up: seasons, weather, day/night.
7. **We only knock for one reason.** The single notification is a Time Capsule arriving, and only if the user opted in. That promise is kept forever.

---

## 4. Features & Their Rules

### 4.1 Pick a Pebble *(Pillar 5)*
*A special kind of entry for something that's bugging you. Not the main journaling act (see §2, the core loop).*

- **One slot.** You carry one pebble at a time, shown as a tiny bump in the character's pocket.
- **Lifecycle:** write it → carry it → choose **"Done it"**, **"Let it go"** or **"Still carrying."**
  - "Done it" or "Let it go" lifts the pebble into the sky as a memory cloud.
  - **Pebbles become clouds when the user decides, never automatically.**
- **"I don't know yet"** is always a valid entry. It makes a "mystery pebble." *"That's okay. Nobody really does."*
- **Short typed answers are read, not just stored.** Answers of up to about 5 words fall into three kinds:
  - "nothing / none / nope / nah / all good / I'm fine" is a **light day**. The character says *"Nothing? Then today's a light one. I like that."* and keeps the pebble anyway as "just a pebble." Its cloud reads *"A light day."*
  - "idk / dunno / not sure / no idea / hmm / ?" is treated like tapping **"I don't know yet"** (a mystery pebble).
  - Anything longer, or anything else, is a real pebble. ("nothing ever works out" stays a real worry.)
  - The same check runs on the name question, so "no" or "skip" means no name.
- **Carried-pebble check-in:** if a pebble has been carried for more than 7 days, the character pats their pocket *once*: *"Still carrying this one? Either way's okay."* It never asks again for that pebble.
- **How to open it:** tap the character or the pocket bump.

### 4.2 Permission Slips *(Pillar 4)*
- They turn up in the grass as a small white envelope with a gentle shimmer.
- **At most one a day.** Likelier in the evening, on weekends, while sitting, or on the first visit after a long absence. Never handed out as a reward.
- Tap **"Keep"** to add a slip to the user's private collection.
- **Not shareable** (decision). Slips stay private.

### 4.3 Time Capsule / Delivery Guy *(Pillar 2)*
- A **mailbox** sits at the edge of the clearing (it appears at the end of onboarding).
- To send: write a letter, put it in the mailbox, choose a delivery time. The Delivery Guy collects it on his next walk-by.
- **Delivery options (decision): trust and magic both.**
  - **Pick an exact date.** The golden star in the sky shows *"Arrives March 14."*
  - **"In a few months."** A random delivery 2–4 months out. The star shows *"Someday soon."*
- On delivery day: an optional knock notification. The Delivery Guy walks in, the mailbox flag goes up, and the user reads words from their past self. **This is the product's emotional peak.**
- A capsule return always takes the visit's one event slot.

### 4.4 Visiting Neighbors *(all pillars; see §7)*
- They walk through the clearing without forcing interaction. Tapping one starts a short story, then an optional prompt that depends on the topic.
- Answering the prompt plants a **tiny flower** in the clearing, with a colour per pillar. Tapping the flower shows your answer and the story's title again.
- **A neighbor never comes back to ask "did you do it?"** That would be pressure.
- The first neighbor shows up on **day 2–3**. They're not part of onboarding.

### 4.5 Sit With Me *(Pillar 4)*
- Tap the grass or a tree and the character sits. Calm mode: idle breathing, ambient sound, the sky slowly changing.
- No prompts and no timers. Slips are likelier to show up here.

### 4.6 The Sky *(Pillars 2 + 5)*
- Swipe up from anywhere.
- **Memory clouds:** tap one to reread the pebble. There are 4–5 cloud shapes for variety.
- **Golden stars:** sealed capsules showing their date or "Someday soon." Their contents can't be read until delivery.

---

## 5. Onboarding (revised, target 3–4 minutes)

Show, don't tell. The world builds itself as each mechanic is learned.

**Beat 1: The Mirror** *(Pillar 1)*
- Pure white void, the character in the center. *"I am you, and you are me… let's figure it out together."*
- *"Honestly? I have no idea what I'm doing either."*
- **Name:** *"What do people call us?"* One field plus "skip." If skipped, letters are signed *"— you."*
- *"Drag anywhere to walk."* A minimal joystick appears on touch. The character leaves faint pixel footprints. The pebble glints softly near the edge of the screen.

**Beat 2: The First Pebble** *(Pillar 5)*
- The character bends down (pick-up animation) and looks at the pebble, then stands up.
- **Bridging chat:** *"Hmm? A pebble… that reminds me of something."* The character turns to face the user: *"How about you?"*
- Then the card opens: *"What's one tiny thing weighing on us today?"*
- An *"I don't know yet"* button gives *"That's okay. Nobody really does."* and a mystery pebble.
- The pebble goes into the pocket, which teaches the one-pebble rule.

**Beat 3: Bloom + Hop**
- Grass ripples outward from the character's feet and the void becomes ground. The character does a celebration hop.

**Beat 4: The Envelope** *(Pillar 4)*
- The character says *"Oh!"* (with `!`) and runs to the envelope. Inside: *"Official Permission to Rest"*, signed *"Your friend, The Tiny Wisdom."* (Not "Brian": strangers won't know who that is. The app's name works for everyone, and blog readers still recognise the sign-off.)
- A **"Keep"** button sends the slip to the collection.

**Beat 5: Sit + Trees, then the pebble choice**
- The character sits and trees grow around the clearing.
- *"Feels a little lighter, sitting here. Want to let that pebble go… or keep carrying it for now?"*
  - **Let it go:** Beat 6 shows the cloud.
  - **Keep carrying:** *"That's okay too. When we're ready, it'll float up."* Beat 6 shows an empty sky: *"This is where things go when we're done with them."*

**Beat 6: Look Up**
- Teach the swipe-up gesture. The camera tilts to the sky and the cloud forms, or the sky is empty if the pebble was kept. Tap the cloud to reread.

**Beat 7: The Delivery Guy** *(Pillar 2)*
- He hands over a letter: *"How are you? I hope you're doing well. — [Name]"*
- The character admits: *"…okay, I wrote that one. I am you, after all."*
- Delivery Guy: *"Got anything you want to send ahead?"* The user can write a first real capsule (optional) and pick an exact date or "in a few months."
- Notification ask: *"Can I knock when your letter comes back? That's the only time I'll knock."*

**Beat 8: Landing**
- *"Whenever things feel heavy, come sit with me. We'll take it one pebble at a time."*
- The mailbox appears. No HUD: the clearing is the interface.

**Safety net:** if the user quits partway, resume at the last finished beat.

---

## 6. Day-to-Day Flow

### 6.1 Each time the app opens
**1. Arrival greeting, based on time away**

| Time away | Behaviour |
|---|---|
| < 1 day | Character keeps doing their own thing and gives a small wave |
| 2–6 days | Looks up, walks over: *"Hey, you."* |
| Weeks+ | Runs over and hops: *"There you are. I was fine, don't worry."* |

**2. Time of day** (sky palettes change too)

| Time | Character |
|---|---|
| Morning | Stretching |
| Afternoon | Walking around the clearing |
| Evening | Sitting under a tree |
| Late night | Sleepy: *"Can't sleep either? Sit with me."* |

Real weather and season choose the outfit (the existing `rainy` and `summer` sprites).

**3. At most one ambient event**, by priority:
1. Time Capsule return
2. First-time introduction (the first neighbor on day 2–3, for example)
3. Rotating: neighbor walk-by, envelope in the grass, or a weather moment
4. **Nothing, about a third of the time.** A quiet clearing is a feature.

**4. The user does whatever they need, or nothing.**

### 6.2 What you can do, by need (spatial, no menus)

| Need | How | Result |
|---|---|---|
| Something's bugging me | Tap character / pocket | Write or resolve the pebble |
| I need to rest | Tap grass or a tree | Sit With Me mode |
| I need perspective | Swipe up | The sky: clouds and stars |
| Write to future me | Tap mailbox | Write a capsule, pick a date |
| I'm stuck on something | Tap a passing neighbor | Story, then optional prompt, then a flower |

**Fallback:** long-pressing the character opens a tiny 3-icon menu, for accessibility and for users who don't explore.

### 6.3 Evolution (horizontal)
- Each pebble let go becomes a cloud, so the sky fills.
- Each neighbor prompt answered becomes a flower (colour by pillar), so the ground fills.
- Sitting a few times brings a wooden bench. Later, a napping cat moves in.
- Sending capsules gradually decorates the mailbox.
- Seasons follow the real calendar.
- Nothing ever decays. Someone back after six months finds everything as they left it, plus the current season.

### 6.4 In the prototype
Use **☀ Next visit** (top right) to come back after 1 day, 3 days, 5 weeks or 3 months, at any time of day, and optionally force the event. Starting it before finishing onboarding skips straight to an example clearing.

| Time of day | What the cloud is doing when you arrive |
|---|---|
| Morning | Stretching (arms up, eyes closed) |
| Afternoon | Pottering around the clearing on its own |
| Evening | Sitting under the tree on the left |
| Late night | Sitting, eyes closed, little z's; *"Can't sleep either? Sit with me."* |

### 6.5 Example sessions (design tests)
1. **Commuter, 30 seconds:** stretch, wave, nothing happens, closes. That should feel like enough.
2. **Rough evening, 2 minutes:** writes a pebble, sits, finds a slip, keeps it.
3. **3am, can't sleep:** the character is sleepy and they just sit together. No prompts.
4. **Back after 5 weeks:** run-over welcome, one envelope, nothing else waiting.
5. **Capsule day:** a knock. The Delivery Guy arrives with words from 3 months ago.

---

## 7. Neighbors & the Content System

### 7.1 Source content
Neighbor stories are **written by Brian**, based on the 157 posts on thetinywisdom.com. Full grouped list: `content/blog-topics.md`.

| # | Topic group | Pillar | Posts | Neighbor who owns it |
|---|---|---|---|---|
| 1 | Nobody Knows What They're Doing | 1 | 14 | Salaryman |
| 2 | Dreams Take Detours | 2 | 20 | Grandpa |
| 3 | Push Through the Cringe | 3 | 19 | Schoolgirl |
| 4 | Rest Is Not a Reward | 4 | 15 | Salaryman (tired side) |
| 5 | The Ordinary Life Is Enough | 4 | 19 | Man & Woman (a couple) |
| 6 | One Pebble at a Time | 5 | 10 | Boy & Girl (siblings) |
| 7 | Before Time Flies | 5 | 12 | Grandma |
| 8 | Work, Money & Making a Living | 2+4 | 8 | Police officer |
| 9 | Finding Your Own Direction | 1+2 | 11 | Backpacker |
| 10 | Friendship & Connection | 1 | 10 | Rainy-day neighbor (umbrella) |
| 11 | Phones & the Algorithm | 4+5 | 4 | Schoolboy |

**Cast:** 10 recurring neighbors, each one consistent character. The Salaryman covers two topics as two sides of the same office worker: imposter feelings and burnout.
| 12 | Heavy Feelings | — | 15 | **Not used for neighbors** |

- Each neighbor has a **personality from their topic**, so users learn who's who.
- **Group 12 is out of the random rotation.** It covers grief, pain, world events and self-harm, which a stranger shouldn't bring up out of nowhere. If self-harm topics are ever used, crisis resources must be nearby.

### 7.2 Prompt depends on the topic

| Topic | Closing prompt (example) |
|---|---|
| Cringe (3) | *"One clumsy thing you could try today?"* |
| Rest / Ordinary (4, 5) | *"One thing you'll let yourself not do today?"* |
| Time (7) | *"One thing you want to notice today?"* |
| Pebble (6) | *"One tiny thing you could pick up today?"* |
| Nobody knows (1) | *"One thing you're pretending to have figured out?"* |
| Detours (2) | *"One thing that's taking longer than you hoped?"* |
| Friendship (10) | *"Someone you could say hi to this week?"* |
| Direction (9) | *"One thing you want, just for you?"* |
| Work / Money (8) | *"One thing about work you could hold more lightly?"* |
| Phones (11) | *"One moment today you'll keep off-screen?"* |

The user can always skip, and skipping gets a kind line. Answering plants a flower.

### 7.3 Story format (see `content/neighbor-stories-launch.md`)
1. **Walk-by:** idle behaviour that matches the character. They never call out to the user.
2. **Hook:** one line that makes you curious.
3. **Story:** 3–5 short speech bubbles (about 90 characters each), told by the neighbor in the first person, adapted from the post.
4. **Tiny wisdom:** one line.
5. **Prompt** (by topic) + skip.
6. **Reply:** to an answer or a skip.
7. **Exit:** they wander off.
8. *(Recommended, optional)* a small *"Read the full story →"* link to the blog post.

### 7.4 Rotation rules
- Neighbors appear in roughly a third of visits, and only when no higher-priority event is happening.
- Never the same neighbor twice in a row.
- A story isn't repeated until its neighbor's pool has been used up.
- Users can't summon neighbors (v1). Meeting them should feel like chance.
- **Launch set:** 33 stories, 3 for each of groups 1–11 (drafted: `content/neighbor-stories-launch.md`).

---

## 8. Notifications & Privacy
- **One notification type:** Time Capsule arrival, opt-in, offered at onboarding Beat 7.
- Journal text (pebbles, capsules, prompt answers) is **stored on the device by default**.
- The name is optional. No account is needed to start.

---

## 9. Art & Asset Checklist

Existing catalogue: `man, woman, boy, girl, grandpa, grandma, schoolboy, schoolgirl, salaryman, police, delivery, summer, rainy` + accessories.

### A. Player ("Tiny You")
- Bend / pick-up (2–3 frames)
- Celebration hop (3–4)
- Surprise "Oh!" + `!` icon (2)
- Sitting, front/3-quarter, idle breathing (2)
- Sitting & looking up (2)
- **New:** footprints trail (1–2 frames, fading)
- **New:** pocket bump overlay (carrying a pebble)
- **New:** pocket pat (2), for the carried-pebble check-in
- **New:** wave (2), for short-absence arrival
- **New:** run-over + hop (reuse walk + hop), for long-absence arrival
- **New:** morning stretch (2–3)
- **New:** sleepy / yawning idle (2–3), for late night
- **New:** sheepish "I wrote that" reaction (2), for onboarding Beat 7

### B. Delivery Guy
- Walk carrying letter (4)
- Hand-off pose (2)
- **New:** taking a letter from the mailbox (2)

### C. Neighbors
- Talking / gesture (2–3) for each of the 10 cast members: salaryman, grandpa, schoolgirl, man & woman, boy & girl, grandma, police, backpacker, rainy-day neighbor, schoolboy
- **New:** one topic-specific walk-by idle each (e.g. grandma pauses to look at the trees, salaryman checks his watch)

### D. World & transitions
- White void → grass bloom ripple
- Tree pop-up growth (3 frames × 2–3 variants)
- Thought-to-cloud (3–4)
- Envelope shimmer (2)
- **New:** pebble glint in the void (2)
- **New:** flower sprout (2–3), 5 colours (one per pillar)
- **New:** mailbox + flag up/down (2)
- **New:** mailbox decoration stages (3)
- Time-of-day sky palettes: morning / afternoon / evening / night
- Seasonal clearing variants

### E. Props, sky & UI cards
- Pebbles (2–3 small sprites) + mystery pebble variant
- Ground envelope (6×4 px)
- Memory clouds (4–5 shapes)
- Time Capsule golden star / cloud
- Paper cards: Permission Slip, Time Capsule letter, Pebble journal card, **Neighbor story bubble**, **Capsule date picker** (exact date / "in a few months")
- Minimal virtual joystick
- Long-press 3-icon menu

### F. Drawing order
1. **Batch 1 (onboarding slice):** pebble + glint, footprints, grass bloom, player bend/hop/surprise/sit/look-up/sheepish, envelope + slip card, 2 tree pop-ups, cloud formation, Delivery Guy walk + hand-off, mailbox.
2. **Batch 2 (core loop):** 3 neighbor talk anims + walk-by idles, story bubble card, 3–4 extra clouds, golden star, flowers (5 colours), time-of-day skies, wave / stretch / sleepy / pocket pat.
3. **Batch 3 (evolution & polish):** remaining neighbors, outfits, napping cat, bench, mailbox decorations, seasonal props.

---

## 10. Decisions Log

| # | Decision | Outcome |
|---|---|---|
| 1 | Name collection | Asked in Beat 1, optional. Fallback signature "— you" |
| 2 | Pebble → cloud | Only when the user picks "Done it" / "Let it go" |
| 3 | Pillar 1 placement | Character's first lines plus the Salaryman's topic |
| 4 | Onboarding letter | Character admits writing it, then invites a real capsule |
| 5 | Neighbor in onboarding | No. First appears on day 2–3 |
| 6 | Permission Slips shareable? | **No.** Private collection only |
| 7 | Neighbor stories | **Written by Brian**, from blog posts, grouped by topic |
| 8 | Capsule dates | **Both:** exact date, or "in a few months" (random 2–4 months) |
| 9 | Scheduled rituals | **None in v1.** Only passive rhythms (seasons, weather, day/night) |
| 10 | Heavy Feelings posts | Left out of the neighbor rotation |
| 11 | Notifications | Only capsule arrival, opt-in |
| 12 | Neighbor cast | 10 recurring characters; Salaryman covers topics 1 + 4; Grandma tells *Time Flies* |
| 13 | Slip signature | "Your friend, The Tiny Wisdom", not "Brian" (strangers don't know him) |
| 14 | Name & pebble questions | Asked as a conversation: the character asks, you answer in your own speech bubble. Paper cards are only for physical objects (slip, letters, capsule) |
| 15 | Main character | **Tiny You is a cloud** (from the Cloud Crew sheet: idle, 8-direction walk, jump, wave, cheer, shrug, point, thumbs-up, peace). It's made of the same stuff as the memory clouds in the sky. The pebble is "held on to", not pocketed |
| 16 | Picking things up | The cloud walks to the thing, **turns its back to you, squats, takes it, then turns round holding it up**. Used for the pebble and the envelope |
| 17 | Carrying the pebble | It rides **on top of the cloud's head**: visible from every direction, bobs with the body. (Not on the belly: at the bottom centre it looked wrong.) |
| 18 | Conversation order in Beat 2 | Pick the pebble up first, then talk about it while holding it; it goes onto the head after the user answers |
| 19 | Delivery Guy | A **peach-coloured cloud with a blue cap** from the same sheet, so he matches Tiny You and has every animation. Letters are passed hand to hand |
| 20 | Movement rules | Steps follow distance walked (no sliding); the cloud turns through the in-between directions; it turns back to face you about 0.7 s after stopping; world objects in front of the cloud are drawn over it |
| 21 | Neighbor looks | Neighbors are **clouds in their own colour with one small accessory** each (Salaryman: cocoa + tie; Grandpa: silver + glasses; Schoolgirl: strawberry + bow; couple: sand / lemon + flower; siblings: mint + cap / lavender + bow; Grandma: lilac + bun and glasses; Police: slate + cap and badge; Backpacker: matcha + backpack; Rainy-day: teal + umbrella; Schoolboy: lime + headphones) |
| 22 | Late at night | Nothing happens except the capsule if it's due: the cloud is sleepy and you just sit together |
| 23 | Neighbor walk-by | A neighbor is on screen about 14 s (walks in, pauses about 5 s away from you, walks on). If you don't tap, they just leave. The first one gets a soft hint: *"Someone's passing by…"* |
| 24 | Flowers | Planted next to the cloud on the reply's last line; tap one to see your answer, the story it came from and a link to the full blog post |
| 25 | Slips | Six slips rotate; each visit finds at most one. After two weeks or more away, the visit's event is a slip |
| 26 | Main journaling act | **Talking with Tiny You**, and it should feel like growing and tending it with no pressure. The pebble was only the onboarding example; it becomes one special kind of entry |
| 27 | Mood-only days | Count as entries and appear in the sky as smaller clouds |
| 28 | Encouragement | About what you wrote, and that you came back. **Never milestones or numbers.** Showing up is enough; little progress is better than none |
| 29 | How Tiny You grows | Keepsakes in the clearing, learning your words (opt-in per entry), new habits from time together, grooming. **Not** size growth, mood weather, meters or levels |
| 30 | Grooming expressions | Brian has prepared the expression art; use it rather than drawing new faces |
| 31 | Character style | Moving from pixel art to **3D, Evening Mist style** (translucent, softly glowing, slow 4-in / 6-out breathing). Pixel art felt childish rather than calming. **Shape: follow the pixel cloud's own silhouette**, inflated into 3D (`explorations/tiny-you-from-pixel.html`). Generated and symmetrical shapes were rejected (they read as croissants and anatomy) |
| 32 | **Face rule (Brian's ultimate rule)** | **Mouth only.** No eyes or any other facial feature. Expressions come from the mouth alone (small calm smile; open happy smile) |
| 33 | Body details | A soft, cute butt (two rounded cheeks low on the back). Arms and legs are thin, simple and dark like the pixel limbs; the mitten hands stay white cloud. Arms join the body and the mittens cleanly, with no overlap showing through the mist |
| 34 | 3D onboarding | A 3D alternative of the onboarding lives in `prototype/3d/`: same Beats 1–8 and script, the 3D Tiny You, the Delivery Guy as a peach mist cloud with a cap (mouth only, like Tiny You). **Glass UI** (frosted translucent panels) for speech bubbles, reply box, choices, cards, hints and toasts. Grass and trees sway in a slow breeze with gentle gusts. The 2D prototype stays for comparison |
| 35 | 3D grass and pickup | Grass is the **Dew** blade (thin, drooping, a rare small bead) with chubby **Tuft** clumps tucked low between them, kept **subtle**: short, low-contrast, close to the ground colour, so it reads as a soft carpet rather than individual blades (`explorations/grass-blades.html`). Picking things up follows the pixel pickup (`exports/pebble-pickup/`): Tiny You stands on your side of the thing, turns its back three-quarters to you, peeks down, squats, grabs with both hands, rises carrying it, turns back and holds it up on the right hand |

---

## 11. Open Questions & Next Steps

**Open questions**
- Platform: iOS, Android, or both? Native or cross-platform?
- Business model, and how it can stay free of guilt (no paid "boosts").
- Device sync / backup without forcing an account.
- Should "Done it" and "Let it go" clouds look different?
- A *"Read the full story →"* link to the blog after neighbor stories? (Recommended: it brings readers to the brand without sharing slips.)
- Where Heavy Feelings content might live later, if anywhere (e.g. only inside Sit With Me, chosen by the user).
- Sound design and music direction.
- Accessibility: text size on paper cards, reduced motion, screen readers.

**Next steps**
1. ✅ Consolidated plan (this file)
2. ✅ Blog posts grouped into neighbor topics
3. ✅ 3 sample neighbor scripts to set the voice. Approved.
4. ✅ 33 launch stories drafted (`content/neighbor-stories-launch.md`). **Brian to review**, especially the N8-02 flag.
5. ⬜ Draw Batch 1 assets
6. ✅ Playable web prototype of the onboarding, placeholder art (`prototype/index.html`). **Brian to playtest** pacing, bubble length and the white-void opening.
6b. ✅ Day 2+ in the prototype: return visits (☀ Next visit), arrival by time away, time of day, one event per visit, neighbors with all 33 stories, flowers, slips, the capsule return and the one-week pebble check-in.
7. ⬜ Copy pass: every character line, slip text, and skip / reply lines
