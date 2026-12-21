---
name: legal-calculations
description: "Independently verify monetary arithmetic, damages schedules, date intervals, deadline inputs and calendar exports. Use for substantive legal work requiring source-grounded analysis and appropriate jurisdiction."
---

# Legal Calculations

Read [Legal operating contract](references/operating-contract.md) first. Select only the applicable guides. Coordinate with other installed Legal Intelligence skills by capability; if not installed, apply the contract and disclose any missing resources. Preserve shared record and authority IDs across handoffs.

## Routes
- [Calculation Audit](guides/calculation-audit/GUIDE.md): Extract figures and dates with source IDs.
- [Deadline Calculations](guides/deadline-calculations/GUIDE.md): Calendar difference is not a legal deadline.

## Deliverable
Answer the requested task directly; preserve evidence and legal authority links, clearly identify unresolved material checks, and apply the quality gate. Do not require unrelated guides or stop at generic disclaimers.

## Working templates
- [argument-trace](templates/argument-trace.md)
- [authority-register](templates/authority-register.md)
- [deadline-audit](templates/deadline-audit.md)
- [proposition-register](templates/proposition-register.md)
- [quality-gate](templates/quality-gate.md)

## Deterministic helper
Use [reconcile.py](scripts/reconcile.py) for decimal monetary reconciliation and calendar intervals. Commands: `python scripts/reconcile.py money 10000 3000 500`, `python scripts/reconcile.py interval 2026-05-01 2026-05-11`, `python scripts/reconcile.py add-days 2026-05-01 10`. These are arithmetic results only, not legal deadlines, entitlements or tax determinations. Use verified source inputs and document any rounding convention separately.
