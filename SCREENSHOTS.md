# Screenshot and recording plan

The capture set should make the demo legible without private context or live integrations. Capture at a readable browser width with the synthetic corpus already reset.

## Eight frames

1. **Hero / Start** — product name, Open Source track, problem statement and the “proposal-only” boundary.
2. **Project map** — document, object, finding-family and before/after counts plus inventory table.
3. **Finding groups** — diagnostic families, visible finding counts, and severity labels paired with text.
4. **Case trail** — one selected finding with its source quotes, line ranges, directly linked typed objects, proposed action and current review history.
5. **Authority conflict map / blueprint** — records grouped by a shared decision key and placed in date order; show the caveat that chronology does not prove supersession, plus candidate owner and authority fields.
6. **Review** — one approved intent, one rejected/deferred item and `mutation_applied: false`.
7. **Before / after** — field-level changed/unchanged labels, fixed question and observable fixture metrics.
8. **Export** — Markdown report and JSON record controls from the same deterministic scan.

## Capture constraints

- synthetic data only;
- no account identifiers, tokens or private paths;
- no provider/GPU claim in the frame;
- keep one evidence quote visible in the contradiction frame;
- show text labels alongside severity/status colors;
- do not crop away the case-trail sentence that explains missing object links remain missing;
- capture after reset for a clean initial state;
- retain the raw report and `northstar_eval.json` beside the final images.

The repository also includes [`assets/mri-pipeline.svg`](assets/mri-pipeline.svg) and [`assets/mri-hero.svg`](assets/mri-hero.svg) as stable fallback visuals. They are diagrams/briefing art, not fabricated runtime screenshots. This file is a capture plan; it does not claim that screenshots have been captured or that a deployment was inspected.

