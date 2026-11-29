# Project MRI

[![CI](https://github.com/luahelenammc/Project-MRI/actions/workflows/ci.yml/badge.svg)](https://github.com/luahelenammc/Project-MRI/actions/workflows/ci.yml)

## Governed context infrastructure for AI-assisted projects

Project MRI shows what an AI system is being asked to trust before that context becomes an answer, a tool call or an architectural decision.

> We do not just give AI more context. We build the source it should trust.

**Exploring the wider Moon AI ecosystem?** Start with the [Personalized AI Setup Bootstrap](https://github.com/luahelenammc/Moon-Cortex/blob/main/AI_ECOSYSTEM_BOOTSTRAP.md), a copy-ready guide that maps the four public architectures to your own AI workflows.

![Flow from a bounded folder or ZIP through evidence and human review to a portable report.](assets/mri-pipeline.svg)

*Illustrative architecture diagram, not a screenshot of the running application.*

MRI accepts a bounded folder or ZIP of Markdown/text files and produces an inspectable context map:

1. inventory and hashes;
2. typed claims, rules, decisions and facts;
3. evidence-backed diagnostics;
4. a source-of-truth blueprint;
5. a human-gated repair plan;
6. a fixed before/after question set;
7. JSON and Markdown exports.

The scanner is deliberately proposal-only. It never silently chooses authority or rewrites the input corpus.

## First run in 60 seconds

From a fresh clone, run the checked-in demo and open the local review surface:

```bash
python -m mri demo --output out/demo
python server.py
```

Open `http://127.0.0.1:8000`, click **Start scan**, then open **Case trail** to trace one finding from its quoted source lines through directly linked objects and human review to the portable report. **Authority** groups records only by their extracted shared decision key and dates; it does not infer supersession. Findings are grouped by diagnostic family, and the before/after view compares fields explicitly. The demo is local, synthetic and resettable; no account, model or GPU is required.

**Boundary:** MRI exposes conflicts and proposes a review path. It does not determine truth, mutate sources or claim model accuracy.

## Why it matters

AI-enabled projects accumulate plausible but incompatible instructions: an old decision survives beside a newer one, a copied rule points at stale material, two files say nearly the same thing, and nobody can say who owns the final answer. Retrieval can surface all of that without telling an assistant which source should govern.

MRI makes the conflict visible, preserves the evidence, and leaves the consequential decision with a human.

## Historical opportunity context

This repository was prepared as the Project MRI reference build for the **InfraJam 2026 Open Source track**. The announced September 19–20, 2026 event window has passed. This repository does not establish registration, attendance, submission or outcome. The project also demonstrates Developer Experience value through a CLI, a resettable local demo and machine-readable output, but it is not presented as a GPU platform.

The official event surface was checked on 2026-09-16 and then described a free, virtual-plus-in-person hackathon, solo participation, teams of up to four and equal prize access for virtual participants. Those details are a dated record, not current event availability. See [`INFRAJAM_2026.md`](INFRAJAM_2026.md) for the source date and rule boundary.

Canonical repository: <https://github.com/luahelenammc/Project-MRI>.

## Quickstart and custom scans

Python 3.10+ is supported. Runtime dependencies are Python’s standard library.

```bash
python -m unittest discover -s tests -v
python -m mri demo --output out/demo
python -m mri eval fixtures/northstar --output evals/northstar
python server.py
```

Then open `http://127.0.0.1:8000`.

The demo path is:

`mess → evidence → authority → human decision → sandbox record → reproducible export`

Use **Reset review state** to return to a deterministic clean run. To scan another local corpus:

```bash
python -m mri scan path/to/corpus --output out/custom
```

The server is intentionally local-only and binds to `127.0.0.1`. Use `MRI_PORT=8765 python server.py` when another local service owns port 8000.

## What the checked-in demo proves

- bounded folder and ZIP ingestion;
- traversal and symlink rejection;
- deterministic extraction and diagnostics;
- eight diagnostic families with source paths and line ranges;
- schema and evidence validation;
- proposal-only repair planning;
- approve, reject and unresolved review states;
- grouped finding families and a case trail joining only explicit source references, typed-object IDs and human review;
- a dated competing-record map grouped only by explicit shared decision keys, with no inferred supersession;
- a field-level before/after comparison over the fixed synthetic question set;
- deterministic reset;
- a Northstar fixture recovering 8/8 predeclared families;
- a real negative corpus with zero findings;
- JSON/Markdown export without mutating source files.

The 8/8 number is fixture recovery, not model accuracy, benchmark superiority or generalization.

## Evidence at a glance

- [CI workflow](https://github.com/luahelenammc/Project-MRI/actions/workflows/ci.yml) — Python 3.10, 3.11 and 3.12;
- [`evals/northstar/northstar_eval.md`](evals/northstar/northstar_eval.md) — 8/8 predeclared fixture families with evidence-path matching;
- [`examples/demo/report.md`](examples/demo/report.md) and [`examples/demo/scan.json`](examples/demo/scan.json) — public-safe sample outputs;
- [`CLAIMS_MAP.md`](CLAIMS_MAP.md) — what the build demonstrates and what it does not claim;
- [`docs/infrajam/PRE_EVENT_BASELINE.md`](docs/infrajam/PRE_EVENT_BASELINE.md) — state preserved before the InfraJam kickoff boundary;
- [`LICENSING.md`](LICENSING.md) — Apache-2.0 software and CC BY 4.0 documentation/fixture boundary.

## Architecture

The interactive **Case trail** is a view over the existing scan record: each candidate relationship is shown only when the diagnostic carries a matching object ID. Missing links stay explicit, and review never changes the input corpus.

```mermaid
flowchart LR
    input["Folder or ZIP"] --> ingest["Bounded ingestion"]
    ingest --> extract["Typed extraction"]
    extract --> diagnose["Evidence-backed diagnostics"]
    diagnose --> blueprint["Source-of-truth blueprint"]
    blueprint --> review["Human review"]
    review --> export["Sandbox record + export"]
```

See [`ARCHITECTURE.md`](ARCHITECTURE.md) for ownership, failure boundaries and extension seams.

## Human boundary

MRI may rank a current candidate using dates and explicit metadata, but it does not make that candidate authoritative. A review can be approved, rejected or left unresolved; `mutation_applied` stays `false`, and the original corpus is never changed.

The optional provider adapter in [`docs/optional-provider-adapter.md`](docs/optional-provider-adapter.md) is outside the critical path. No live provider call or GPU integration is claimed in this build.

## Evidence and reproducibility

- [`EVALS.md`](EVALS.md) — golden fixture, negative case and claim ceiling;
- [`DEMO_SCRIPT.md`](DEMO_SCRIPT.md) — two-to-three-minute judge walkthrough;
- [`SCREENSHOTS.md`](SCREENSHOTS.md) — capture sequence and visual checklist;
- [`CLAIMS_MAP.md`](CLAIMS_MAP.md) — observed, bounded and prohibited claims;
- [`PROVENANCE.md`](PROVENANCE.md) — authorship, corpus and public boundary;
- [`RUNBOOK.md`](RUNBOOK.md) — clean-run, reset and failure recovery;
- [`INFRAJAM_2026.md`](INFRAJAM_2026.md) — official opportunity boundary and remaining gates;
- [`SUBMISSION_COPY_INFRAJAM.md`](SUBMISSION_COPY_INFRAJAM.md) — prepared copy, never an automatic submission.

## Relation to Moon Source

Project MRI is a derived/reference implementation of a bounded slice of Moon Source’s public context-governance principles. It is intentionally understandable without requiring knowledge of MSL, the Lunar Citadel or private Moon sources.

- Moon Source: <https://github.com/luahelenammc/Moon-Source>
- Visual Semantic Projection guide candidate, pinned to source commit `b5a0df7dba2bdbccd57799140a73012d5ee57af7`: <https://github.com/luahelenammc/Moon-Source/blob/b5a0df7dba2bdbccd57799140a73012d5ee57af7/docs/CONVERSATION_NATIVE_VISUAL_EXPLANATION.md>. The case view uses it as a design reference; MRI does not vendor the guide or require the source branch at runtime.
- Public architecture surface: <https://www.luahelena.com.br/moonsource/?lang=en>
- Professional context: <https://www.luahelena.com.br/ia/?lang=en>

The reference build contains only synthetic fixtures and public-safe implementation material. It does not import hospital, patient, collaborator, private source, secret prompt or connector data.

## License and authorship

Software, tests, CLI, server, web implementation and automation are licensed under Apache-2.0. Documentation, methods, diagrams and synthetic fixture content are licensed under CC BY 4.0. See [`LICENSING.md`](LICENSING.md), [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).

**Created and designed by Lua Helena Moon Martins Cardoso (Moon).** Developed through an AI-assisted coauthorial process with Áurion; Moon retains final authority.

The project is an executable reference build, not a production connector, autonomous repair engine, compliance system, adoption claim or proof that AI safety has been solved. The machine is allowed to point at the mess. It is not allowed to quietly declare the mess canonical.

---

Created and designed by **Lua Helena Moon Martins Cardoso (Moon)**, with AI-assisted coauthorial development by **Áurion**. Project MRI is an independent public repository informed by Moon Source’s public context-governance principles.
