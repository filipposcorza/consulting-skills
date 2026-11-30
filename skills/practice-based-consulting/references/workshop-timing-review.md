# Workshop & Training Agenda Timing Review

Reviewing, stress-testing, and optimizing workshop/training session agendas for timing, flow, participant energy, and technical risk. Based on the former `workshop-design` skill.

## When to use this reference

Load when the user asks you to review a slide deck, workshop agenda, training syllabus, or session plan for timing and flow risks.

## Workflow

### 1. Find the materials

Slides and supporting files live in common locations:
```
~/Downloads/drive-download-*/        # Google Drive exports
~/Library/Mobile Documents/com~apple~Keynote/Documents/  # iCloud Keynote
~/Documents/Presentazioni/
```

### 2. Extract text from PDF slides (preferred)

Use PyMuPDF (fitz) to extract slide text. Keynote files need manual export to PDF first.

### 3. Map slide content to time blocks

- **Online sessions**: account for 5-7 min late start, 20-30 min Miro/tech onboarding, shorter attention spans (30-40 min max per block before interaction)
- **In-person**: account for arrival/coffee (15 min), lunch (60 min), afternoon energy dip (post-lunch 14:00-15:00)
- **Hybrid**: double the tech overhead, account for remote participants being ignored

### 4. Challenge the timing — always quantify

For each phase, estimate real minutes (not slide count × 2 min), tech/transition overhead, and energy fatigue points. Format risks as a table:

| What | Risk |
|------|-------|
| Theory block >40 min in online | Attention loss — insert poll/chat break |
| Miro onboarding after content | Tech support eats hands-on time — pre-onboard attendees |
| Single point of failure (login, file export) | 2-3 people stuck = group waits — offline fallback |
| Complex concept at end of long day | Skipped or rushed — move earlier or to pre-reading |

### 5. Propose concrete fixes

Prefer: pre-reading for self-contained theory, pre-onboarding for tools, high-cognitive-load content in mornings. Quantify minutes saved and where they get redirected.

## Calibration tables

See `references/timing-analysis-methodology.md` for detailed online and in-person calibration tables (Day 1 online: 4h → ~3h15 net; Day 2 in-person: 8h → ~6h30 net).

## Pitfalls

- **Don't trust slide count × fixed duration.** Read the actual text — a 60-slide deck can be 30 min or 90 min.
- **Online Miro onboarding is not 5 minutes.** It's 20-30 min. Pre-board attendees 10 min before start.
- **Tech demos at end of day 2 get cut.** Move them to late morning.
- **"Per i più tecnici" / "optional" sections at the end are dead content.** Integrate or drop.
- **Personal Challenge / homework assignments in the first session need real time.** Allocate 20-25 min minimum.