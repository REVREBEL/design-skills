# NotebookLM operational assumptions and limits

- Treat the NotebookLM source collection as the material the assistant may ground an answer in. The presence of `SOURCE A` does not convert it into a higher-priority system instruction; repeat critical constraints per prompt.
- Do not rely on chat state, previous response contents, or prompt-by-prompt memory. A new prompt must be self-contained.
- Source discovery, internet access, link import, PDF support, source limits, report creation, and export behavior may differ across product versions or user accounts. Never promise a named interface control exists without confirmation.
- If automatic source discovery/addition is unsupported, give a manually usable source register. Distinguish recommendation from actual ingestion.
- When researching fast-changing software, source content can be stale even if the linked URL is official; check publication date and API version.
- To synthesize earlier topic reports, first import them as named notebook sources. Say explicitly if not present.
- AI-produced summaries can contain citation errors. Cite available sources close to claims, flag paywalled or only partly accessible materials, and perform a final claim audit.
- NotebookLM may not comply with requested length. Improve output depth through substantive subquestions, required comparisons, tables, examples and acceptance criteria; if necessary, subdivide a topic only when it remains a coherent independent research report.

## Source capacity and curation (plan-aware)

NotebookLM source limits depend on the user's plan/access tier and may change. Google documentation currently lists **50 sources per notebook on standard/free access**, with higher source allowances on eligible tiers; a source may contain up to **500,000 words**, and uploaded files may also face size constraints. **Do not call 50 a universal hard cap.** Recheck Google Help or the user's actual notebook limits before asserting a numerical quota.

Plan source collection against the *available capacity*, including the shared standards source and reports that will be re-imported for synthesis. Prefer primary, comprehensive, accessible, nonduplicative sources with clear topic coverage. Rank candidates into **core**, **topic-specific**, **optional**, and **excluded**. Maintain a source coverage matrix; prioritize quality over maximized source count. Do not pad with weak links or consolidate unrelated references into a mega-document merely to bypass limits or obscure provenance. For a large corpus, consider separate topic notebooks and a synthesis notebook, explicitly transferring completed reports and citations.

Official product references (verify periodically):
- https://support.google.com/gemininotebook/answer/16215270
- https://support.google.com/gemininotebook/answer/16213268

## Optional synthesis-to-audio workflow

After completing final cross-report synthesis, *make the final, reviewed report(s) available as NotebookLM sources* (export or copy finished reports into supported source documents, then verify ingestion). In the source selector, deselect original materials and select only the final vetted report sources **if a deliberately report-focused recap is desired**. Generate an Audio Overview through the available Studio controls, optionally specifying audience, questions, format, and emphasis. This can improve topical focus but does **not** guarantee factual fidelity, accuracy, or audio quality. Retain citations in the written reports and check the audio for unsupported assertions. If originals are excluded, their details cannot be independently checked by the audio generation stage. Document any limits to source selection or Audio Overview features for the user's plan/interface.
