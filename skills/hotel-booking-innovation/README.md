# Hotel Booking Innovation — V3

A standalone, progressively disclosed master skill for hotel booking conversion, commercial differentiation, revenue decision support and evidence-grounded innovation.

Install the `hotel-booking-innovation/` directory as a single skill. The root contains `SKILL.md`, `agents/openai.yaml`, and `assets/icon.svg`; reference links are local. No runtime dependencies are required for the standard-library audit scoring utility.

## V3 changes

- Seven operational playbooks: predictive pricing, demand stimulation, market share, cart recovery, adaptive merchandising, group/wedding booking and innovation discovery.
- Strengthened long-stay, rate and ancillary economics, policy layouts, accessibility, reservation architecture, experiment design and evidence traceability.
- Scoring distinguishes numeric indication from proven maturity. Unknown evidence remains unassessed; critical gate failures block maturity; full coverage and verified gates are required for a final classification.
- Twenty behavioral acceptance scenarios and twenty executable unit tests for the scoring utility.

## Validation

From the skill directory run `python -m unittest discover -s tests -v`. Run `python scripts/score_booking_audit.py --input examples/booking-audit-example.json` for a synthetic demonstration. See [scoring instructions](references/evaluation-rubric.md) for input and output contracts and [validation](VALIDATION.md) for release checks.

The mathematical examples and pricing decision logic are proposals, not a trained model, actual hotel forecasts or established causal performance guarantees. Behavioral scenarios require separate execution against a target agent.
