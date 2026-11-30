# Brief → Solution PoC: Domain Calibration Pattern

## Pattern

Given N brief/workshop documents (e.g. 5-layer ontology framework), generate solution/PoC concepts for each — but domain-calibrated to the actual audience, not the briefs' default domain.

## Session Example

**Scenario:** Master AI per il Marketing. Students = marketing professionals. Briefs = 5-layer ontology (Identity, Domain, Memory, Entity, Execution) + Personal/Team Challenge, written in generic PM language.

**Initial miss:** Generated solutions as generic PM PoCs (project status reports, risk reviews, milestone tracking).

**Correction:** Re-contextualize every PoC to marketing operations:
- Identity Layer → "Who am I as a marketing professional? What decisions do I NOT delegate to AI?"
- Domain Layer → Glossario marketing: lead, MQL, SQL, ROAS, CAC, LTV, conversione (con definizioni operative e soglie)
- Memory Layer → Campagne passate: pattern di performance (CPA che sale a metà mese = frequency cap saturation), errori ricorrenti, segnali deboli
- Entity Layer → Context Graph marketing: audience, canali (Meta/Google/LinkedIn), campagne, creatività, budget, KPI
- Execution Layer → Processi marketing: weekly performance review, A/B test analyzer, budget rebalancing, content calendar

## Reusable Structure Per Brief

For each brief, produce:

| Brief | What it asks | Marketing PoC | Output artifact |
|---|---|---|---|
| Identity Layer | Chi sono, cosa non delego | Identity.md → AI system prompt con confini di delega | markdown file |
| Domain Layer | Glossario operativo | Ontologia-marketing.yaml con definizioni e soglie numeriche | YAML vocabolario controllato |
| Memory Layer | Pattern + lesson learned | Cron job pattern detection con alert su segnali deboli | script + cron |
| Entity Layer | Oggetti e relazioni | Context Graph in Obsidian navigabile da agente | vault structure + query skill |
| Execution Layer | Processi ripetitivi | Skill/cron per report settimanale, A/B test, budget review | cron job + skill |

## Pitfalls

- **Brief framework defaulting**: The 5 layers use generic PM language. Do not let the briefs' vocabulary dictate the solution domain. Always ask: "Who are the end users?" before generating.
- **Generic examples**: Students don't see themselves in "milestone tracking" or "risk review" — they see "ad fatigue" and "CPA spikes." Replace every example with the audience's actual workflow.
- **Over-engineering**: Marketing students may not use Hermes/Obsidian/CLI. Frame PoCs as "what an AI agent could do for you" — the tool is incidental, the workflow pattern is the point.