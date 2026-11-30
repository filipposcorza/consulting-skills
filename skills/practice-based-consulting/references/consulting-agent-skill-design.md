# Consulting Agent Skill Design

Designing AI agent capabilities that augment a consulting practice. Based on the methodology from the former `ai-augmented-consulting` skill.

## When to use this reference

Load when the user asks: "what skills should an agent like you have to support my consulting practice?", or when designing the agentic capability layer for a consulting business.

## Core methodology

### Step 1 — Load the ontology

Read the consultant's domain model from the vault:

1. **DOS** — see `ONTOLOGY.md` in this repo (`../../ONTOLOGY.md`)
   - Core Objects (nouns: cliente, problema, intervento, framework, progetto)
   - Relationships (verbs: risolve, usa, genera, presuppone)
   - Rules (constraints R1–R10)
   - Agent Guidelines (G1–G7) — non-negotiable for any agent skill
   - Anti-patterns (AP1–AP7) — use these as validation criteria

2. **Ontologia Professionale** — see `ONTOLOGY.md` sections **P / I / F**
   - Problemi del Cliente (P1–P6) — the diagnostic grid
   - Interventi Consulenziali (I1–I6) — the service catalog
   - Framework & Pratiche (F1–F6) — the methodological toolkit
   - Contesto del Cliente (settore × maturità matrix)
   - Manifesto AI (10 principi, M1–M10)
   - Glossario Semantico

### Step 2 — Read the project portfolio

Scan `02 - Progetti/` for active projects. Key signals:
- What problems is the consultant selling/delivering? (maps to Px)
- What interventions are active? (maps to Ix)
- What technical/AI projects are underway? (augmentation readiness)
- What tools does the consultant already use? (Hermes, Perplexity, Claude, GiONA)

### Step 3 — Derive skill levels

Map agent skills in layers, from foundational to strategic:

| Level | Focus | Example skills |
|-------|-------|----------------|
| **1 — Ontology** | Core domain navigation | Diagnostic Navigator, Intervention Architect, Client World Model |
| **2 — Commercial** | Pipeline & production | Opportunity Manager, Proposal Designer, Content Engine |
| **3 — Delivery** | Service execution | Workshop Designer, Assessment Engine, Training Builder |
| **4 — AI Augmentation** | Competitive differentiator | Red Team Simulator, Multi-Agent Orchestrator, Cross-Client Pattern Detector |
| **5 — Strategy** | Personal business ops | Time/Energy Steward, Vision Guardian |

### Step 4 — Validate each skill against the ontology

For every skill candidate, check:
- ✅ Does it map to at least one problem (Px)?
- ✅ Does it support at least one intervention (Ix)?
- ✅ Does it use at least one framework (Fx)?
- ✅ Does it respect Agent Guidelines (G1–G7)? (Especially G6: separation consulente/agente)
- ✅ Does it avoid Anti-patterns (AP1–AP7)? (Especially AP1: soluzione senza diagnosi)

### Step 5 — Create the vault project

1. Create `02 - Progetti/[Nome Progetto]/Progetto - [Nome].md`
2. Frontmatter: categoria, cliente, data_idea, summary, tags
3. Structure: Perché → Descrizione → Obiettivi → Collegamenti → Riflessioni
4. Include a visual pyramid/stack diagram of skill levels
5. Wikilink to key artefacts (DOS, Ontologia Professionale, related projects)
6. Update index.md with the new entry

## Pitfalls

- **Every skill must trace back to a Px–Ix–Fx chain.** Skills designed in a vacuum produce context-free output.
- **G6 is inviolable.** Agent skills propose, analyse, structure — the consultant decides, prices, escalates.
- **Level 1 skills first.** The ontology layer is the foundation — without it, commercial and delivery skills produce context-free output.
- **Level 4 skills are the differentiator.** Red-team simulation, multi-agent orchestration — no consultant does these systematically.
- **Name skills as capabilities, not tools.** "Diagnostic Navigator" not "Hermes + Obsidian reader".

## Reference

- `references/ontology-derived-project-creation.md` — Worked example: 14 skills designed from Filippo Scorza's ontology (Oct 2026 session), including the skill validation grid and pyramid visual.