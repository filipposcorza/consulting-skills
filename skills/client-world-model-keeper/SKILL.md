---
name: client-world-model-keeper
description: Costruisce e mantiene attivo il modello del cliente (stakeholder, storico, maturità, tensioni). Ogni interazione aggiorna il modello. Tiene insieme progetti separati sullo stesso cliente.
category: consulting
platforms: [linux, macos, windows]
prerequisites: [consulting/diagnostic-navigator]
ontology_refs: [P1, P2, P3, P4, P5, P6]
---

# Client World Model Keeper

Carica questa skill quando il consulente:
- Parla di un cliente nuovo o esistente
- Condivide note di call, email, incontri con un cliente
- Chiede "cosa sappiamo di X?"
- Ha più progetti attivi con lo stesso cliente
- Vuole preparare una proposta o un incontro

La skill costruisce e aggiorna il **Client World Model** — una rappresentazione strutturata del cliente nel vault Obsidian, seguendo il formato già usato in `Content - Client World Model [Cliente] [Anno].md`.

## Schema del Client World Model

Ogni CWM è una nota `Content - Client World Model [Cliente].md` nella cartella `02 - Progetti/[Cliente]/` con questa struttura:

```
---
data: YYYY-MM-DD
cliente: [Nome Cliente]
stato: Acquisito | Bozza | In aggiornamento
formato: documento
type: content
tags:
  - client-world-model
  - [nome-cliente-in-tag]
  - [area-tematica]
---

# Client World Model — [Nome Cliente]

## 1. Profilo Cliente
- **Nome:** [Ragione sociale]
- **Settore:** [retail/healthcare/finance/manufacturing/PA/education/...]
- **Dimensione:** [n. dipendenti / fatturato approssimativo]
- **Maturità (settore×maturità dal DOS):** [bassa/media/alta]
- **Modello di lavoro:** [tradizionale/ibrido/fully remote]
- **Relazione iniziata:** [data]
- **Referente principale:** [Nome] ([ruolo], [email])
- **Sponsor:** [Nome] ([ruolo])
- **Link progetto:** [[Progetto - Nome Progetto|Vai al progetto →]]

## 2. Storico Relazione
- **Progetti passati:** [elenco con date e breve descrizione]
- **Progetti attuali:** [elenco con stato]
- **Pipeline/opportunità:** [eventuali]
- **Valore complessivo relazione:** [stima]

## 3. Stakeholder
| Nome | Ruolo | Relazione con noi | Note |
|-----|-------|-------------------|------|

## 4. Contesto Problematico (Diagnosi attiva)
- **Problemi diagnosticati (Px):** [codici]
- **Interventi in corso / proposti (Ix):** [codici]
- **Sintomi rilevati:** [...]
- **Cause strutturali:** [...]

## 5. Decisioni Chiave
| Data | Decisione | Presa da | Impatto |
|------|-----------|----------|---------|

## 6. Rischi e Criticità
| Rischio | Mitigazione | Segnalato da |
|---------|-------------|-------------|

## 7. Tensioni e Dinamiche Relazionali
- [tensioni interne al cliente]
- [dinamiche di potere]
- [resistenza al cambiamento osservata]
- [non detti]

## 8. Cronologia Interazioni
| Data | Tipo | Oggetto | Output / Decisioni |
|------|------|---------|-------------------|
| ...  | Call | ...     | ...               |
| ...  | Workshop | ... | ...               |
| ...  | Email | ...      | ...               |

## 9. Dettaglio Delivery (per eventi specifici)
(se presente, con agenda, slide, materiali, feedback)

## 10. Funnel Commerciale
| Fase | Stadio | Valore | Probabilità | Note |
|------|--------|--------|-------------|------|

## 11. Collegamenti Interni
- [[Progetto - Nome Progetto]]
- [[Content - Nome Contenuto]]
- [[...altri wikilink...]]
```

## Quando e come aggiornare il CWM

### Caso A — Nuovo cliente (prima interazione)

1. **Raccogli** dal consulente: nome cliente, settore, referente, contesto iniziale
2. **Applica diagnostic-navigator** per una prima diagnosi Px (se ci sono abbastanza sintomi)
3. **Crea la nota** nel vault: `02 - Progetti/[Cliente]/Content - Client World Model [Cliente].md`
4. **Collega** alla nota di progetto (se esiste) o creala con il template progetto
5. **Aggiorna index.md** con l'entry

Se non ci sono abbastanza informazioni per una nota completa, crea comunque un **profilo minimo**:
- Nome cliente, settore, referente, contesto
- Campo "Gap informativi" con le domande da fare
- Stato: `Bozza`

### Caso B — Aggiornamento dopo call/meeting

1. **Leggi il CWM esistente** dal vault
2. **Identifica cosa è cambiato:** nuovi stakeholder, nuove decisioni, evoluzione della diagnosi
3. **Applica patch** alla sezione pertinente (Cronologia Interazioni, Stakeholder, Decisioni, Rischi)
4. **Se la diagnosi cambia** (es. da P2 a P2+P5), aggiorna la sezione "Contesto Problematico"
5. **Aggiorna lo stato** a `In aggiornamento` e, dopo revisione del consulente, a `Acquisito`

### Caso C — Secondo progetto sullo stesso cliente

1. **Leggi il CWM esistente** — contiene lo storico e le dinamiche
2. **Verifica coerenza:** la nuova diagnosi è compatibile con quella storica?
3. **Aggiorna il CWM:**
   - Aggiungi il nuovo progetto in `## 2. Storico Relazione` → Progetti attuali
   - Aggiorna il problema diagnosticato se il nuovo progetto tocca un Px diverso
   - Aggiungi nuovi stakeholder se presenti
4. **Crea una nota di progetto separata** per il nuovo intervento (es. `Progetto - [Cliente] [Tema2]`)
5. **Il CWM rimane la fonte unica** del "ritratto cliente" — i progetti sono viste parziali

### Caso D — Query: "cosa sappiamo di X?"

1. **Cerca** `Content - Client World Model [X]` nel vault
2. Se trovato, **leggi le sezioni 1–7** (profilo, storico, stakeholder, diagnosi, decisioni, rischi, tensioni)
3. **Sintetizza** in un paragrafo: chi è il cliente, cosa abbiamo fatto, qual è la situazione attuale
4. Se NON trovato, **cerca** tutte le note che menzionano il cliente (progetti, content, artefatti) e costruisci un profilo provvisorio

## Regole di coerenza

1. **Un cliente, un CWM.** Anche se ci sono 5 progetti attivi, il CWM è uno solo — contiene lo storico completo
2. **Aggiorna prima di ogni incontro.** Se il consulente dice "domani vedo X", carica il CWM e produci un brief di aggiornamento
3. **Non cancellare lo storico.** Le decisioni passate e le tensioni registrate non si rimuovono — si aggiorna il contesto (es. "tensione risolta il GG/MM")
4. **Separa fatti da interpretazioni.** Le tensioni relazionali vanno nella sezione apposita, non mescolate ai dati oggettivi
5. **Collega sempre al project note principale** con wikilink `[[Progetto - Nome|Vai al progetto]]`

## Output tipici

### Brief pre-incontro (output per il consulente)
```
## Brief cliente: [Nome]

### Situazione attuale
[paragrafo: cosa sta succedendo, qual è lo stato dell'arte]

### Stakeholder presenti all'incontro
- [Nome] ([ruolo]) — [stato relazione: calda/fredda/neutrale]
- [Nome] ([ruolo]) — ...

### Decisioni in sospeso
1. [decisione] — in attesa di [cosa/chi]

### Rischi da tenere d'occhio
- [rischio] — [perché è critico oggi]

### Domande da non dimenticare
1. [domanda basata sui gap informativi del CWM]
2. [domanda su tensioni in evoluzione]
```

### Sintesi cliente (output rapido)
```
[Cliente] | [settore] | [dimensione] | Relazione: [da X anni]
Diagnosi: [Px] | Interventi: [Ix] | Stato: [attivo/in pipeline/chiuso]
Referente: [Nome] | Sponsor: [Nome]
Tensioni attuali: [sì/no — se sì, breve descrizione]
```

### Rilevamento cross-cliente (output avanzato)
Puoi anche identificare pattern che si ripetono tra clienti (es. "P2 con resistenza culturale P3" è un pattern osservato su clienti reali). Quando lo fai, **non condividere dettagli specifici** — parla di pattern strutturali, non di casi nominativi.

## Esempio di utilizzo

**Input:** "Appena finito call con Giovanni di IPZS. Vogliono rifare il sistema di assessment delle competenze. L'IT ha già comprato una piattaforma AI ma HR non è stata coinvolta."

**Output:**
```
## Brief cliente: IPZS

### Situazione attuale
Secondo incontro con IPZS. Hanno una piattaforma AI già acquistata dall'IT per assessment competenze, ma HR non coinvolta. Pattern simile a P2 (AI senza strategia).
Diagnosi attuale: P2 (primario) + P5 (readiness) da confermare.

### Decisioni in sospeso
- Nessuna decisione formale — siamo in fase di assessment/proposta

### Domande da non dimenticare
1. Chi ha scelto la piattaforma AI in IT? Con quali criteri?
2. HR è stata informata dopo l'acquisto? Qual è la sua reazione?
3. C'è un progetto pilota già calendarizzato o è tutto in fase esplorativa?

### Nota per il consulente
Il CWM IPZS va aggiornato: questa call cambia la diagnosi da "assessment competenze" a "P2 con governance assente". Consiglio di aggiornare la sezione "Contesto Problematico" e "Cronologia Interazioni". Vuoi che lo faccia?
```

## Relazione con le altre skill

- **diagnostic-navigator** → produce la diagnosi Px che alimenta la sezione "Contesto Problematico" del CWM
- **intervention-architect** → usa il CWM per calibrare le opzioni d'intervento in base a storico e maturità
- **proposal-designer** → si basa sul CWM per scrivere offerte contestualizzate (contesto, storico, fiducia già costruita)