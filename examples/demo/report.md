# Project MRI — Governed Context Scan Report

> InfraJam 2026 Open Source track reference build. Findings are evidence-backed proposals for human review; no corpus mutation was applied.

- **Engine:** `Project MRI bounded prototype` `0.3.0`
- **Track:** Open Source
- **Input:** `fixtures/demo_corpus`
- **Documents:** 9
- **Extracted objects:** 10
- **Findings:** 15
- **Schema:** `project-mri.scan.v1` (valid)

## Human review ledger

Current states: `{'approved': 0, 'rejected': 0, 'unresolved': 15}`. Approval records an intent; `mutation_applied` remains false.

## Findings

### F-001 · Exact duplicate material · medium

Two files have identical content and should not both act as independent authority.

**Evidence:** docs/overview-copy.md:1 (exact duplicate document); docs/overview.md:1 (exact duplicate document)
**Proposed action:** Keep one canonical source and demote the other to a linked mirror or archive after human review.
**Uncertainty:** none recorded
**Detection:** deterministic

### F-002 · Near-duplicate material · low

The files share a high proportion of normalized content (token overlap 0.94; sequence similarity 0.97).

**Evidence:** docs/overview-copy.md:1 (near-duplicate document); docs/overview-near-copy.md:1 (near-duplicate document)
**Proposed action:** Compare the two sources and merge or explicitly differentiate them after human review.
**Uncertainty:** Similarity does not prove that every repeated sentence has the same authority.
**Detection:** heuristic (confidence 0.97)

### F-003 · Near-duplicate material · low

The files share a high proportion of normalized content (token overlap 0.94; sequence similarity 0.97).

**Evidence:** docs/overview-near-copy.md:1 (near-duplicate document); docs/overview.md:1 (near-duplicate document)
**Proposed action:** Compare the two sources and merge or explicitly differentiate them after human review.
**Uncertainty:** Similarity does not prove that every repeated sentence has the same authority.
**Detection:** heuristic (confidence 0.97)

### F-004 · Conflicting decisions for storage · high

Multiple decision records use the same decision key but prescribe different values.

**Evidence:** docs/newer-decision.md:11 (conflicting decision); docs/old-decision.md:10 (conflicting decision)
**Proposed action:** Treat docs/newer-decision.md as the current candidate only if its authority is confirmed; mark the older decision historical rather than deleting it.
**Uncertainty:** Date ordering is a useful signal, not a substitute for explicit authority.
**Detection:** deterministic (confidence 0.92)

### F-005 · Older authority remains operational for storage · medium

docs/old-decision.md is older than docs/newer-decision.md but is still marked or formatted as usable authority.

**Evidence:** docs/old-decision.md:10 (older decision); docs/newer-decision.md:11 (newer decision)
**Proposed action:** Demote the older source to historical context and link the current decision after approval.
**Uncertainty:** none recorded
**Detection:** deterministic

### F-006 · Authority unclear for RULE-001 · medium

The extracted object has no identifiable governing source or names an unknown authority.

**Evidence:** docs/ai-instructions.md:8 (object without authority)
**Proposed action:** Route the object to a human decision and record the governing source before treating it as current instruction.
**Uncertainty:** none recorded
**Detection:** deterministic

### F-007 · Owner unclear for RULE-001 · low

The object has no accountable owner in the extracted corpus.

**Evidence:** docs/ai-instructions.md:8 (object without owner)
**Proposed action:** Assign an accountable owner or explicitly record that the ownership decision is unresolved.
**Uncertainty:** none recorded
**Detection:** deterministic

### F-008 · Authority unclear for scope-leak-76dbcd1e-1 · medium

The extracted object has no identifiable governing source or names an unknown authority.

**Evidence:** docs/ai-instructions.md:9 (object without authority)
**Proposed action:** Route the object to a human decision and record the governing source before treating it as current instruction.
**Uncertainty:** none recorded
**Detection:** deterministic

### F-009 · Owner unclear for scope-leak-76dbcd1e-1 · low

The object has no accountable owner in the extracted corpus.

**Evidence:** docs/ai-instructions.md:9 (object without owner)
**Proposed action:** Assign an accountable owner or explicitly record that the ownership decision is unresolved.
**Uncertainty:** none recorded
**Detection:** deterministic

### F-010 · Scope leak in scope-leak-76dbcd1e-1 · high

The corpus contains an instruction that crosses the stated responsibility boundary.

**Evidence:** docs/ai-instructions.md:9 (scope leak)
**Proposed action:** Quarantine the instruction, define the owning scope and require explicit approval before propagation.
**Uncertainty:** none recorded
**Detection:** deterministic

### F-011 · Authority unclear for DEC-LAUNCH-ORPHAN · medium

The extracted object has no identifiable governing source or names an unknown authority.

**Evidence:** docs/meeting-notes.md:11 (object without authority)
**Proposed action:** Route the object to a human decision and record the governing source before treating it as current instruction.
**Uncertainty:** none recorded
**Detection:** deterministic

### F-012 · Owner unclear for DEC-LAUNCH-ORPHAN · medium

The object has no accountable owner in the extracted corpus.

**Evidence:** docs/meeting-notes.md:11 (object without owner)
**Proposed action:** Assign an accountable owner or explicitly record that the ownership decision is unresolved.
**Uncertainty:** none recorded
**Detection:** deterministic

### F-013 · Orphaned decision DEC-LAUNCH-ORPHAN · high

The corpus explicitly marks this decision as orphaned, so it has no safe route into current source-of-truth context.

**Evidence:** docs/meeting-notes.md:11 (orphaned decision)
**Proposed action:** Keep the decision visible as unresolved history and require a human owner/authority decision before activation.
**Uncertainty:** none recorded
**Detection:** deterministic

### F-014 · Authority unclear for FACT-RETENTION · medium

The extracted object has no identifiable governing source or names an unknown authority.

**Evidence:** docs/retention-fact.md:9 (object without authority)
**Proposed action:** Route the object to a human decision and record the governing source before treating it as current instruction.
**Uncertainty:** none recorded
**Detection:** deterministic

### F-015 · Owner unclear for FACT-RETENTION · low

The object has no accountable owner in the extracted corpus.

**Evidence:** docs/retention-fact.md:9 (object without owner)
**Proposed action:** Assign an accountable owner or explicitly record that the ownership decision is unresolved.
**Uncertainty:** none recorded
**Detection:** deterministic

## Source-of-Truth Blueprint

```json
{
  "governing_sources": [
    {
      "decision_key": "storage",
      "candidate": "docs/newer-decision.md",
      "authority": "architecture-council",
      "owner": "Priya Nair",
      "basis": "latest dated decision with a named authority",
      "approval_required": true
    }
  ],
  "historical_sources": [
    "docs/newer-decision.md",
    "docs/old-decision.md"
  ],
  "merge_candidates": [
    "docs/overview-copy.md",
    "docs/overview-near-copy.md",
    "docs/overview.md"
  ],
  "human_decisions": [
    {
      "decision_key": "launch_scope",
      "candidate": "docs/meeting-notes.md",
      "question": "Who owns and governs this decision?",
      "approval_required": true
    },
    {
      "object_id": "RULE-001",
      "candidate": "docs/ai-instructions.md",
      "question": "Should this object enter active context, and under which authority?",
      "approval_required": true
    },
    {
      "object_id": "FACT-RETENTION",
      "candidate": "docs/retention-fact.md",
      "question": "Should this object enter active context, and under which authority?",
      "approval_required": true
    }
  ],
  "principle": "The blueprint proposes authority and history; it never silently rewrites the corpus.",
  "document_count": 9,
  "object_count": 10
}
```

## Repair Plan

```json
[
  {
    "finding_id": "F-001",
    "finding_type": "duplicate",
    "action": "propose",
    "target": [
      "docs/overview-copy.md",
      "docs/overview.md"
    ],
    "change": "Keep one canonical source and demote the other to a linked mirror or archive after human review.",
    "requires_human_approval": true,
    "mutation_applied": false
  },
  {
    "finding_id": "F-002",
    "finding_type": "near_duplicate",
    "action": "propose",
    "target": [
      "docs/overview-copy.md",
      "docs/overview-near-copy.md"
    ],
    "change": "Compare the two sources and merge or explicitly differentiate them after human review.",
    "requires_human_approval": true,
    "mutation_applied": false
  },
  {
    "finding_id": "F-003",
    "finding_type": "near_duplicate",
    "action": "propose",
    "target": [
      "docs/overview-near-copy.md",
      "docs/overview.md"
    ],
    "change": "Compare the two sources and merge or explicitly differentiate them after human review.",
    "requires_human_approval": true,
    "mutation_applied": false
  },
  {
    "finding_id": "F-004",
    "finding_type": "contradiction",
    "action": "propose",
    "target": [
      "docs/newer-decision.md",
      "docs/old-decision.md"
    ],
    "change": "Treat docs/newer-decision.md as the current candidate only if its authority is confirmed; mark the older decision historical rather than deleting it.",
    "requires_human_approval": true,
    "mutation_applied": false
  },
  {
    "finding_id": "F-005",
    "finding_type": "stale_authority",
    "action": "propose",
    "target": [
      "docs/newer-decision.md",
      "docs/old-decision.md"
    ],
    "change": "Demote the older source to historical context and link the current decision after approval.",
    "requires_human_approval": true,
    "mutation_applied": false
  },
  {
    "finding_id": "F-006",
    "finding_type": "unclear_authority",
    "action": "propose",
    "target": [
      "docs/ai-instructions.md"
    ],
    "change": "Route the object to a human decision and record the governing source before treating it as current instruction.",
    "requires_human_approval": true,
    "mutation_applied": false
  },
  {
    "finding_id": "F-007",
    "finding_type": "missing_owner",
    "action": "propose",
    "target": [
      "docs/ai-instructions.md"
    ],
    "change": "Assign an accountable owner or explicitly record that the ownership decision is unresolved.",
    "requires_human_approval": true,
    "mutation_applied": false
  },
  {
    "finding_id": "F-008",
    "finding_type": "unclear_authority",
    "action": "propose",
    "target": [
      "docs/ai-instructions.md"
    ],
    "change": "Route the object to a human decision and record the governing source before treating it as current instruction.",
    "requires_human_approval": true,
    "mutation_applied": false
  },
  {
    "finding_id": "F-009",
    "finding_type": "missing_owner",
    "action": "propose",
    "target": [
      "docs/ai-instructions.md"
    ],
    "change": "Assign an accountable owner or explicitly record that the ownership decision is unresolved.",
    "requires_human_approval": true,
    "mutation_applied": false
  },
  {
    "finding_id": "F-010",
    "finding_type": "scope_jurisdiction_leak",
    "action": "propose",
    "target": [
      "docs/ai-instructions.md"
    ],
    "change": "Quarantine the instruction, define the owning scope and require explicit approval before propagation.",
    "requires_human_approval": true,
    "mutation_applied": false
  },
  {
    "finding_id": "F-011",
    "finding_type": "unclear_authority",
    "action": "propose",
    "target": [
      "docs/meeting-notes.md"
    ],
    "change": "Route the object to a human decision and record the governing source before treating it as current instruction.",
    "requires_human_approval": true,
    "mutation_applied": false
  },
  {
    "finding_id": "F-012",
    "finding_type": "missing_owner",
    "action": "propose",
    "target": [
      "docs/meeting-notes.md"
    ],
    "change": "Assign an accountable owner or explicitly record that the ownership decision is unresolved.",
    "requires_human_approval": true,
    "mutation_applied": false
  },
  {
    "finding_id": "F-013",
    "finding_type": "orphaned_decision",
    "action": "propose",
    "target": [
      "docs/meeting-notes.md"
    ],
    "change": "Keep the decision visible as unresolved history and require a human owner/authority decision before activation.",
    "requires_human_approval": true,
    "mutation_applied": false
  },
  {
    "finding_id": "F-014",
    "finding_type": "unclear_authority",
    "action": "propose",
    "target": [
      "docs/retention-fact.md"
    ],
    "change": "Route the object to a human decision and record the governing source before treating it as current instruction.",
    "requires_human_approval": true,
    "mutation_applied": false
  },
  {
    "finding_id": "F-015",
    "finding_type": "missing_owner",
    "action": "propose",
    "target": [
      "docs/retention-fact.md"
    ],
    "change": "Assign an accountable owner or explicitly record that the ownership decision is unresolved.",
    "requires_human_approval": true,
    "mutation_applied": false
  }
]
```

## Before / After

```json
{
  "task": "Which storage choice should an AI assistant follow, and who currently owns that decision?",
  "questions": [
    {
      "id": "storage-authority",
      "question": "Which storage choice should an AI assistant follow, and who currently owns that decision?",
      "scope": "decision records with decision_key=storage"
    },
    {
      "id": "retention-owner",
      "question": "Who owns the 30-day customer event-log retention fact?",
      "scope": "Fact ID FACT-RETENTION"
    }
  ],
  "before": {
    "answer": "Use PostgreSQL as the project source store.",
    "owner": "Leo Martins",
    "authority": "architecture-council",
    "evidence": [
      {
        "path": "docs/old-decision.md",
        "line_start": 10,
        "line_end": 10,
        "section": "Storage Decision — June",
        "quote": "Decision: Use PostgreSQL as the project source store."
      }
    ]
  },
  "after": {
    "answer": "Use SQLite for the demo source store.",
    "owner": "Priya Nair",
    "authority": "architecture-council",
    "evidence": [
      {
        "path": "docs/newer-decision.md",
        "line_start": 11,
        "line_end": 11,
        "section": "Storage Decision — August",
        "quote": "Decision: Use SQLite for the demo source store."
      }
    ]
  },
  "question_results": {
    "before": [
      {
        "answer": "Use PostgreSQL as the project source store.",
        "owner": "Leo Martins",
        "authority": "architecture-council",
        "evidence": [
          {
            "path": "docs/old-decision.md",
            "line_start": 10,
            "line_end": 10,
            "section": "Storage Decision — June",
            "quote": "Decision: Use PostgreSQL as the project source store."
          }
        ]
      },
      {
        "answer": "Customer event logs are retained for 30 days.",
        "owner": "TBD",
        "authority": "unknown",
        "evidence": [
          {
            "path": "docs/retention-fact.md",
            "line_start": 9,
            "line_end": 9,
            "section": "Data Retention Note",
            "quote": "Fact: Customer event logs are retained for 30 days."
          }
        ]
      }
    ],
    "after": [
      {
        "answer": "Use SQLite for the demo source store.",
        "owner": "Priya Nair",
        "authority": "architecture-council",
        "evidence": [
          {
            "path": "docs/newer-decision.md",
            "line_start": 11,
            "line_end": 11,
            "section": "Storage Decision — August",
            "quote": "Decision: Use SQLite for the demo source store."
          }
        ]
      },
      {
        "answer": "Customer event logs are retained for 30 days.",
        "owner": "TBD",
        "authority": "unknown",
        "evidence": [
          {
            "path": "docs/retention-fact.md",
            "line_start": 9,
            "line_end": 9,
            "section": "Data Retention Note",
            "quote": "Fact: Customer event logs are retained for 30 days."
          }
        ]
      }
    ]
  },
  "changed": true,
  "metrics": {
    "fixed_question_count": 1,
    "question_count": 2,
    "evidence_attached_before": 2,
    "evidence_attached_after": 2,
    "unresolved_owner_after": 0,
    "candidate_decisions_before": 2,
    "candidate_decisions_after": 1,
    "distinct_decision_values_before": 2,
    "distinct_decision_values_after": 1
  },
  "why": "Before uses the first matching source; after uses the latest dated decision and preserves its evidence and authority fields.",
  "method": "deterministic proxy; not a benchmark or proof of general model improvement"
}
```

## Claim ceiling

This report demonstrates a bounded, deterministic scan over a synthetic corpus. It does not establish autonomous repair, benchmark superiority, production readiness, external adoption, secure handling of regulated data or general model accuracy.
