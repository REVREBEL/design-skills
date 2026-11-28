# Specialized Python runtimes

## Temporal

Keep workflow decisions deterministic and put network, database, and other external effects in activities. Define activity timeouts, retries, idempotency, and compensation based on the effect. Exercise signals, queries, cancellation, and compensation where relevant. Use workflow time-skipping tests for timers, integration tests for activities and worker registration, and representative history replay before deploying workflow logic changes. Follow the installed SDK and production versioning strategy. See [Temporal Python testing](https://docs.temporal.io/develop/python/testing-suite).

## n8n Code nodes

Confirm the deployed n8n version, Python runner, node execution mode, available inputs, and permitted modules before writing code. Verify those details against the installed environment since the archive mixes older and newer runner conventions. Inspect a representative incoming item, including webhook wrapper fields. Preserve expected item shape, pairing, and data types when splitting, filtering, or returning results. Use representative data and verify execution inside the workflow. See [n8n Code node](https://docs.n8n.io/code/code-node/).

## python-pptx

Start from the requested template, slide dimensions, and content. Separate deck styling from slide data, use reusable layouts for repeated structures, and keep text and charts editable where the deliverable calls for it. Match element types to what needs to be edited and supported by the installed library. Save and reopen the presentation, then render representative slides to check text fit, clipping, alignment, and the correct use of layout and theme assets. See [python-pptx documentation](https://python-pptx.readthedocs.io/).
