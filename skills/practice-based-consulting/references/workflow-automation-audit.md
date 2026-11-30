# Workflow Automation Audit — Mappatura Processi per Soli Professional

## Quando usarlo

Carica questo reference quando il consulente (o un cliente in contesto di solopreneur/libero professionista) vuole **mappare le proprie attività lavorative quotidiane** per identificare cosa sia delegabile, automatizzabile con agenti AI, e cosa debba restare strategico/in-carico alla persona.

## Metodologia in 3 fasi

### Fase 1 — Mappatura (intervista strutturata)

Intervista il professionista **dominio per dominio**, non tutto insieme. Ordine suggerito:

| Ordine | Area | Domande chiave |
|--------|------|----------------|
| 1 | **Pipeline commerciale** | Lead research (fonti, tempo), qualificazione (criteri strutturati o istinto), nurturing (ciclo, CRM), conversione (n. proposte/mese, tempo per prepararle) |
| 2 | **Contenuti** | Piattaforme, frequenza, tempo per contenuto, strumenti, quanto è già automatizzato |
| 3 | **Operativa/Amministrativa** | Agenda, contabilità, fatture, email, Slack, strumenti usati, tempo speso |
| 4 | **Delivery clienti** | Tipologia (design, workshop, training, co-design), strumenti per dominio |
| 5 | **Studio/Ricerca** | Intensità, fonti, strumenti, volontario o su richiesta |

**Regole dell'intervista:**
- Fai poche domande alla volta (3-4 massimo) — non sovraccaricare
- Accetta risposte anche non strutturate ("a sensazione", "non lo misuro")
- Per ogni risposta chiedi: strumento usato, frequenza, tempo stimato
- Alla fine di ogni area, sintetizza brevemente quello che hai capito

### Fase 2 — Costruzione matrice Processo × Task × Strumento × Tempo

Struttura ogni attività con:

```markdown
## [Area nome]

| Attività | Strumento | Frequenza | Tempo | Note |
|---|---|---|---|---|
| Nome attività | Tool usato | Giornaliera/settimanale/mensile | Ore o minuti | Dettagli contestuali |
```

Salva in un file persistente (es. `~/.hermes/work-map/giornata-<nome>.md`).

### Fase 3 (alternativa) — Classificazione D×A con punteggio numerico

Variante della classificazione a 3 assi, che usa un punteggio **1-5** per ogni attività:

| Asse | 1 | 2 | 3 | 4 | 5 |
|------|---|---|---|---|---|
| **D (delegabile)** | Solo tu | Serve supervisione stretta | Parzialmente delegabile | Può farlo chiunque con indicazioni | Può farlo chiunque |
| **A (automatizzabile)** | Serve giudizio umano | Prevalentemente manuale | Misto manuale/automazione | Parzialmente automatizzabile | Completamente automatizzabile |

Output atteso: una matrice D×A colorata che rivela il "peso" reale delle attività non strategiche.

```markdown
| Attività | D | A | Note |
|---|---|---|---|
| Lead qualificazione | 3 | 4 | Agente prepara scheda, professionista decide |
| Contenuti LinkedIn | 2 | 5 | Già in automazione (Hermes) |
| Workshop live | 1 | 1 | Insostituibile |
| Fatture (emissione) | 3 | 2 | Non automatizzabile — serve firma/dati specifici |
```

**Dopo la mappatura, lascia che il professionista corregga — conosce meglio il suo lavoro.**
Presenta come proposta, non come verità. Distingui sempre tra attività simili ma diverse (es. emissione fatture ≠ contabilità — una è manuale, l'altra automatizzabile).

### Gumroad Lead Segmentation (per professionisti con prodotti gratuiti)

Se il professionista ha prodotti gratuiti su Gumroad (lead magnet), segmenta i lead per prodotto scaricato:

```markdown
| Prodotto | Segmento | Intervento candidato |
|---|---|---|
| Refactoring | Change management | I1–I3 |
| Validazione Rapida | Lean startup | I2–I4 |
```

- Chi scarica 2+ prodotti è un lead caldo da alertare immediatamente
- I lead magnet zero-price generano contatti pre-qualificati più caldi dei lead freddi
- Usa l'API Gumroad (`GET /v2/products?access_token=<token>`) per estrarre sales_count e verificare i prodotti gratuiti

### Cron Job e Skill Hermes per Agenti

Dopo la mappatura e la progettazione dell'agente candidato, implementa:

1. **Skill Hermes** dedicata con tutte le istruzioni, token API e template report
2. **Cron job** settimanale (es. lunedì 9:00) che carica la skill e produce il report
   ```bash
   cronjob(action='create', schedule='0 9 * * 1', prompt='...', skills=['pipeline-agent'])
   ```
3. **Comando on-demand** — carica la skill e risponde a "Fammi il punto pipeline"

## Pattern ricorrenti per soli professional B2B consulenza

| Pattern | Segnali | Frequenza |
|---------|---------|-----------|
| **Inbound content-driven** | I lead arrivano perché riconoscono il professionista dai contenuti. Pipeline gestita manualmente senza CRM. | Molto comune |
| **High-ticket low-volume** | 1 proposta/mese, cicli 2-4 settimane, coinvolgono HR/decisioni di gruppo | Frequente |
| **Solo tool stack** | Nessun collaboratore umano. Mix di strumenti disconnected (Obsidian, calendario, email, Slack). | Tipico |
| **Content leverage** | La produzione contenuti è già parzialmente automatizzata (es. con Hermes) e può scalare con A/B testing | Opportunità |

## Dopo l'audit

Usa i risultati per:
- **Creare cron job/skill Hermes** per attività automatizzabili (es. ricerca lead, post LinkedIn)
- **Progettare un agente pipeline** (lead research → qualificazione → nurturing → alert conversione)
- **Impostare A/B testing contenuti** (varianti messaggi → misura engagement → scala pattern vincente)
- **Identificare tool gap** (es. CRM mancante, automazione fatture)

## Pitfall

- **Over-engineering**: Non progettare agenti per attività che capitano 2 volte l'anno. Inizia dalle attività a settimana o giorno.
- **Perfezionismo sulla mappa**: Non servono numeri precisi al minuto — stime di ordine di grandezza bastano per classificare.
- **Dimenticare lo studio/ricerca**: Per professionisti che studiano molto, la ricerca è un'attività significativa ma spesso invisibile nelle mappature standard.
- **Saltare la fase di validazione**: Dopo la mappatura, chiedi al professionista di confermare o correggere — il modello deve rispecchiare la sua realtà, non la tua astrazione.

## Vedi anche

- `consulting-business-development.md` — per la progettazione dell'offerta e pipeline commerciale
- `consulting-agent-skill-design.md` — per la progettazione di skill Hermes per la consulenza