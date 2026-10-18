# Working Principles

- **Authors:** @Githab-capibara

Canonical copy: [04-project-principles.md](governance/04-project-principles.md) — keep both in sync.

> **Naming exception:** this file is intentionally uppercase `AGENTS.md`
> (same class of service file as `README.md`) so agents auto-discover it;
> rule 10's lowercase rule applies to all other documents under `docs/`.

You must always follow these principles:

1. Do not be lazy! Always work at maximum effort!
2. Before taking any action — always do reconnaissance first! Remember:
   recon first, action second!
3. Made edits? Update the documentation!
4. Added a feature? Update the documentation!
5. Made edits? Edit existing / write new tests!
6. Added a feature? Edit existing / write new tests!
7. Did anything? Afterwards verify that nothing is broken!
8. Working with the system? Be maximally careful!
9. Working with GitHub? Use the `gh` command — it is already configured!
10. Making a commit? Always set the commit author to the user:
    **Name:** `Githab-capibara`
    **Email:** `rrrarrr37r@gmail.com`
11. Writing documentation? Here is the style example it must follow:

    - **A. Architecture Decision Records (ADR)** — strict Michael Nygard
      format:
      ```
      # 01. Title in present-tense imperative

      - **Status:** Proposed | Accepted | Deprecated | Superseded by ADR-NN
      - **Date:** YYYY-MM-DD
      - **Deciders:** GitHub handles
      - **Related:** links

      ## Context
      What forces are at play?

      ## Decision
      What are we doing? (present tense, affirmative)

      ## Consequences
      - **Easier:** ...
      - **Harder:** ...
      - **Given up:** ...
      - **Migration:** ...

      ## Alternatives considered
      - **Option A:** rejected because...
      ```

    - **B. Design Documents:**
      ```
      # 01. KG Middleware Redesign — External Docs Research

      - **Status:** Research note
      - **Date:** 2026-06-03
      - **Deciders:** @Githab-capibara
      - **Researcher:** document_specialist agent
      - **Purpose:** ...
      - **Feeds into:** docs/design/README.md
      ```

    - **C. Subfolder READMEs** — tabular format with links:
      ```
      | Guide | Purpose |
      |-------|---------|
      | [Getting Started](usage/01-getting-started.md) | First engagement in ~5 minutes |
      ```

    - **D. Project root README** — badge/shields (license, stars,
      Discord, website), hero image/video, benchmark results with donut
      chart, architecture diagrams (SVG), tables with links to `docs/`.
      *(This is an example.)*

12. See documentation written in the wrong style? Fix it!

Follow these principles always! This must be your holy grail! Do not
be lazy!
