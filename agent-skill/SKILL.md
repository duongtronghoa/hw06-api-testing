---
name: api-contract-test-generator
description: Generate and independently review traceable API test cases from a supplied Markdown API contract and functional requirements. Use for one selected API when the user needs contract-backed domain, state, response and defensive security coverage with explicit assumptions.
---

1. Extract one endpoint and its applicable functional requirements with `python scripts/contract.py extract API_SPEC REQUIREMENTS METHOD ENDPOINT FR-ID...`.
2. Read the extracted packet. Mark explicit rules, examples and unknowns. Keep the response shape and exact HTTP code observational unless the contract defines them.
3. Draft cases by technique. Vary one data partition or boundary at a time, except when the purpose is interaction coverage. For state cases, record the initial state, event, actor, target state and independent readback. Use defensive source review for security risks. Work on a disposable local fixture for routine execution.
4. Export a JSON array with keys `id`, `technique`, `scenario`, `input`, `outcome`, `evidence`, `oracle`, `source`. The oracle is `contract`, `observation` or `source-review`. Cite the requirement or specification section in each source.
5. Run `python scripts/contract.py validate result.json`. Independently verify candidates and keep corrections traceable. Duplicate detection catches exact scenarios using normalized fields; review semantic overlaps separately.
