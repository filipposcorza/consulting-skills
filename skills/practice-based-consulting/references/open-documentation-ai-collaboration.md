# Open Documentation of AI‑Human Collaboration — Transparent Replication

## Pattern: Document and share the methodology of AI‑human co‑creation as a public artifact (blog post, GitHub repo) to embody transparency and enable replication.

### Trigger
- The user wants to **open‑source the method** behind an AI‑co‑created artifact (preface, book, article).
- The user asks: “Potremmo creare un blog post sul mio sito che contiene le note metodologiche” / “Fornire tutte le informazioni per replicare il nostro metodo”.
- The collaboration itself is a **live demonstration** of the book’s thesis (e.g., transparency, human‑AI partnership).
- The user values the **open‑source philosophy** of Hermes Agent and wants to extend it to workflows.

### Why it works
1. **Demonstrative transparency** – Shows rather than tells: the process of co‑creation is documented openly, proving the feasibility of ethical AI integration.
2. **Educational value** – Others can replicate the method, amplifying impact beyond the single artifact.
3. **SEO/content marketing** – A detailed case study attracts organic traffic from professionals interested in AI collaboration.
4. **Community building** – Invites feedback, forks, and improvements via GitHub (open‑source ethos).
5. **Strengthens the book’s thesis** – If the book argues for transparent AI integration, the documentation is itself evidence.

### Method

#### 1. Capture the collaboration in real time
- **Save all intermediate files** in the vault (`02 - Progetti/Libro/`).
- **Keep the session transcript** – use `session_search` later to extract exact prompts and tool calls.
- **Note the model, tools, and skills** used (e.g., `deepseek/deepseek‑v3.2`, `read_file`, `search_files`, `practice‑based‑consulting` skill).

#### 2. Produce two complementary artifacts
- **Polished artifact** – The final co‑created content (e.g., preface, chapter) in a clean, publishable format.
- **Methodological documentation** – A detailed, structured account of how the collaboration worked, including:
  - Model and provider
  - Tools invoked (with example calls)
  - Skills loaded (and why)
  - Vault files consulted (title, payoff, ontology notes, etc.)
  - Iterations (original draft → revisions → final)
  - Roles (human direction vs. AI execution)
  - Transparent declaration of AI co‑authorship

#### 3. Choose publishing channels
- **Blog post** (on user’s site) – Narrative format, aimed at a professional audience (CEO/HR/innovators). Includes:
  - Story of the collaboration (provocative hook)
  - The polished artifact (full preface)
  - Methodological box with technical details
  - Call‑to‑action (“try this yourself”)
- **GitHub repository** – Structured for replication:
  ```
  ai‑co‑creation‑example/
  ├── README.md          # Overview, steps, why it matters
  ├── preface/           # Final artifact & drafts
  ├── scripts/           # Helper scripts (e.g., page‑count estimator)
  ├── hermes‑config/     # Relevant skill files, memory snippets
  ├── vault‑samples/     *Anonymized excerpts from Obsidian vault
  └── LICENSE            # Open‑source license (Apache 2.0 / CC‑BY‑SA)
  ```
- **Both** – Blog post as narrative entry point, GitHub repo as technical companion.

#### 4. Include replication instructions
- **Step‑by‑step guide** to set up Hermes Agent, connect an Obsidian vault, load the `practice‑based‑consulting` skill.
- **Example prompts** that kickstart similar collaborations.
- **Troubleshooting** common pitfalls (vault path mismatches, missing Google API tokens, etc.).

#### 5. Link back to the book
- In the book itself, add a **QR code or shortlink** pointing to the blog post/repo.
- Make the documentation a **living extension** of the book’s message.

### Example from session (2026‑08‑04)
- **Artifact**: Preface to “La Tua Azienda È Già Morta. L'AI Lo Sta Solo Rendendo Ovvio.”
- **Methodological elements captured**:
  - Model: `deepseek/deepseek‑v3.2` (OpenRouter)
  - Tools: `read_file`, `search_files`, `skill_view`, `write_file`, `session_search`, `execute_code` (page‑count estimation)
  - Skills: `practice‑based‑consulting` (loaded for ontology/semantic lens)
  - Vault files: `Draft - Titolo e Payoff Copertina.md`, `Ontologia Professionale`, `Content - Ontologia e Semantica.md`
  - Iterations: Original preface → integration of “semantic and organizational semantics” → revised preface with machine‑readability section
  - Roles: Filippo defined direction, tone, provocation; Hermes Agent elaborated, structured, suggested metaphors, anchored to vault concepts
- **Outputs created**:
  - `Prefazione - Bozza co‑scritta.md` (clean version)
  - `Prefazione - Bozza co‑scritta con note.md` (preface + methodological box)
  - `Prefazione - Bozza revisionata.md` (integrated semantic‑organizational lens)
  - This reference note (`open‑documentation‑ai‑collaboration.md`)
- **Replication script**: `estimate_page_count.py` (calculates A5 page count from Markdown)

### Pitfalls
- **Over‑sharing IP** – Avoid publishing full vault notes that contain client‑confidential material. Use anonymized excerpts.
- **Too technical for blog audience** – Keep the blog post narrative‑driven; push detailed commands to GitHub.
- **Neglecting licensing** – Clearly state the license for both code and content (Apache 2.0 for code, CC‑BY‑SA for text).
- **Forgetting the human voice** – The documentation should still sound like the user, not a dry technical report.
- **Assuming one‑size‑fits‑all** – The method is a starting point; encourage readers to adapt it to their own contexts.

### Strategic insight: “Serve a non trasformarci in mere commodities”
The user’s remark underscores why open documentation matters:  
If we only sell tools/frameworks/enterprise subscriptions, we remain replaceable commodities.  
If we **open‑source the method** of thinking and collaborating with AI, we create a **differentiated practice** that cannot be copied by a tool alone.  
This aligns with the book’s thesis: competitive advantage lies in **making organizations machine‑readable** — i.e., explicit, semantically clear, collaboratively improvable.  
The documentation itself exemplifies that principle.