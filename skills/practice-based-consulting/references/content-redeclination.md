# Content Re-declination — Reference

## Pattern: Restructure an existing document through a new conceptual lens using vault knowledge

### Trigger
User has an existing document (book outline, presentation, strategy doc) and wants to re-interpret it through a new lens (e.g. "ontologia e semantica", "AI era", "capitale semantico").

### Step-by-step

1. **Read the target artifact**
   - Google Doc: `python3 ~/.hermes/hermes-agent/skills/productivity/google-workspace/scripts/google_api.py docs get <DOC_ID>`
   - Extract DOC_ID from URL: `https://docs.google.com/document/d/<DOC_ID>/edit?tab=...`
   - The output is JSON with `title`, `documentId`, `body` fields

2. **Search the vault for thematic resonance**
   - `search_files(pattern="*ontolog*", target="files", path=<VAULT>)` — catch multiple inflections
   - `search_files(pattern="*semantic*", target="files", path=<VAULT>)` 
   - `search_files(pattern="*context*", target="files", path=<VAULT>)`
   - Also try author names: `*Floridi*`, `*Harari*`, `*Talisman*`
   - Framework/artefact names: `*Semco*`, `*Knowledge*`, `*Manifesto*`

3. **Read deeply — open candidate notes fully**
   - For the user Filippo, these are the key landing notes:
     - `Progetto Ontologia Professionale.md` — the P/I/F framework, glossary, manifesto
     - `Content - Ontologia e Semantica.md` — integrated Floridi+Harari+Talisman synthesis
     - `Content - Ontologia e AI.md` — Floridi's ontology lecture
     - `Content - Capitale semantico di Luciano Floridi.md` — semantic capital
     - `Content - Ontologie Context Graphs Semantic Layers (Talisman 2026).md` — technical ontology vs SL
   - Also check `02 - Progetti/Libro/` for existing book-related notes

4. **Extract the document's current anatomy**
   - Parse the Google Doc body — it's plain text but typically structured with numbered sections
   - List what exists: titles, sub-topics, flow

5. **Map vault concepts onto the structure**
   - For each original section, ask: "What does this look like through the new lens?"
   - Some sections get reinterpreted, some get promoted (new lens makes them more central), some get demoted or dropped
   - The new lens may introduce entirely new sections

6. **Produce the restructured outline**
   - Part/Chapter headers with the new lens applied
   - Each section annotated with:
     - Vault source that inspired the new framing
     - What it replaces/changes from the original
   - End with a "meta-shift" paragraph: what fundamentally changes about the document's thesis

### Example (from session 2026-08-04)
Original: "Aziende Rotte" book outline (12 chapters from Perplexity)
New lens: "evoluzione organizzativa ai tempi dell'AI con ontologia e semantica"
Result: 6-part, 13-chapter structure where ontology is not a chapter but the transversal lens
Key vault sources used: Ontologia Professionale (P/I/F), Floridi (capitale semantico, AI come interfaccia semantica), Harari (AI agente, AI nativo burocratico), Talisman (semantic layer vs ontologia, context graph, PKO)

### Chapter creation and index integration

When the re-declination produces a new chapter for a book (like "Aziende Rotte"):

1. **Download Google Doc as plain text**  
   Use `drive download` with `--export-mime text/plain` for direct text extraction:
   ```
   python3 ~/.hermes/hermes-agent/skills/productivity/google-workspace/scripts/google_api.py drive download <DOC_ID> \\
     --export-mime text/plain --output /tmp/doc.txt
   ```
   This bypasses the JSON structure of `docs get` and yields clean paragraph text.

2. **Extract the target section**  
   Scan the downloaded text for the relevant chapter heading (e.g., `grep -n \"12 scenari di futuro e AI\" /tmp/doc.txt`) and read lines around it.

3. **Write the chapter file**  
   Place the new chapter in the book’s project folder (e.g., `02 - Progetti/Libro/`) with frontmatter:
   ```yaml
   ---
   data: YYYY-MM-DD
   stato: bozza
   tags:
     - libro
     - AI
     - scenari
     - futuro
     - organizational-design
   type: capitolo
   ---
   ```
   Maintain the user's provocative tone, integrate vault concepts (ontology, semantic capital, AI agent), and include practical questions for leaders.

4. **Update the book’s index**  
   Locate the book’s structure document (e.g., `Revisione Aziende Rotte.md`) and insert a row for the new chapter in the integration map:
   ```
   || [[12 scenari di futuro e AI]] | Cap. 4bis |
   ```
   Use the same indentation level as surrounding rows (single `|` for top-level entries, double `||` for nested entries).

5. **Verify placement**  
   Open the index file and confirm the new entry fits logically within the part/chapter numbering.

### Pitfalls
- **Lens overreach**: Don't force the new lens onto every section. Some parts of the original may genuinely not need re-declination.
- **Knowledge dump**: The output is a restructured artifact, not a vault summary. Cite sources briefly, don't quote entire notes.
- **Lost original value**: Ensure the re-declination preserves what was good about the original — the new lens should enrich, not erase.
- **Language**: The user communicates in Italian for this kind of work. Produce the restructuring in Italian.
