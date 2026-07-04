---
title: Editing Guide — how this wiki works
type: reference
status: stable
updated: 2026-07-04
related:
  - ./note-template.md
  - ../README.md
  - ../../llms.txt
---

# Editing Guide

This is the constitution of the Utsho wiki. **Read it before adding or changing a note.** It applies
equally to human and LLM-agent editors. The design follows three mid-2026 conventions — Diátaxis (doc
structure), Zettelkasten atomic notes + Maps of Content (linking), and llms.txt (agent navigation). See
[Sources](../reference/sources.md#wiki-design).

## ⭐ Prime directive: edit once, reflect everywhere

**Every fact has exactly one canonical note. Everywhere else _links_ to it — it never restates it.** When a
fact changes you edit one file and the whole wiki is correct, because nothing else carried a copy. Duplication
is a bug: copies drift, and drift is how a wiki starts lying.

- **Facts** — a version, a benchmark, a definition, a decision, an anatomy, a rule — live in **one** note.
  About to write something explained elsewhere? **Link instead.**
- **Navigation blurbs** are the *only* permitted redundancy: MOC one-liners, glossary entries, and the single
  project sentence in `llms.txt` / `README.md` / `AGENTS.md`. Keep each to one line and point to the canonical
  note. Everything else is a fact and obeys the rule above.
- **Spot a restatement? Delete it and link.** That includes restated *instructions* — this guide is the only
  home for the rules; other files point here, they don't recite them.

**Canonical homes — reuse these, don't re-explain them:**

| Fact / topic | Canonical note |
|---|---|
| Project scope & the two locked decisions | [tutorials/00-decisions-and-scope.md](../tutorials/00-decisions-and-scope.md) |
| Lifecycle, scale numbers, reference oracles (nanoGPT/nanochat) | [explanation/how-llms-are-built-and-shipped.md](../explanation/how-llms-are-built-and-shipped.md) |
| Artifact anatomy & the SaaS→LLM mapping | [explanation/model-artifact-vs-runtime.md](../explanation/model-artifact-vs-runtime.md) |
| Weight formats & safetensors properties | [explanation/safetensors-vs-gguf.md](../explanation/safetensors-vs-gguf.md) |
| Serving engines | [explanation/inference-engines.md](../explanation/inference-engines.md) |
| Term one-liners | [reference/glossary.md](../reference/glossary.md) |
| Source URLs | [reference/sources.md](../reference/sources.md) |
| **The editing rules themselves** | **this file** |

When you add a new canonical fact, add its row here so the next editor links instead of duplicating.

## The rules

1. **One idea per note (atomicity).** A note captures a single concept, task, or lesson. If it grows past
   roughly one-and-a-half screens, or you find yourself writing "and also…" about a second topic, **split
   it** into two notes and link them. There is no limit to how much detail the wiki holds — only a limit on
   how much lives in one file.

2. **Every note belongs to exactly one Diátaxis quadrant** (the Golden Rule). Pick the folder by *reader
   intent*, not by topic:
   - **`explanation/`** — understanding-oriented. The *why* and the *theory*. Read while studying, away from
     the keyboard. (e.g. "why byte-level BPE", "artifact vs runtime".)
   - **`tutorials/`** — learning-oriented. A guided, start-to-finish lesson that is guaranteed to work. Read
     while learning by doing. (e.g. the phased build path.)
   - **`how-to/`** — task-oriented. A recipe to accomplish one real goal for someone who already knows the
     basics. (e.g. "export weights to safetensors".)
   - **`reference/`** — information-oriented. Dry, factual lookup. (e.g. glossary, config schema, sources.)
   - If a note seems to fit two quadrants, it is two notes.

3. **Links are relative markdown links.** `[Tokenizer](../tutorials/01-tokenizer.md)`. They render and are
   clickable on GitHub, in VS Code, in Obsidian, and are followable by any agent. Do **not** use
   `[[wikilinks]]` — GitHub's repo view shows them as literal text.

4. **Maintain backlinks by hand.** When you link A → B and the relationship is mutually useful, add A to B's
   `## Related` section too. This is the manual substitute for an auto-backlink panel; it keeps the graph
   traversable from both ends.

5. **Every folder `README.md` is a Map of Content (MOC) — keep it current.** When you add, rename, or remove
   a note, update the folder MOC in the same change. The MOC is the router; an unlinked note is a lost note.

6. **Keep `../../llms.txt` in sync** (repo root). If a note is central enough that an agent should discover
   it from the top, add a one-line entry there. Descriptions must be *specific* — "byte-level BPE tokenizer,
   theory + validation" not "about tokenizers".

7. **Date every claim that can go stale, and cite it.** Facts about tools, versions, benchmarks, or "the
   current best X" get a source link in [reference/sources.md](../reference/sources.md) and an `updated:`
   date in frontmatter. Stale knowledge presented as current is the one unforgivable error here. When you
   revise a fact, bump `updated:` and re-verify the source.

8. **Write terse, for a senior reader.** No filler, no throat-clearing, no restating the obvious. Prefer
   tables and lists over paragraphs. Every sentence should carry a fact or a decision.

## Frontmatter (required on every note)

```yaml
---
title: <human title>
type: explanation | tutorial | how-to | reference
status: stub | draft | stable
updated: YYYY-MM-DD
related:
  - ../relative/path.md
---
```

- **`status`** lifecycle: `stub` (title + intent only, a promise) → `draft` (usable, incomplete) →
  `stable` (trusted). Stubs are welcome — a linked stub marks a gap worth filling.

## Adding a note — the checklist

1. Copy [note-template.md](./note-template.md).
2. Put it in the correct quadrant folder; name it `kebab-case.md` (tutorials are numbered `NN-name.md`).
3. Fill frontmatter; set `status`.
4. **Check the canonical-homes table (prime directive).** If a fact already has a home, link to it — do not
   restate it. If your note introduces a new canonical fact, add its row to that table.
5. Write the body — one idea, terse.
6. Add a `## Related` footer with relative links; add reciprocal backlinks where relevant.
7. Add it to the folder MOC (`README.md`) and, if central, to `../../llms.txt`.
8. If it makes a stale-able claim, add the source to [sources.md](../reference/sources.md).

## Naming & layout conventions

- `kebab-case.md`, lowercase. Tutorials carry an order prefix (`01-`, `02-`).
- `_meta/` (underscore) holds wiki-machinery, not content — it sorts to the top and signals "not a note".
- One topic can appear in multiple quadrants (explanation of attention *and* a tutorial that builds it) —
  that's correct; link them via `## Related`.

## Related
- [Note template](./note-template.md) — copy this to start a new note.
- [Wiki home (root MOC)](../README.md) — the entry point this guide governs.
- [Sources](../reference/sources.md) — where stale-able claims are cited.
