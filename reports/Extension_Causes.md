# Independent extension analysis

The classifications refer to documented prompts, outputs and case coverage, without inferring hidden model reasoning. **Prompt** denotes a narrowed request. **Method** denotes an omitted composition or measurement in the generated suite. **Spec** denotes an unstated behavior. **Output** denotes an observable omission despite a supplied contract and scope.

| Case | Requirement | Why the first review or generation missed it |
|---|---|---|
| A-101 | FR-04 | Method: the original divided cases by length and first character. It used one conventional sample per region and missed a second leading zero as a distinct representation. |
| A-102 | FR-04 | Method: one-variable boundary isolation left out a valid multivariate write that combines a max-length phone and valid name/address. |
| A-103 | FR-04 | Method: ASCII letter and punctuation partitions stood for invalid characters. The method did not split out control characters. |
| A-104 | FR-04 ownership | Prompt: INT-0002 excluded cross-account activity, and the generated cases left out safe, read-only comparison of another fixture. |
| A-105 | FR-04 | Spec and method: atomicity is not defined. The suite did not combine an invalid phone with two otherwise valid edits. Interpret the accepted malformed phone as the confirmed defect. |
| A-106 | SEC-02 | Prompt: first instructions limited credential manipulation. Independent review distinguished a fixed invalid credential at an existing guard from bypass attempts. |
| A-107 | FR-04 ownership | Prompt and method: the original suite used one authenticated persona. It could not verify another legitimate customer's supported path and a passive comparator. |
| A-108 | SEC-05 | Output: the previous two A static cases addressed identity and protected fields. Parameter binding was unrecorded for this route despite a stated SEC-05 requirement. |
| A-109 | SEC-04 | Prompt: API-only case requests did not ask for source review of downstream profile rendering. |
| B-101 | FR-10 | Method: the original covered confirmed cancellation and same-owner isolation separately. It did not intersect the two. |
| B-102 | FR-10 | Method: rejection coverage focused on the delivered target. It omitted a separately seeded order to prove isolation. |
| B-103 | FR-10 | Method: first drafts exercised repeat behavior without protecting a separate control order and linking preserved fields across both phases. |
| B-104 | API §4.6 | Method: the missing-ID case inferred read-only behavior from HTTP status. The extension adds a separate live control. |
| B-105 | API §4.6 | Spec and method: the request has no explicit JSON body contract. Generator sampled null, arrays and strings and omitted Boolean false. |
| B-106 | SEC-02 | Prompt: missing credential was in scope while invalid credential validation was not explicitly requested for the already guarded route. |
| B-107 | FR-10/FR-11 | Method: original owned-order and control fixture designs used one account. Two ordinary identities and a passive cross-owner comparator were not combined. |
| B-108 | SEC-04 | Prompt: the first pipeline focused on cancellation and did not map adjacent UI rendering of order data. |
| C-101 | FR-15 | Method: name boundary, minimum positive unit and existing reference were varied independently. The valid boundary combination was untested. |
| C-102 | FR-15 | Method: an invalid overlength name was generated only with the usual price, leaving robustness alongside a valid small price unchecked. |
| C-103 | FR-15 | Method: independent invalid partitions missed a simultaneous invalid name and category and independent row-count assertion. |
| C-104 | FR-15 | Method: category integrity on successful insert was covered while preserving the categories table on rejected creation was untested. |
| C-105 | FR-15 | Spec: the limit is given in characters with no wire counting policy. ASCII boundary cases left the multibyte threshold open. |
| C-106 | SEC-04 | Prompt: initial product tests focused on API input, DB state and access control. Text rendering in the product detail view needed separate source inspection. |
