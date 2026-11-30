# Vault-to-Chapter Synthesis

**Pattern:** Take an existing, published piece by the user (LinkedIn article, newsletter, blog post) and weave it together with related vault materials into a coherent book chapter.

## When to use

- User shares an article they wrote and says "partiamo da questo per il capitolo X"
- User wants to stitch together existing newsletter content, vault notes, and external references into a structured chapter
- The content exists but needs a "filo logico coerente e razionale"

## Workflow

### Phase 1: Source acquisition

When the source is a LinkedIn article (paywalled/JS-rendered):

1. **Try r.jina.ai first** — it handles JS-rendered pages and extracts clean Markdown:
   ```
   curl -sL "https://r.jina.ai/PAYLOAD_URL" -H "User-Agent: Mozilla/5.0"
   ```
   r.jina.ai is more reliable than direct curl for LinkedIn because it renders JavaScript and strips paywall overlays.

2. **Fallback:** direct curl with browser User-Agent to extract meta description, LD+JSON, and `__INITIAL_STATE__`. LinkedIn does NOT expose full article body without auth — r.jina.ai is the primary method.

3. **Parse the result** — identify the article's core theses (usually 3-6 distinct argumentative nuclei). The article body is visible in the JS-rendered output even though the paywall covers it for human readers.

### Phase 2: Vault reconnaissance

Run broad vault searches to find:

1. **Newsletter versions** — the user may have a more detailed newsletter version of the same article in `03 - Branding/Newsletter/`
2. **Book structure files** — look in `02 - Progetti/Libro/` for:
   - `Revisione struttura "..."` — the full book outline with chapter assignments
   - `Le Organizzazioni AI-Native` — thematic notes that may belong in the chapter
   - Any other `*.md` files whose tags include `libro` or match the article's themes
3. **Related newsletters** — other published LinkedIn articles on adjacent topics:
   - `Company as Code` (organizational codebase concept)
   - `La gerarchia non è un principio di management` (Dorsey/Botha routing concept)
   - `Perché il 99% delle aziende non è davvero AI-native` (Isenberg thesis)
4. **Content notes** — `00 - Inbox/Content - *` and `03 - Branding/Content/Content - *` for external references (Floridi, Harari, Talisman, Jorgenson)
5. **Stub notes** — `Stub/` for any draft/prompted content on the same topic

### Phase 3: Build the cross-reference table

For each vault resource, determine:
- Which section of the chapter it feeds
- Whether it's a primary source (the user's own writing) or secondary (annotated external reference)
- The specific concept or argument it contributes

Example table format:

| Vault resource | Chapter section | Role |
|---|---|---|
| Newsletter "L'AI non è un muletto magico" | Scheletro portante | Primary: supplies warehouse metaphor, AI-assisted vs AI-native, 4 domande |
| Newsletter "Perché 99% aziende faking AI" | §2-3 | Primary: Isenberg thesis, AI cannot run on vibes |
| Company as Code newsletter | §4 | Primary: companyconfig repository, 4 layers |
| Ontology Layer of Design note | §5 | Secondary: DOS concept, 7 components |
| Commenti LinkedIn (Savi) | §3 | Secondary: knowledge-as-power tension |

### Phase 4: Narrative threading

1. **Identify the spine:** The user's article is the backbone. Each section of the chapter extends a nucleus from the article.
2. **Add connective tissue:** Where the article jumps between concepts, use vault materials to flesh out the transition.
3. **Sequence logically:**
   - Open with the strongest metaphor from the article (the warehouse)
   - Build the diagnosis (AI-assisted vs AI-native)
   - Deepen with the "why" (leggibilità, condizioni, Isenberg)
   - Offer the solution (Company as Code, DOS, ontologia)
   - Close with provocation (le 4 domande, "capannone o magazzino?")
4. **Check coherence:** Every section should answer "why does this follow from the last one?" — not just "what else do I know about this topic."

### Phase 5: Propose, don't write (on first pass)

Unless the user explicitly asks for the full chapter text, deliver:
- The logical thread (what connects the materials)
- The section breakdown (what goes where)
- The cross-reference table (which material feeds which section)
- An offer to write the full chapter

This lets the user validate the structure before you invest in prose.

## Pitfalls

- **LinkedIn paywall:** Cannot fetch full article via direct curl. Always use r.jina.ai for LinkedIn Pulse articles. The API returns full Markdown content even behind the login wall.
- **Too many sources:** The user's vault is rich (80+ files in Stub, 30+ newsletters, 20+ libro notes). Don't overwhelm with quantity — pick the 5-8 most load-bearing materials.
- **No book structure exists:** If the user hasn't defined the book's chapter outline yet, build one from the revision document or infer it from existing vault note tags. The Revisione struttura file in `02 - Progetti/Libro/` is the canonical source.
- **Tone drift:** The user's articles are provocative and tagliente. Don't flatten to academic exposition. The chapter should read like an extension of the article, not a textbook.
- **Language:** The user writes in Italian for Italian audiences (CEO, HR). Keep all output in Italian unless explicitly asked otherwise.