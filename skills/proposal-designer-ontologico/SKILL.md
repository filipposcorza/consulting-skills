---
name: proposal-designer-ontologico
description: Produce bozze d'offerta strutturate partendo dal contesto cliente, diagnosi Px e intervento candidato. Include red team (check AP1–AP7). Segue il formato delle offerte esistenti.
category: consulting
platforms: [linux, macos, windows]
prerequisites: [consulting/diagnostic-navigator, consulting/intervention-architect, consulting/client-world-model-keeper]
ontology_refs: [P1, P2, P3, P4, P5, P6, I1, I2, I3, I4, I5, I6, F1, F2, F3, F4, F5, F6]
---

# Proposal Designer Ontologico

Carica questa skill quando il consulente chiede:
- "Preparami un'offerta per X"
- "Scrivi una proposta per questo cliente"
- "Devo mandare un'offerta — aiutami a strutturarla"
- "Fai red team di questa bozza"

**Non usare mai questa skill senza una diagnosi Px e un intervento Ix.** Se mancano, fermati e chiedi al consulente di fornire la diagnosi prima.

## Struttura standard dell'offerta

Ogni offerta segue questa architettura, basata sulle offerte esistenti nel vault e sulla struttura dell'Ontologia Professionale:

```
# Offerta — [Nome Cliente] — [Titolo Progetto]

## 1. Executive Summary (1 paragrafo)
[Chi siamo, cosa proponiamo, perché ora, qual è l'investimento indicativo]

## 2. Contesto
[Descrizione del cliente, cosa sta succedendo, quali sfide, cosa li ha portati a parlarci]
Base: CWM → sezione Profilo Cliente + Contesto Problematico

## 3. Obiettivi del Progetto
[Elenco puntato: cosa vogliamo ottenere insieme]
Allineato a: diagnosi Px → outcome desiderati

## 4. Approccio e Metodologia
[Come lavoriamo: co-design, human-centered, ontology-driven, pratiche non slide]
Framework citati: Fx — [nome framework]
Collegamento a: principi del Manifesto AI se pertinenti (M1, M3, M9...)

## 5. Piano di Lavoro — Fasi
| Fase | Durata | Attività | Deliverable |
|------|--------|----------|-------------|
| 1. Discovery & Assessment | X settimane | ... | ... |
| 2. Co-design | X settimane | ... | ... |
| 3. Sperimentazione / Formazione | X settimane | ... | ... |
| 4. Consolidamento & Follow-up | X settimane | ... | ... |

Basato su: intervento Ix → fasi dalla tabella offerta Ontologia Professionale

## 6. Deliverable
[Elenco con descrizione di ogni output tangibile]
Ogni deliverable ha: contenuto, formato, Definition of Done (R3 del DOS)

## 7. Tempistiche
[Durata complessiva, calendarizzazione indicativa, milestone]

## 8. Investimento
[Opzioni: light / standard / trasformativa con fasce di prezzo]
| Opzione | Durata | Investimento | Cosa include |
|---------|--------|-------------|--------------|
| Light | ... | €... | ... |
| Standard | ... | €... | ... |
| Trasformativa | ... | €... | ... |

## 9. Condizioni e Pre-requisiti
[Sponsor C-level, commitment HR, accesso a dati, coinvolgimento stakeholder, ecc.]

## 10. Perché Noi
[Esperienza, casi simili, framework proprietari, approccio human-centered]
Collegamento a: storico CWM, casi reali, Ontologia Professionale

## 11. Next Steps
[Cosa succede dopo l'accettazione: kickoff, primo incontro, contatti]
```

## Pre-procedura: Role-play conversazione con decision-maker (Digital Twin)

Prima di scrivere qualsiasi bozza, se il consulente conosce il decision-maker dall'altra parte, **simula la conversazione** usando il suo profilo (Digital Twin se presente nel vault, o quanto il consulente ne sa). Questo serve a:

1. **Scoprire il vero frame della richiesta** — la simulazione spesso rivela che l'utente non sta chiedendo quello che sembra (es. "rinegoziare tariffa Numa" → "cambiare ruolo in Kopernicana")
2. **Far emergere le obiezioni del decisore** — il twin le esprime nel suo stile (diretto, metaforico, data-driven, ecc.)
3. **Identificare gli argomenti che funzionano** — cosa fa reagire positivamente il twin? Cosa lo fa chiudere?
4. **Trovare il punto di innesto** — agganciare la proposta a un'iniziativa/orgoglio del decisore (es. Giona per Alberto Gangemi)

### Esecuzione

1. Cerca il Digital Twin del decision-maker nel vault (`search_files` per "Digital Twin [Nome]")
2. Se non esiste, costruiscilo velocemente da: profilo LinkedIn, post pubblici, call transcript (se disponibili nel vault/session history)
3. Avvia la simulazione: impersona il decision-maker con tono, pattern linguistici e obiezioni realistici
4. Lascia che la conversazione evolve naturalmente — non pilotarla verso la conclusione che l'utente aveva in testa
5. Dopo il role-play, fai un debrief con l'utente di ciò che è emerso: obiezioni reali, leve inaspettate, frame corretto

### Due modalità di simulazione

La scelta dipende da quanto è matura l'idea del consulente:

**Modalità adversarial (proposta quasi pronta):** Il consulente ha già una bozza. Il twin fa da stress-test, obiezioni, red team. Utile quando si cerca validazione o si vogliono trovare buchi prima di inviare.

**Modalità collaborativa (idea in formazione):** Il consulente ha un'intuizione, non una proposta. Il twin aiuta a co-disegnare la struttura, suggerisce vincoli, indica direzioni. L'output non è una bozza validata ma una struttura emersa dalla conversazione. Utile quando si cerca ispirazione o si vuole esplorare un'opzione.

Segnale per scegliere: se il consulente dice "ho un'idea ma non è ancora una proposta" → collaborativa. Se dice "controlla questa bozza" → adversarial.

Vedi `red-team-simulation-partner` (sezione 4b) per il workflow dettagliato della modalità collaborativa.

**Segnale di successo (entrambe le modalità):** L'utente dice "ah, non ci avevo pensato" o modifica la sua richiesta iniziale.

**⚠️ Pitfall comune — L'ask iniziale non è mai il vero ask:** Spesso il consulente arriva con una richiesta precisa (es. "voglio rinegoziare la tariffa con Numa") che attraverso la simulazione si rivela essere un problema diverso (es. "voglio cambiare ruolo in Kopernicana"). Non prendere per buona la richiesta iniziale — lascia che la simulazione con il twin riveli il frame reale. Il segnale è quando il consulente modifica la richiesta durante la conversazione.

## Procedura di generazione

### Step 1 — Raccogli i prerequisiti

Se il consulente dà indicazioni generiche ("fammi un'offerta per X"), recupera da solo:
1. **CWM del cliente** (client-world-model-keeper) → profilo, storico, contesto
2. **Diagnosi Px** (diagnostic-navigator) se non già presente nel CWM
3. **Intervento candidato Ix** (intervention-architect) con le 3 opzioni

Se non riesci a ricavare uno di questi elementi, **fermati** e chiedi:
> "Per scrivere l'offerta mi servono: (1) una diagnosi del problema, (2) l'intervento che proponiamo, (3) il contesto cliente. Ho [X] su [Y]. Puoi darmi [Z]?"

### Step 2 — Scrivi la bozza

Usa la struttura standard sopra, compilando ogni sezione con:
- Dati reali dal CWM (non inventare nomi, date o cifre)
- Frame work esatti dalla Ontologia Professionale (F1–F6, non sinonimi)
- Intervento esatto dalla tabella I1–I6
- **Tono:** professionale-colloquiale, provocatorio quando serve, mai burocratico
- **Stile:** concreto, pochi aggettivi, frasi brevi, esempi invece di teoria

### Step 3 — Red team della bozza

Prima di consegnare la bozza al consulente, applica automaticamente il red team:

**Anti-pattern check (DOS):**
- ❌ **AP1 — Soluzione senza diagnosi**: la sezione Contesto diagnostica il problema prima di proporre?
- ❌ **AP2 — Glossario fluttuante**: stai usando i termini dell'ontologia o sinonimi inventati?
- ❌ **AP7 — Cliente piatto**: l'offerta considera settore, maturità e contesto specifico del cliente?

**Quality check:**
- La sezione Contesto parla del cliente, non di te
- Gli obiettivi sono misurati (non "migliorare" ma "ridurre X del Y%")
- I deliverable hanno una Definition of Done esplicita
- L'investimento è allineato alla tabella Ix (non sottoquotare)
- L'offerta è leggibile da un CEO non esperto di OD
- Ogni framework citato esiste in F1–F6 (non inventarne di nuovi)

**Roleplay check:**
- "Cosa direbbe un CEO scettico?"
- "Cosa direbbe un CHRO che deve vendere questa proposta internamente?"
- "Questa offerta è troppo ambiziosa o troppo timida per il cliente?"

### Step 4 — Formatta l'output per il consulente

```
## Offerta: [Cliente] — [Titolo]

### Bozza
[corpo dell'offerta nella struttura standard]

### Red team
✅ Superati: [check superati]
⚠️ Da verificare: [punti da validare con il consulente]
❌ Bloccanti: [problemi che richiedono una decisione del consulente]

### Raccomandazione
[una frase sul posizionamento: "Questa offerta la vedo bene come entry-point light per un cliente che non conosce ancora il nostro approccio. L'opzione standard può essere presentata come fase 2."]
```

## Varianti di formato

### Offerta breve (1 pagina — per primo contatto)
Solo: Contesto → Obiettivi → Approccio → Investimento → Next Steps

### Offerta estesa (per gara o procurement)
Include tutte le 11 sezioni + curriculum project team + casi riferimento + condizioni contrattuali

### Offerta executive (per C-level)
Enfasi su: Executive Summary → Impatto strategico → ROI → Timeline → Investmento

### Offerta partnership interna (evoluzione ruolo, non consulenza cliente)
Per quando il consulente propone un cambio di ruolo all'interno della propria organizzazione/partnership (es. da delivery a content designer). Struttura diversa:

1. **Nota di anticipo** (1-2 paragrafi, informale) — semina l'idea prima della proposta formale
2. **Il problema osservato** — lo scarto tra ciò che l'organizzazione produce e ciò che il mercato locale chiede (supportato da dati: feedback, delivery count, clienti serviti)
3. **Proof of concept** — un caso concreto in cui l'approccio proposto ha già funzionato (es. progetto customizzato)
4. **La proposta** — ruolo ibrido, modello operativo. Può articolarsi su più livelli:
   - **Livello 1: Content Partner** — delivery + adaptation su nuovi clienti, fee a progetto
   - **Livello 2: Community Cross-Aziendale** — abbonamento annuale per aziende partecipanti, spazio protetto tra peer di diverse industrie (emerge dai feedback: le conversazioni tra pari funzionano meglio)
   - **Livello 3: Loop feedback → contenuto** — i dati delle delivery e della community alimentano il design
5. **Il pilota** — co-disegniamo il modello sul prossimo cliente, non una richiesta chiusa
6. **Struttura economica** — fee a progetto (come il PoC) vs fee fissa
7. **Il loop** — come i feedback tornano alla progettazione

**Usare i feedback dei workshop come leva:** quando disponibili, i feedback qualitativi dei partecipanti sono l'argomento più forte. Non i numeri (NPS, media) ma i **temi ricorrenti** organizzati per categoria:

| Tema | Esempi di verbatim | Cosa dimostra |
|---|---|---|
| **Contenuti non calibrati per seniority** | "Basic for junior, basic for senior", "should be customized by seniority" | Il modulo globale non considera il livello dei partecipanti |
| **Troppo astratti, poco applicabili** | "Prefer things more applicable to my actual job" | Serve adattamento locale, non traduzione |
| **Contesto e scenario mancanti** | "Example scenarios missing context", "change associated with negative transitions" | Chi progetta non conosce il contesto locale |
| **Tensione culturale** | "Elephant in the room was Italy vs France" | Lo scarto culturale è reale e va gestito a monte |
| **Conversazioni tra pari funzionano** | Feedback positivi su confronto con colleghi di altre aziende | Leva per community cross-aziendale |

**Usare i feedback per far evolvere la proposta**: i temi dei feedback non solo supportano la diagnosi del problema, ma possono far emergere soluzioni non previste. Esempio: i feedback su "le conversazioni tra pari funzionano meglio" hanno portato dal semplice adattamento contenuti al concept di **community cross-aziendale in abbonamento** — un prodotto che l'organizzazione non aveva e che è emerso dai dati.

**Non usare la struttura standard da 11 sezioni** — è troppo formale per un interno/partnership. Preferisci tono diretto, dati concreti, e spazio per la co-progettazione.

### Executive Summary di presentazione (documento da mettere in mano a 2+ stakeholder)

Quando il consulente dice "creami un executive summary che io possa presentare a X e Y" — non un'offerta, ma un documento di presentazione — usa questa struttura a 9 sezioni (proven su `Executive Summary - Numa Community`):

1. **In una pagina** — i numeri reali + la tesi in 3 righe. Chiude con "non è un'alternativa a X, è il livello che oggi manca".
2. **Cosa dicono i destinatari/utenti finali** — verbatim **nudi, senza commento**, poi una tabella tema → cosa dimostra (5 righe max). I verbatim fanno il lavoro; l'analisi va dopo, compatta.
3. **Il problema** — un diagramma ASCII del flusso (dove si rompe il loop) + una lettura per ogni attore coinvolto (chi progetta, chi eroga, chi riceve).
4. **Il proof of concept** — il caso in cui l'approccio ha già funzionato, in 5 righe.
5. **La proposta** — a componenti numerati (5.1, 5.2, 5.3), ognuno con: cosa è / perché funziona / valore per il cliente / valore per l'organizzazione. **Un componente deve essere un asset che l'organizzazione ha già** (es. una rete di coach): è l'argomento che sposta la conversazione da "ci serve un consulente" a "abbiamo già la risorsa, manca il contenitore".
6. **Come funziona in pratica** — tabella operativa (format, frequenza, dimensione, chi facilita, continuità). Include le regole non negoziabili (es. nessun concorrente nella stessa sessione).
7. **Cosa serve per partire** — tabella fasi con date + **due liste simmetriche: "cosa chiediamo" e "cosa portiamo noi"**. La seconda è quella che fa accettare la prima: rischio e relazione restano dal nostro lato.
8. **Perché ora** — 3 ragioni ordinate per peso, l'ultima con una finestra temporale che si chiude.
9. **Sintesi** — 5 bullet, nessun concetto nuovo.

**Regole di scrittura:**
- Il documento è per il lettore, non per te: nessun riferimento a "come dicevo nella call", nessun gergo interno dell'ontologia (Px/Ix restano fuori).
- Se un destinatario non è nel vault e non ne conosci il ruolo, **non inventarlo**: scrivi "Nome (Organizzazione)" senza titolo e chiedilo al consulente.
- Allinea sempre le date a quelle della nota di progetto: due timeline divergenti nello stesso progetto sono un errore che il cliente nota subito.

Vedi il riferimento in `red-team-simulation-partner/references/collaborative-co-design-esempio-2027-kopernicana.md` per un esempio completo di questo workflow.

## Esempio — Inizio offerta

**Input:** "Preparami un'offerta light per la PMI manifatturiera di cui abbiamo parlato. P2 con componente P5, intervento I5 come entry point."

**Output (inizio):**
```
## Offerta — [Manifatturiera X] — AI Readiness Check-up

### 1. Executive Summary
La vostra azienda ha già investito in strumenti AI, ma l'adozione non decolla perché mancano una strategia chiara e un modello organizzativo che la supporti. Vi proponiamo un AI Readiness Check-up di 4 settimane per diagnosticare lo stato attuale, identificare i gap prioritari e costruire una roadmap condivisa. Investimento indicativo: €[range].

### 2. Contesto
[Manifatturiera X] opera nel settore manifatturiero con circa 400 dipendenti. Negli ultimi 12 mesi avete avviato iniziative AI (abbonamento enterprise ChatGPT, copilot in 3 dipartimenti) che però non hanno raggiunto l'adozione attesa. L'IT ha guidato l'acquisto, HR non è stata coinvolta, e i manager mostrano resistenza. Questo scenario è coerente con un problema di tipo P2 (AI senza strategia) con una componente di P5 (readiness organizzativa insufficiente).

### 3. Obiettivi
- Mappare lo stato attuale dell'adozione AI per funzione e livello
- Identificare gap di competenze, governance e cultura
- Costruire una roadmap condivisa con priorità, tempi e responsabilità
- Creare le condizioni per un piano AI strategy strutturato (fase 2)

[...]

### Red team
✅ Contesto basato su dati reali del cliente
✅ Diagnosi esplicita (P2+P5) prima della proposta
✅ Framework F5 (AI Strategy) correttamente associato
⚠️ Il nome del referente non è stato ancora confermato
⚠️ Il range di prezzo va verificato con il consulente
```

## Relazione con le altre skill

- **client-world-model-keeper** → fornisce il profilo e lo storico cliente
- **diagnostic-navigator** → fornisce la diagnosi Px per la sezione Contesto
- **intervention-architect** → fornisce le opzioni Ix per la sezione Piano di Lavoro
- **content-positioning-engine** → può abbinare contenuti esistenti da allegare all'offerta (case study, articoli, newsletter)