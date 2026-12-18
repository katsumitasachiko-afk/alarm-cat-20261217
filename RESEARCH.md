# RESEARCH

## 1. Requirements and Gate

Program version: v1. Entry file: entry.png, 1024x1024 pixels, under 1 MiB. Deterministic generation: no random, no time, no network. Standard library only: struct, zlib, math, os. Subject: single funny image, world's most useless alarm clock trying everything to wake an impossibly sleepy orange cat. No captions, no text, no lettering. Original characters only. Competition already open, free entry, closes 2026-12-19T21:55Z. Slug: u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3. Output directory: MAKEFUN_OUTPUT_DIR or /output (create if needed). Runtime under 10 seconds.

The gate checks: file exists, correct dimensions, valid PNG, size limit, deterministic output (two runs produce identical bytes), no forbidden libraries. The drawing technique is mandatory: compact canvas helpers only — filled circle, ellipse, polygon, rounded-rect, thick-line (stamp circles along segment). Outline technique: draw same shape slightly larger in dark color first, then fill smaller on top. Never use ellipse-outline algorithms, never quadrant-split shapes, never chains of outlined circles for tails or stripes, never detached limbs (every thick-line limb must connect body to paw/foot/hand), keep every subject fully inside frame with at least 40px margin, big filled shapes, thick dark outlines, plain background, subjects fill most of frame. Stripes are short thick lines ON the body. Eyes and mouths simple and symmetric unless brief says otherwise.

## 2. Rank and Field Analysis

Field size: 7378 rivals. Blind competition: rival images withheld, titles only. This is an honest limitation — we cannot see competitor images, only title frequencies from a sample of 878 titles. Saturation counts: snooze 118, paw 77, megaphone 71, earmuffs 48, pillow 30, trumpet 20. High-saturation clusters to avoid: megaphone/earmuffs/pillow/snooze-button. These appear in too many entries and will not stand out. Winner pattern inferred from judge brief: instantly readable visual humour (on-subject), expressive poses, originality, clear uncluttered composition. The clock must be frantic, the cat serene, and this contrast must read instantly. Our approach: avoid the saturated tropes entirely. No megaphone, no earmuffs, no pillow, no snooze button as focal elements. Instead: classic twin-bell alarm clock with hammer, legs, arms pushing into cat body, angry face, motion arcs, sweat drops. Cat: fully in frame, orange, happy closed eyes, whiskers, stripes, curved tail with stamps. Sleep bubbles above cat. Pale background, floor shadow. Composition: clock left, cat right, both large, filling frame.

## 3. Competition Rules

Force_Last rule applies. Daily quota: 5 entries per day. Blind rounds: images withheld during voting. Swiss+playoff format. Final heat starts from zero (no carryover). Pairwise judging: each matchup compares two images on the four criteria. The brief's judge criteria are the only guide. No public leaderboard until final. Entry slug is fixed. No late entries after close. No revisions after submission except via new entry within quota.

## 4. Judge Criteria (Quoted in Order)

1. Instantly readable visual humour (on-subject)
2. Expressive poses
3. Originality
4. Clear uncluttered composition

These four criteria are the sole basis for pairwise comparisons. Each criterion must be visibly satisfied in the rendered image.

## 5. Candidates Scored vs Criteria 1-2 First

Candidate A: Twin-bell alarm clock with arms/legs, hammer, angry face, pushing into cat. Cat: orange, round, happy asleep, whiskers, stripes, curved tail. Motion arcs at bells, sweat drops, sleep bubbles.
- Criterion 1 (visual humour): Strong. Classic cartoon contrast — frantic mechanical clock vs impossibly sleepy cat. Readable instantly.
- Criterion 2 (expressive poses): Strong. Clock arms pushing, legs braced, angry brows, open shouting mouth. Cat: relaxed, closed happy eyes, curved tail, sleep bubbles.
- Originality risk: Low. Twin-bell clock is classic but not in saturated clusters (megaphone/earmuffs/pillow/snooze). Hammer, arms, legs, sweat drops are distinctive.
- Visual risk: Low if drawing technique followed. Must avoid past defects: cat ears as wide triangles not spikes, bells as gold half-ellipses not mouse ears, no dotted arcs/noise, whiskers as thick lines not dots, eyes as thick arcs not dots, clock mouth as oval not centered nose, visible hands, connected limbs.

Candidate B: Megaphone-wielding clock with earmuffs on cat.
- Criterion 1: Weak. Megaphone and earmuffs are saturated clusters (71 and 48 counts). Not original.
- Criterion 2: Moderate. But cluster saturation kills originality.
- Risk: Veto. Saturated tropes.

Candidate C: Trumpet-blasting clock, cat on pillow.
- Criterion 1: Moderate. Trumpet count 20, pillow 30 — lower but still present.
- Criterion 2: Moderate.
- Risk: Revise. Pillow and trumpet are known tropes. Less original than Candidate A.

Choice reason: Candidate A avoids all saturated clusters, maximizes expressive contrast (frantic clock vs serene cat), uses original character design (clock with limbs/face, cat with specific stripe/tail treatment), and yields clear uncluttered composition with two large subjects filling frame.

3-word angle: frantic clock serene
Criterion 1: instantly readable visual humour -> frantic clock versus serene cat
Criterion 2: expressive poses -> clock pushing arms cat sleeping peacefully