# Workshop / Lecture Design from Vault Materials

## When to use this pattern

The user needs to design a structured workshop, training program, or lecture series from existing vault knowledge — not just extract advice, but build a full modular agenda with timing, exercises, and learning outcomes.

Typical triggers:
- User says "costruisci la struttura della lecture su X" / "progettiamo le due giornate"
- User has an existing client project and wants to design a training workshop
- The ask is not "what to say" but "how to structure the day" — modules, timing, alternation of theory and practice

## Method

### 1. Find vault materials on the topic

Search the vault broadly for related artefacts, content notes, and project notes:

```yaml
search_patterns:
  - topic name (e.g. "Design Thinking")
  - related methods (e.g. "user research", "prototyping", "customer journey")
  - existing artefacts tagged with relevant tags
```

Look across:
- existing framework notes, workshop decks, slide content in the knowledge base
- `02 - Progetti/<client>/` — client-specific notes
- `03 - Branding/` — content notes, articles on the topic
- `01 - Purpose/` — if relevant to the user's stance

### 2. Read deeply the 2-5 most relevant artefacts

Do not skim summaries. Read the full artefact. Extract:

- **Key concepts** — frameworks, models, definitions the lecture must cover
- **Toolkit items** — templates, canvases, exercises ready to use (e.g. SCAMPER, Crazy 8, Empathy Map, Service Blueprint)
- **Case studies** — real examples and client stories
- **Quotes** — powerful one-liners for slides ("Se un'immagine è meglio di 100 parole, un prototipo è meglio di 10 meeting")
- **Insights** — user-specific framing angles

### 3. Choose the architectural metaphor

Most workshops fit one of these structures:

| Metaphor | When | Example |
|----------|------|---------|
| **Double Diamond** | 2-day DT workshops | Day 1 = Discover→Define, Day 2 = Develop→Deliver |
| **Waterfall** | Single-day linear | Morning = theory, Afternoon = practice |
| **Sprint** | Multi-day intensive | Each day = one phase with deliverable |
| **Funnel** | Awareness→Deep Dive | Broad intro → focused application |

### 4. Structure modules

Each module should have:

```
### Modulo X.Y — Title (Duration)

| Element | Content |
|---------|---------|
| **Titolo** | Short descriptive title |
| **Durata** | Theory min + practice min |
| **Slide/Keynote** | [da preparare] |

**Contenuti chiave:**
1. **Concept 1** — with supporting detail, examples, references
2. **Concept 2** — ...
3. **Concept 3** — ...

**Esercizio:** describe the hands-on activity, its duration, and expected output

**Riferimenti vault:** [[Wikilink to source artefact]]
```

**Rule of thumb:** never more than 25 min of pure theory without an exercise or interaction.

### 5. Alternation rhythm

The pattern that works best for manager-level audiences (from this session):

| Segment | Duration | Type |
|---------|----------|------|
| Theory input | 15-25 min | Lecture with slides |
| Q&A / discussion | 5-10 min | Interaction |
| Exercise / workshop | 25-40 min | Hands-on (individual or group) |
| Debrief | 5-10 min | Share outputs |

Total per module: ~45-60 min before a break.

### 6. Design exercises that connect to real challenges

- Use the client's own challenges (from the project brief) as exercise material
- Each exercise should produce a **tangible output** (a POV statement, a prototype, a list of insights)
- Exercises should build on each other across the workshop: output of module 1 → input for module 2
- Add a "test / cross-feedback" session between groups — it creates peer learning and validation

### 7. Wikilink everything

Every module should reference the source vault artefact(s) it was derived from:

```
**Riferimenti vault:** [[Artefact - Design Thinking 2026]] — SCAMPER, Crazy 8
```

This creates a bidirectional knowledge graph: vault material feeds the lecture, and the lecture note redirects back to the source material for deeper reading.

### 8. Add a timetable summary

At the end, include a clear timetable:

```
| Modulo | Durata | Tipo |
|--------|--------|------|
| 1.1 — Apertura e Contesto | 30 min | Lecture |
| 1.2 — Framework e 5 Fasi | 40 min | Lecture + esercizio |
| ...
| **Totale** | **~220 min** | |
```

This serves as the facilitator's run sheet. Include note that breaks/lunch are not counted.

### 9. Name the output file

Convention within the client project folder:

```
02 - Progetti/<Cliente> <Tema>/
  Lecture - <Titolo> Struttura.md
```

Use the `workshop-content` categoria tag in frontmatter.

## Pitfalls

- **Theory overload**: Managers lose attention after 25 min of slides. Break every concept with an exercise or discussion.
- **No client context**: Exercises must use the client's real challenges, not generic case studies. The brief is king.
- **Missing time buffers**: Always build 10-15 min slack per half-day. Real workshops run over.
- **No cross-links**: If the lecture doesn't link back to vault source material, it becomes an orphan. Always add `**Riferimenti vault:**` per module.
- **Forgetting the output**: Every exercise should produce something tangible (a poster, a POV, a prototype) — otherwise participants feel it was just talk.
- **No takeaway**: End with individual commitment ("il mio impegno concreto post-workshop") so the learning sticks.

## Related

- `references/content-redeclination.md` — Restructuring existing content through a new lens (overlaps when re-interpreting workshop materials)
- `references/vault-to-chapter-synthesis.md` — Weaving vault materials into long-form writing (similar synthesis pattern, different output format)
- `templates/client-world-model.md` — Use to capture the client context before designing the workshop
