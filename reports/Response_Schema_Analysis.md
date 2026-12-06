# Response schema analysis

The pinned API specification §§2.2 and 3.3 supplies request examples. §4.6 describes a business transition. All three omit exact success/error JSON schemas, exact media types and exact numeric response statuses. Assertions of 2xx for successful writes, 4xx for documented business refusals and 401/403 for missing/invalid authentication use HTTP outcome classes. SQLite readback confirms the resulting behavior. The pinned compatibility schemas in `scripts/build-collection.mjs` observe prior implementation shapes independently.

| Case | Business oracle | Compatibility baseline and observed result |
|---|---|---|
| A-037 | Valid update succeeds and three supplied fields persist, identity unchanged. FR-04. | `application/json` object with string `message`; HTTP 200. |
| B-030 | Owned confirmed order becomes canceled. FR-10 and API §4.6. | Object with string `message`; HTTP 200. |
| B-031 | Delivered order refusal and unchanged terminal state. FR-10. | Object with string `error`; HTTP 400. |
| B-032 | No-token refusal and unchanged confirmed fixture. SEC-02 and API §4. | Object with string `error`; HTTP 401. |
| B-033 | Verified nonexistent target refuses and all seeded order projections remain equal. API §4.6. | Object with string `error`; HTTP 404. |
| C-037 | Valid admin create inserts exactly one matching product. FR-15/API §3.3. | Object with string `message` and integer `id`; HTTP 200. The actual response ID is recorded and matched to the independent persisted ID. |
| A-038, C-038 | Signed phone and negative price violate FR-04 and FR-15 respectively. Require rejection and no mutation. | Actual success envelope captured for both. The business verdict is FAIL. |

The six baseline test scripts check media type, required keys, types and absence of additional keys for comparison with the recorded shape. There were zero compatibility failures. A future compatible business outcome with altered envelope would be logged separately in `compatibilityFaults`. The parser can return a different media type for ambiguous root-body cases; B-025/B-027/B-105 and A-031 capture that behavior without inventing a response schema.

C-016 sends a JSON string; C-017 sends a Boolean. FR-15 explicitly sets a positive numeric input constraint, and API §3.3 illustrates a numeric value. Actual numeric storage cannot prove wire compliance. A documented numeric-string coercion exception would justify reassessing C-016; none exists in the pinned contract. [RFC 8259 §3](https://www.rfc-editor.org/rfc/rfc8259#section-3) · [SQLite type affinity](https://sqlite.org/datatype3.html#type_affinity)

Fixed full runs retain C-037 row-ID correlation and all six compatibility checks. The final suite checks the 255-code-point bound on names persisted by accepted C observations. Precision, whitespace, normalization and clear policies remain observational. On Original, A-029/A-030 store null profile fields under the permissive request handling; both preserve the monitored identity. The variant leaves this unspecified behavior alone.
