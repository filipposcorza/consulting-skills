# Timing Analysis Methodology

## Why slide-count heuristics fail

A 60-slide deck can be:
- **30 min** if half are one-liner transitions, images, or section dividers
- **90 min** if each has dense text + embedded Q&A + discussion

**Always extract actual text** with PyMuPDF and read the content. Don't count slides.

## Online session calibration (4h real = ~3h15 net)

| Buffer | Time |
|---|---|
| Late start (people trickling in) | 5-7 min |
| Tech/Miro onboarding | 20-30 min |
| 1-2 breaks | 5-10 min each |
| **Total overhead** | **~35-50 min** |

Energy window: attendees check out after 25-30 min of continuous presentation. Insert interaction (poll, chat question, Miro click) every 25-30 min.

## In-person session calibration (8h real = ~6h30 net)

| Buffer | Time |
|---|---|
| Late start / coffee arrival | 10-15 min |
| Lunch | 60 min |
| Afternoon energy dip (14:00-15:00) | cognitive slowdown |
| 2-3 breaks | 10-15 min each |
| **Total overhead** | **~80-100 min** |

## Key questions to ask

1. **What is the single point of technical failure?** (Claude login, Miro access, file export, Zoom link). If 2-3 people get stuck on one step, the whole group waits. Have an offline fallback.
2. **When does the most cognitively demanding content fall?** If it's post-lunch or last 45 min of an online day, move it.
3. **What is the "so what" moment?** If participants leave without a concrete artifact (Personal Challenge written, first layer compiled), the session feels academic. Protect that time.
4. **Are there optional/"per i più tecnici" slides?** They sit at the end and never get covered. Either embed them in the relevant section or drop them to supplementary materials.

## Concrete example: 2-day master kickoff

### Day 1 Online (14:30-18:30)

| Block | Planned | Realistic |
|---|---|---|
| Welcome + Storyline + Need & Scope | 30 min | 45 min (includes chat interaction) |
| Master anatomy (modules, teachers, stack) | 20 min | 25 min |
| Miro onboarding | 5 min (on slide) | **25 min** (most underestimated block) |
| Hands-on (Manifesto + Ontologia) | 40 min | 55 min (exercise + share-back) |
| Personal Challenge | 15 min | 20 min (critical — don't compress) |
| Q&A + Close | 10 min | 10 min |

**Key insight**: Miro onboarding is the #1 time sink in online sessions. Solution: pre-board attendees 10 min before official start with a Slack/email "click here, find the kick-off frame, write your name and role."

### Day 2 In-person (9:30-18:00)

| Block | Planned | Realistic |
|---|---|---|
| Morning theory (ontology → DOS → OWL) | 60 min | 90-100 min (heavy concepts + inevitable Q&A rabbit holes) |
| 5-layer hands-on | 75 min | 90 min (5 layers × 18 min avg with explanation + review) |
| Claude upload + instructions | 15 min | **25-30 min** (second-most underestimated block) |
| Personal Challenge | 20 min | 20 min |
| Hermes/Obsidian demo | 30 min | 30 min (but gets cut if earlier blocks ran long) |
| OWL/RDFS appendix | 10 min | 0 min (always skipped — dead content) |

**Key insight**: "Carica su Claude" is the single point of technical failure for day 2. Mitigation: send instructions + screenshot of the export flow as pre-reading, have 2-3 people ready to help neighbours.