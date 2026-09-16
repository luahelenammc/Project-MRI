# InfraJam pre-event baseline

This file records the public Project MRI state before the InfraJam 2026 kickoff boundary. It is an audit marker, not a claim that pre-existing work satisfies rules that the organizer has not published.

## Marker

- **Suggested marker:** `pre-infrajam-baseline-2026-09-16`
- **Canonical repository:** <https://github.com/luahelenammc/Project-MRI>
- **Commit:** `25c86778d82283f82c44412970f465fa7b752adc`
- **Version:** `0.3.0`
- **Captured:** `2026-09-16T18:08:51Z`
- **Official kickoff shown publicly:** `2026-09-19 12:00` local event schedule
- **Purpose:** preserve the pre-event state and keep any later event-period delta honest

## Reproduced receipt

- **Unit suite:** 15/15 tests passed;
- **Demo scan:** 9 documents, 10 extracted objects, 15 findings, changed before/after proxy;
- **Northstar eval:** 8/8 predeclared diagnostic families recovered with required evidence paths;
- **Python compilation:** `mri` and `server.py` compiled successfully;
- **Remote CI:** [run 34897303665](https://github.com/luahelenammc/Project-MRI/actions/runs/34897303665), green on the repository's Python 3.10/3.11/3.12 matrix;
- **Mutation boundary:** proposal-only; review records do not rewrite the input corpus.

The Northstar result is fixture recovery, not model accuracy, benchmark superiority or generalization evidence.

## Known limits at the boundary

- The public event page does not state whether pre-existing repositories are eligible.
- No live Swift Compute operation, credential or provider result is part of this baseline.
- The local web demo uses synthetic fixtures and binds to `127.0.0.1`.
- Context Receipt export remains a preselected event-period delta, deferred until organizer rules or kickoff evidence makes the timing safe.

No history was rewritten. A later event-period change must identify its commits, tests, rationale and result separately from this baseline.
