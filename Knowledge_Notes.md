# Verified testing notes

Equivalence partitioning samples disjoint groups expected to behave similarly. Use 9/10/11/12-digit phone values and 254/255/256-character ASCII names for ordered boundaries. In API C, category equivalence depends on fixture membership. The chosen ID is not an inferred numerical upper bound. [ISTQB CTFL §4.2](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf)

State-transition tests specify the starting state, event, actor, intended end-state and any guard. B exercises the five actual FR-10 states. A and C verify persistence and permitted invariants without inventing a larger state machine.

Authentication identifies the caller. Authorization checks permitted actions and ownership. Source review verifies the guards safely while ordinary authorization context and missing-token checks verify the relevant safe paths. [EShop requirements](https://github.com/ttbhanh/eshop-sut/blob/85af3ba875c88283615e22cb108f13e2fccaf0e9/README.md)

A JSON example illustrates fields. An enforceable JSON Schema needs normative shape and type information. Use exact schemas as observed compatibility checks when the API contract omits them. Assert obligations independently from implementation observations.

Newman runs Postman v2.1 collections. Use centralized headers, isolated fixtures, case IDs, actual state readback and separate counts for scenarios, HTTP requests and assertions. [Postman Newman documentation](https://learning.postman.com/docs/reference/newman-cli/command-line-integration-with-newman/)
