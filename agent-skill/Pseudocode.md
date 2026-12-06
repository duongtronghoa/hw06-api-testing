# AI contract test generator

```text
packet = extract(endpoint, method, identifiers, files)
rules = distinguish_explicit_obligations_examples_and_unknowns(packet)
domain = propose_equivalence_samples_and_boundary_neighbors(rules.inputs)
states = propose_events_guard_outcomes_and_postconditions(rules.states)
schemas = propose_contract_constraints_and_labeled_observations(rules.responses)
security = propose_defensive_source_reviews(rules.access_controls)
candidates = build_cases(domain + states + schemas + security)
for case in candidates:
    attach_requirement_source_and_fixtures(case)
    mark_unspecified_details_as_observations(case)
reject_missing_fields_and_exact_duplicates(candidates)
review_each_case_against_packet(candidates)
export_originals_oracles_corrections_and_final_cases(candidates)
```

The Python helper extracts the Markdown packet and lints JSON. Codex provides the semantic generation. Running the helper alone does not call a model or run the SUT.
