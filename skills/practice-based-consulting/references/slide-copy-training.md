# Slide-Ready Copy per Corsi & Master (copy da incollare in slide)

Classe di lavoro: l'utente chiede **testo pronto per una slide** relativo ai suoi corsi/master/workshop — descrizioni di giornate, sintesi di attività, bio/sintesi docenti, testi introduttivi. Trigger tipici: *"descrizione da inserire in una slide introduttiva"*, *"sintesi delle attività di X"*, *"summary degli output della giornata"*.
Complementare a `workshop-lecture-design.md` (che progetta LE STRUTTURE dei workshop): qui si scrive la COPIA da presentare.

## Regole utente (non negoziabili)

1. **Max 5 righe** per descrizioni da slide (salvo richiesta esplicita di lunghezza diversa).
2. **Pronto all'uso, zero editing**: frasi fluide e complete, una riga per fase/attività. Niente elenchi puntati lunghi, header markdown, tabelle o parentetiche tecniche nella copia.
3. **Italiano**, tono narrativo-professionale: apertura d'impatto che cattura il metodo del corso, poi attività in sequenza, poi output attesi.
4. **Focus ontologico/semantico** (per i corsi PM/AI dell'utente): il testo deve ruotare attorno all'**ontologia del ruolo del PM** e alla distinzione *giudizio umano vs struttura delegabile all'AI* — non ai tool. Se l'utente chiede "ancora più incentrata sul tema ontologico", eliminare riferimenti a strumenti e logistica.
5. **Compressione iterativa**: l'utente chiederà "ancora più sintetica". Accorciare subito, senza difendere la versione lunga. Tenere pronte versioni a 3 e a 2 righe.
6. **Incorporare SEMPRE i redesign/attività forniti in chat**: sono la fonte più aggiornata, prevalgono sulle note vault datate.
7. **Nomi framework esatti**: Name-Same-Fame-Pain-Aim-Game, Automate/Assist/Augment, i 5 layer ontologici (Identity, Domain, Memory, Entity, Execution), "L'impreparazione è il metodo", "L'AI senza metodo è un amplificatore di niente".

## Workflow

1. Recuperare contesto: vault `02 - Progetti/<Nome Progetto>/` (note `Progetto -`, `Content -`, `Q&A -`), mnemosyne, `session_search`.
2. Se l'utente incolla un redesign delle attività, riscrivere IL testo incorporando quelle fasi (verificare con lui se serve conferma).
3. Struttura tipica di una descrizione giornata: apertura d'impatto → attività in sequenza (1 riga ciascuna) → output attesi → metodo/filosofia del corso in chiusura.
4. Consegnare il solo testo, in blocco unico, senza commenti metacomunicativi ("ecco fatto", "vuoi che...").
5. Su richiesta, fornire varianti: più sintetica (3 righe), più ontologica, più commerciale.

## Pitfalls

- **File .gdoc/.gsheet nel Drive = placeholder cloud**: la lettura diretta fallisce con "Resource deadlock avoided" finché il file non è materializzato localmente. Non bloccarsi: usare le note vault che distillano i documenti Google (es. `Content - Client World Model TAG 2026.md`, `Content - Onboarding Master Advanced PM AI Automation.md`).
- **Non citare logistica interna** (orari, compensi, pagamenti) in copia da slide salvo richiesta.
- **Stack aggiornato**: per il master TAG lo stack definitivo è **Claude + n8n + Jira + Google Drive** (28/08/2026). Non riesumare Zapier o ChatGPT centralizzato negli output.
- **Docenti**: i nomi e i contenuti docenti si aggiornano in continuazione (es. Fullone = arco "Oltre il prompt / pensiero critico"; Malaguti = co-facilitatrice). Verificare sempre le ultime note prima di scrivere bio.

---

# Contesto Master TAG "Advanced PM & AI Automation" (Fall 2026)

Master Talent Garden, coordinamento scientifico Filippo Scorza. Start 23/10 (Experience Day), End 12/12 (Demo Day). Stack: Claude + n8n + Jira + Google Drive.

## Redesign prima giornata in presenza (24/10, Experience Day — fornito dall'utente)

**Fase 1 – Warm-up e allineamento del team**: crearsi come squadra, non esecutori. Raccontarsi esperienze passate, progetti falliti, motivazioni personali. Framework **Name-Same-Fame-Pain-Aim-Game** per presentarsi in 90 secondi. Obiettivo: fiducia e linguaggio comune prima del problema.

**Fase 2 – Discovery della challenge**: domande mirate al Project Owner — problema concreto, stakeholder (chi decide / chi subisce / chi finanzia), vincoli operativi (tempo, budget, cultura interna). Registrare, trascrivere, sintetizzare tutto in **una frase condivisa firmata dal team**. Definire **KPI, decision log, definition of done, fonti dati** disponibili.

**Fase 3 – Mappatura dei 5 layer dell'ontologia del PM**:
- **Identity** — mandato, valore, decisioni non delegabili
- **Domain** — glossario operativo e semantica del ruolo
- **Memory** — lesson learned, pattern, errori ricorrenti
- **Entity** — stakeholder, deliverable, strumenti, relazioni
- **Execution** — processi chiave, trigger, punti critici

Segue il **Manifesto**: partire da casi concreti, mappare processi in sequenza, distinguere giudizio da struttura, identificare dove l'AI supporta senza sostituire. Output di giornata: 2 pain point reali selezionati per i moduli successivi + gruppo formato.

## Sintesi Francesco Fullone (per slide)

Caso reale enterprise (Jira + FreshDesk, richieste L1): agente Claude legge SLA, verifica FAQ, redige risposte con **human-in-the-loop** (compliance ISO 9001) → **time-to-deploy dei bug ridotto di 1/3**. In aula: metodo per evitare che l'AI amplifichi errori — riconoscere l'**effetto specchio** degli LLM, validare output, distinguere delega da giudizio. Lezione PM su **agenti da prompt + skill + orchestrazione**, materiali su goal system di Claude e RAG. Ruolo: docente arco 2 / prompting critico.

## Fonti nel vault

- `02 - Progetti/Advanced PM AI Talent Garden/Progetto - Advanced PM AI Talent Garden.md` — scheda progetto completa (struttura, archi, faculty, pricing)
- `Content - Client World Model TAG 2026.md` — program design, meeting notes, stakeholder, criticità
- `Content - Onboarding Master Advanced PM AI Automation.md` — stack definitivo, account, pre-work
- `Q&A - Sessione Candidati 15 Settembre.md` — domande/risposte ammissione (utile per copy promozionale)
- Google Drive: `Progetti/2026/Tag Master Advanced AI PM/` (slide, workshop apertura, docenti)