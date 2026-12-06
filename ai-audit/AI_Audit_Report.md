# AI Audit Report

I use AI tools for the following tasks. Codex supported testing study, requirements analysis, case generation and review, test extensions, automation, reporting, assessment and packaging.

Student: Dương Trọng Hòa (23120127). Two separate Codex agents participated: the Student Proxy (/root) and AI Testing Assistant (/root/ai_testing_assistant). This is an attributable AI-assisted workflow. The precise runtime model identifiers were not exposed. Timestamps below are UTC+07:00; output times come from the assistant's saved output metadata.

Student reported that the course allows full substitution. The local handout contains human-review and self-drawn wording; authorship is attributed to the Student Proxy AI. The student later prohibited Computer Use. Postman Desktop was opened earlier, before that instruction, and no GUI evidence was captured. All subsequent recorded evidence was produced from source, CLI execution or downloaded server artifacts.

The local archive also contains the supplied master prompt and student directions from this session. No prior external AI session was available for audit. Original messages and outputs recorded here contain no reusable credentials. No hidden reasoning was collected.

## INT-0001 · Learning · API A/B/C

Sent 2026-12-06T10:20:45+07:00 · output saved 2026-12-06T10:21:22+07:00. STUDENT_PROXY (/root) to AI_TESTING_ASSISTANT (/root/ai_testing_assistant) via OpenAI Codex collaboration.

Establish contract oracles and fixture design

### Original prompt

```text
INT-0001. You are AI_TESTING_ASSISTANT. STUDENT_PROXY will independently review your work. Read the eight-page assignment (materials) if useful and the contract in .sut/api_specification.md and .sut/README.md. Explain briefly how equivalence partitions, boundary values, state transitions and response checks apply to these specific APIs A PUT /api/users/me, B PUT /api/orders/:id/cancel, C POST /api/products. Identify gaps between examples and normative rules (especially undocumented response shape/status, partial updates, shipping wording and optional product fields). Distinguish pass/fail oracles from observational probes and suggest repeatable fixtures. For security use only defensive source review and normal identity checks, no attacks, vulnerability reproduction, exploitation, crafted auth inputs, or payloads. Do not generate cases yet. Write your full original response in UTF-8 to ai-audit/raw/INT-0001.output.md and return the file path. Do not edit other files.
```

### Original output

# INT-0001 · Applying the test techniques to EShop

Equivalence partitioning selects representatives expected to receive comparable treatment. Boundary-value analysis targets the edges of ordered partitions and their neighbors. State-transition testing varies the starting state and event, then verifies the final state and the guard outcome. A JSON request example establishes field names and illustrates values. Exact response checks require an explicitly documented status or schema.

## A · Update Profile

- API §2.2 and FR-04 identify `name`, `shipping_address` and `phone`. The phone domain is 10 or 11 digits starting with zero. Lengths 9, 10, 11 and 12 exercise the edges while holding the prefix and other fields constant. A wrong prefix, non-digit value and JSON number represent other input classes. A valid update should persist the intended profile values; rejection of an invalid phone should preserve the prior value.
- The documents give no length limits for the name/address and no field-by-field required, nullable, omission or trimming rules. Treat an empty or missing field, partial PUT and repeated identical PUT as observations unless a particular scenario directly violates the phone rule. A complete baseline profile gives a clear before/after for these probes.
- The contract binds the profile to the signed-in user and SEC-06 prohibits client-driven role changes. Use ordinary login for positive identity and defensive route/write allowlist review for security. The email restriction explicitly mentions the UI in FR-04. API §2.2 omits email from the writable fields, but it gives no error or ignore semantics for unrecognized keys.

## B · Cancel Order

- Model the owner’s cancellation as an event against `pending`, `confirmed`, `shipping`, `delivered` and `canceled`. FR-10 explicitly allows the owner to cancel from pending/confirmed, disallows cancellation by the ordinary user from shipping, and defines delivered/canceled as terminal. Invalid transitions should report an error and leave state unchanged. A repeated cancellation exercises the terminal state after an allowed cancel.
- API §4.6 uses the broader phrase “not yet delivered.” FR-10 supplies the explicit user guard. FR-10's reference to admin action on a shipping order does not establish an admin override on the owner-facing route. FR-18 and API §6.2 describe an admin API separately. The documents give no order identifier range, cancellation body contract, or promise of stock, payment or coupon changes.
- Vary IDs by known fixture existence and keep malformed ID syntax, alternate numeric representation and undocumented body behavior as observations. Login with the ordinary owner. Use dedicated orders per scenario. Obtain pending from checkout and use supported transitions for subsequent states, or seed the intended state in an isolated fixture when setup would otherwise depend on behavior under test. Check state through an independent read of that fixture.

## C · Create Product

- FR-15 requires the name, price and reference to an existing category. Compare name lengths 254, 255 and 256 with short and empty names, and compare positive values adjacent to zero at representative JSON precision alongside zero and negatives. There is no specified maximum price, integer-only rule, or smallest positive price. A JSON string and a JSON number are different partitions. Category validity depends on fixture existence rather than a documented numeric range.
- API §3.3 includes `description` and `imageUrl`. FR-15 marks three other fields as required, so omission of these two fields is a reasonable inferred acceptance case. Null acceptance, data types beyond the example, required URL scheme, length and formatting are unspecified. Treat these as observations. Duplicate-name behavior is also unspecified.
- Normal create requests should use an authenticated admin. FR-12 and SEC-02/03 supply the route's required authentication/authorization controls. Review middleware and parameterization defensively. Confirm creation and business fields by independent read, or verify no row was created on rejection. Use a test-run category fixture, uniquely named products, and a disposable database shared only within the run.

## Cross-cutting execution and evidence

- API §§2.2, 4.6 and 3.3 omit exact HTTP statuses, success/error schemas and exact message strings. Their request examples cannot serve as response schemas. Apply broad outcomes only where justified, such as success and persistence, or an appropriate client-facing rejection plus no prohibited mutation. An exact status, field name/type, JSON media type, error shape or example message can be checked as a labeled baseline compatibility observation against recorded evidence. Report specification silence as a coverage limit. A negative-case 5xx should be reported separately from an ordinary success/rejection because the contract generally does not define exact error codes.
- Verify the mutation, response and side effects separately. Pin the SUT revision, make fixtures deterministic and preserve before/after evidence. Keep tokens and profile secrets out of report sources. Apply `X-Student-Id` to every SUT request, including login and readback. Use a run-specific or reset baseline so that one case cannot invalidate the next case's preconditions.

### Independent review and verification

Verified the rule hierarchy and display examples against API §§2.2, 3.3 and 4.6 and FR-04/10/12/15.

Use state changes and business constraints for verdicts. Exact responses remain observations.

Verification: Pinned API spec and functional requirements; design audit records and actual evidence where applicable.  
Follow-up: INT-0002.  
Deliverable: Knowledge_Notes.md

## INT-0002 · Case Generation · API A

Sent 2026-12-06T10:21:48+07:00 · output saved 2026-12-06T10:22:46+07:00. STUDENT_PROXY (/root) to AI_TESTING_ASSISTANT (/root/ai_testing_assistant) via OpenAI Codex collaboration.

Generate profile cases using contract versus exploratory oracles

### Original prompt

```text
INT-0002. Your analysis identified the missing exact response schema and partial-update rules. For API A only, turn that distinction into 35 or more useful original cases. Use actual FR-04 and API spec §2.2. Include representative 9/10/11/12-digit and leading-zero phone partitions, safe wrong JSON types, normal profile persistence/overwrite, missing auth as a standard control, input optionality probes, and JSON response observations. Avoid exploit, role/identity mutation payloads, and cross-account requests. Use a full valid baseline { "name":"HW06 Fixture","phone":"0912345678","shipping_address":"101 Test Street" }. Output a pipe-delimited table in a fenced code block with exactly six columns: technique|title|operation|data JSON|expectation|basis. Operation is put (merge data object over baseline), raw (send exact data), anonymous (send baseline without authorization), repeat (send merged body twice), or review (no HTTP). Expectation starts with one machine token OK, REJECT, OBSERVE, AUTH, or STATIC, followed by a space and your actual expected outcome. Use plain JSON, no pipes inside fields, no Markdown table separator or line breaks inside rows. Include distinct coverage, no filler. You may include explicit source-review case(s) for security. Save the full original output in ai-audit/raw/INT-0002.output.md and return its path. Do not edit other files.
```

### Original output

# INT-0002 · Original API A cases

`put` and `repeat` use the complete valid baseline merged with the row's data. `raw` sends each JSON value exactly as listed. Fixture readback should expose only the profile fields needed for the assertion. Rejection means a client-visible rejection with the previous valid profile unchanged. Exact response codes and field layouts remain observations under API §2.2.

```text
technique|title|operation|data JSON|expectation|basis
Domain/BVA|Leading-zero phone of nine digits|put|{"phone":"091234567"}|REJECT Reject the nine-digit value and preserve the prior profile.|FR-04 phone lower length bound
Domain/BVA|Leading-zero phone of ten digits|put|{"phone":"0901234567"}|OK Succeed and preserve all ten digits on readback, including the leading zero.|FR-04 phone lower accepted length
Domain/BVA|Leading-zero phone of eleven digits|put|{"phone":"09012345678"}|OK Succeed and preserve all eleven digits on readback, including the leading zero.|FR-04 phone upper accepted length
Domain/BVA|Leading-zero phone of twelve digits|put|{"phone":"090123456789"}|REJECT Reject the twelve-digit value and preserve the prior profile.|FR-04 phone upper length bound
Domain|Ten-digit phone without leading zero|put|{"phone":"1912345678"}|REJECT Reject the nonzero prefix without modifying profile data.|FR-04 leading-zero requirement
Domain|Alphabetic character inside phone|put|{"phone":"091234A678"}|REJECT Reject the embedded letter without modifying profile data.|FR-04 digits-only phone rule
Domain|Separator inside phone|put|{"phone":"09123-5678"}|REJECT Reject the internal separator without modifying profile data.|FR-04 digits-only phone rule; internal punctuation cannot be trimmed
Domain|Non-ASCII phone digits after the leading zero|put|{"phone":"0１２３４５６７８９"}|OBSERVE Record whether the service accepts, normalizes or rejects these decimal digits.|FR-04 does not specify ASCII versus Unicode digit classes
Domain|Phone with outer whitespace|put|{"phone":" 0912345678 "}|OBSERVE Record whether surrounding spaces are rejected or normalized and read back the stored representation.|FR-04 specifies a valid phone without defining normalization
Domain/Schema|Phone supplied as JSON number|put|{"phone":912345678}|REJECT Reject the representation, which cannot preserve the required leading zero.|FR-04 phone representation and API §2.2 string example
Domain/Schema|Phone supplied as JSON boolean|put|{"phone":true}|REJECT Reject a boolean as it cannot represent a conforming phone.|FR-04 phone rule; API §2.2 phone string example
Domain/Schema|Phone supplied as a singleton JSON array|put|{"phone":["0912345678"]}|OBSERVE Record rejection, coercion to the contained valid phone, or other persistence behavior.|API §2.2 shows a scalar string but gives no coercion policy
Domain/Schema|Phone supplied as a JSON object|put|{"phone":{"number":"0912345678"}}|OBSERVE Record response and persisted data to determine object-shape handling.|API §2.2 depicts a string and does not specify object coercion
Domain/Schema|Null phone in otherwise complete profile|put|{"phone":null}|OBSERVE Record rejection, clearing or preservation of phone.|FR-04 does not define clearing or nullability
Domain|Empty phone in otherwise complete profile|put|{"phone":""}|OBSERVE Record whether the empty value is rejected or treated as clearing.|FR-04 does not define clearing semantics
Domain|Profile name with Vietnamese accents|put|{"name":"Nguyễn Minh Anh"}|OK Succeed and read back the submitted name and other valid profile fields.|FR-04 editable full name; no alphabet restriction stated
Domain|Profile name with standard apostrophe|put|{"name":"Anne O’Neill"}|OK Succeed and read back the submitted full name.|FR-04 editable full name; ordinary name text
Domain|Profile name at an exploratory long length|put|{"name":"Nguyen Thi Minh Anh Tran Le Hoang Phuong Vu Nguyen Thi Minh Anh Tran Le Hoang Phuong Vu Nguyen Thi Minh Anh Tran Le Hoang Phuong Vu Nguyen Thi Minh Anh Tran Le Hoang Phuong Vu"}|OBSERVE Record acceptance, truncation or rejection and the resulting name.|FR-04 gives no maximum name length
Domain|Empty name|put|{"name":""}|OBSERVE Record rejection, clearing or retention of the name.|FR-04 does not define empty name handling
Domain/Schema|Null name|put|{"name":null}|OBSERVE Record rejection, clearing or retention of the name.|FR-04 does not define name nullability
Domain/Schema|Numeric name|put|{"name":12345}|OBSERVE Record rejection or coercion and verify actual stored representation.|API §2.2 shows a string example without formal type errors
Domain|Shipping address with Vietnamese punctuation|put|{"shipping_address":"Căn 10B, 123 Lê Lợi, Q.1"}|OK Succeed and read back the submitted address and other valid profile fields.|FR-04 editable default shipping address
Domain|Empty shipping address|put|{"shipping_address":""}|OBSERVE Record whether the value is rejected or clears the previous address.|FR-04 does not define address clearing
Domain/Schema|Null shipping address|put|{"shipping_address":null}|OBSERVE Record whether the value is rejected or clears the previous address.|FR-04 does not define address nullability
Domain/Schema|Structured address instead of text|put|{"shipping_address":{"street":"101 Test Street","city":"HCMC"}}|OBSERVE Record rejection or conversion and inspect only the persisted address field.|API §2.2 depicts one string without a formal request schema
Domain/State|Omit phone while updating name and address|raw|{"name":"No Phone Fixture","shipping_address":"11 Fixture Road"}|OBSERVE Record whether request is rejected, phone retained or phone cleared.|API §2.2 does not document required fields or partial PUT
Domain/State|Omit name while updating phone and address|raw|{"phone":"0912121212","shipping_address":"12 Fixture Road"}|OBSERVE Record whether request is rejected, name retained or name cleared.|API §2.2 does not document required fields or partial PUT
Domain/State|Omit address while updating name and phone|raw|{"name":"No Address Fixture","phone":"0913131313"}|OBSERVE Record whether request is rejected, address retained or address cleared.|API §2.2 does not document required fields or partial PUT
Domain/State|Submit empty JSON object|raw|{}|OBSERVE Record whether update is rejected, is a no-op or clears profile fields.|API §2.2 does not define minimum field count
Schema|Submit JSON array instead of object|raw|[]|OBSERVE Record HTTP status family, JSON media type or parser behavior and whether profile fields changed.|API §2.2 depicts a JSON object and does not specify parser error contract
Schema|Submit JSON null at the root|raw|null|OBSERVE Record server response and verify whether the profile unchanged.|API §2.2 does not specify a null root or parser error envelope
State|Overwrite all three stored profile fields|put|{"name":"Second Profile Name","phone":"0923456789","shipping_address":"88 New Fixture Avenue"}|OK Succeed and read back all three new values against a seeded valid profile with different values.|FR-04 supports updates of the three fields
State|Repeat identical complete update|repeat|{"name":"Repeated Profile","phone":"0945678901","shipping_address":"42 Repeat Fixture Street"}|OK Both requests succeed and the readback holds the submitted profile after the second request.|FR-04 permits setting these fields; exact response idempotence unspecified
Security|Missing Authorization header|anonymous|{}|AUTH Request is rejected for missing authentication and the stored profile remains unchanged.|API §2 authentication requirement; SEC-02
Security Review|Inspect route authentication and own-record selection|review|{}|STATIC Verify protection by authenticated identity and the ownership condition in the write path.|FR-04 own-profile rule; SEC-02
Security Review|Inspect the profile write allowlist|review|{}|STATIC Verify that the write path distinguishes permitted personal fields from privileged account attributes.|FR-04; SEC-06
Response Schema|Observe JSON and headers on successful baseline|put|{}|OBSERVE Record successful status, content type and response object keys separately from persisted profile data.|API §2.2 has no exact success body or status
Response Schema|Observe error envelope for signed phone input|put|{"phone":"+84912345678"}|REJECT Reject international notation under the local leading-zero rule; record actual status, media type and response fields as observations.|FR-04 phone form; API §2.2 omits an exact error envelope
```

### Independent review and verification

Read all 38 A cases; verified literal boundaries. A-031 and A-033 needed wording and phase-specific readback.

Accept 36 originals and apply 2 corrections; extend separately.

Verification: Pinned API spec and functional requirements; design audit records and actual evidence where applicable.  
Follow-up: INT-0005.  
Deliverable: cases/A.json

## INT-0003 · Case Generation · API B

Sent 2026-12-06T10:24:09+07:00 · output saved 2026-12-06T10:25:16+07:00. STUDENT_PROXY (/root) to AI_TESTING_ASSISTANT (/root/ai_testing_assistant) via OpenAI Codex collaboration.

Generate owner state, ID and response cases after checking FR-10

### Original prompt

```text
INT-0003. For API B only, use FR-10 and API §4.6. I accepted your earlier owner-guard interpretation and your point that the exact response, order ID grammar, optional body and outside side effects are unspecified. Propose at least 35 distinct useful original cases across transition, identity, contract/error shape, and exploratory input dimensions. Use only the ordinary owner or a no-token check for legitimate fixture orders. No cross-account requests, crafted credentials, vulnerability reproduction or exploitation. For setup assume disposable orders with deterministic, independently verified states and use expected error without prescribing exact HTTP status. Output the same six pipe-delimited columns technique|title|operation|data JSON|expectation|basis in a fenced code block. B operations: cancel (one request), repeat (cancel same pending or confirmed order twice), anonymous, or review. Data JSON keys only state (pending/confirmed/shipping/delivered/canceled; default pending), id (omit for fixture ID, 'unknown' for known absent ID, 'leading-zero' for the fixture with a zero prefix, or plain safe alternate ID string/number), body (optional exact JSON body), amount/address (optional harmless fixture values). Do not use an empty path segment or any characters usable as an attack payload. Expectation starts OK, REJECT, OBSERVE, AUTH, or STATIC. Limit speculative cases and give each a meaningful purpose. Save original output in ai-audit/raw/INT-0003.output.md and return its path. Do not edit other files.
```

### Original output

# INT-0003 · Original API B cases

Use the ordinary signed-in owner for all authorized requests. Verify each fixture's initial state before sending the request and read back the same fixture afterward. An `unknown` ID must be known absent from the isolated data. For cases with malformed or alternative ID text, capture whether any fixture changed. Treat exploratory response and input observations as evidence about this revision.

```text
technique|title|operation|data JSON|expectation|basis
State|Cancel an owned pending order|cancel|{"state":"pending"}|OK Report success and set the same order to canceled.|FR-10 pending to canceled transition; API §4.6
State|Cancel an owned confirmed order|cancel|{"state":"confirmed"}|OK Report success and set the same order to canceled.|FR-10 confirmed to canceled transition; API §4.6
State|Reject owner cancellation once the order is shipping|cancel|{"state":"shipping"}|REJECT Report an appropriate error and leave the order shipping.|FR-10 explicit shipping guard for the ordinary owner
State|Reject cancellation of an owned delivered order|cancel|{"state":"delivered"}|REJECT Report an appropriate error and leave the order delivered.|FR-10 delivered terminal state
State|Reject cancellation of an already canceled fixture|cancel|{"state":"canceled"}|REJECT Report an appropriate error and preserve the canceled state.|FR-10 terminal state and invalid-transition rule
State Sequence|Repeat cancellation after a pending order is canceled|repeat|{"state":"pending"}|REJECT First request succeeds and reaches canceled; second reports an appropriate invalid-transition error and leaves canceled.|FR-10 pending to terminal canceled, then invalid repeat
State Sequence|Repeat cancellation after a confirmed order is canceled|repeat|{"state":"confirmed"}|REJECT First request succeeds and reaches canceled; second reports an appropriate invalid-transition error and leaves canceled.|FR-10 confirmed to terminal canceled, then invalid repeat
State Persistence|Preserve the total during a successful cancellation|cancel|{"state":"pending","amount":123457}|OK Report success and read back canceled with the same distinctive total and order ID.|API §4.6 describes a status change; FR-11 history retains order total
State Persistence|Preserve the destination during a successful cancellation|cancel|{"state":"confirmed","address":"92 Nguyen Trai, Quan 5"}|OK Report success and read back canceled with the original shipping address.|API §4.6 describes a status change; API §4.3 defines persisted shipping address
State Persistence|Preserve delivered order data on rejected cancellation|cancel|{"state":"delivered","amount":711231,"address":"18 Fixture Avenue"}|REJECT Report an appropriate error and preserve the prior state, total and address.|FR-10 terminal-state rejection; API §§4.3 and 4.6
State Persistence|Keep a canceled order in the owner's order records|cancel|{"state":"pending","address":"41 Fixture Court"}|OK Verify the same order remains visible in the owner's history as canceled.|FR-11 confirms order history reports statuses; API §§4.4 and 4.6
State Isolation|A later fixture remains independent of the selected fixture|cancel|{"state":"pending","amount":100503,"address":"52 Fixture Avenue"}|OK Cancel the selected order and preserve the independently seeded state of the control order belonging to the same owner.|API §4.6 targets one order ID
Authentication|No Authorization header for an eligible owned fixture|anonymous|{"state":"pending"}|AUTH Reject the request and keep the existing order pending.|API §4 authenticated order operations; SEC-02
Authentication|No Authorization header for a delivered fixture|anonymous|{"state":"delivered"}|AUTH Reject the request on the authentication boundary and keep the existing order delivered.|API §4 authenticated order operations; SEC-02
Domain|Known-absent order reference|cancel|{"id":"unknown"}|REJECT Report that the target cannot be canceled and preserve existing fixture orders.|API §4.6 targets an existing order
Domain/BVA|Zero ID with a verified absent fixture reference|cancel|{"id":0}|REJECT Report client-visible failure and preserve seeded orders.|API §4.6 requires an actual order; zero asserted absent in fixture
Domain|Leading-zero spelling of the fixture ID|cancel|{"id":"leading-zero","state":"confirmed"}|OBSERVE Record whether normalization selects the owned fixture or rejects the spelling, then verify actual state.|API §4.6 gives no canonical identifier grammar
Domain|Alphabetic order identifier|cancel|{"id":"order"}|OBSERVE Record client rejection shape or other behavior and corroborate that fixture orders were not changed.|API §4.6 gives no order ID type/grammar
Domain|Mixed digit and letter order identifier|cancel|{"id":"1order"}|OBSERVE Record how a nonnumeric suffix is handled and whether the selected fixture changes.|API §4.6 gives no complete-input parsing rule
Domain/BVA|Digit string beyond ordinary integer precision|cancel|{"id":"999999999999999999999999999999"}|OBSERVE Record error classification and check that no fixture was modified.|API §4.6 specifies neither identifier size nor overflow behavior
Domain|Exponent-looking order identifier syntax|cancel|{"id":"2e3"}|OBSERVE Record whether scientific-looking text is treated as a literal ID or normalized. Keep it absent under both interpretations.|API §4.6 gives no supported number syntax
Domain/BVA|Digit string at JavaScript safe-integer boundary|cancel|{"id":"9007199254740991"}|OBSERVE Record status family and verify existing fixture states. Keep the spelled value absent.|API §4.6 gives no identifier storage or precision constraints
Request Schema|Explicit empty object on an eligible order|cancel|{"state":"pending","body":{}}|OBSERVE Compare with the no-body baseline and record response and resulting state.|API §4.6 gives no request-body contract
Request Schema|Nonempty harmless object on an eligible order|cancel|{"state":"confirmed","body":{"note":"Fixture annotation"}}|OBSERVE Record whether the extra field is ignored or causes rejection and verify actual state.|API §4.6 defines no cancellation note or unknown-field policy
Request Schema|Root JSON null|cancel|{"state":"pending","body":null}|OBSERVE Record routing or parser response and verify whether state changed.|API §4.6 gives no null-body semantics
Request Schema|Root JSON array|cancel|{"state":"confirmed","body":[]}|OBSERVE Record array acceptance or parser/route rejection and verify resulting state.|API §4.6 gives no JSON body type
Request Schema|Root JSON scalar string|cancel|{"state":"pending","body":"Fixture note"}|OBSERVE Record scalar acceptance or parser/route rejection and verify resulting state.|API §4.6 gives no JSON scalar semantics
State Guard|Empty JSON object on a delivered order|cancel|{"state":"delivered","body":{}}|REJECT Report an appropriate error and preserve the delivered state regardless of the empty object.|FR-10 delivered terminal state; API §4.6 has no body-based exception
State Guard|Harmless annotation on a canceled order|cancel|{"state":"canceled","body":{"note":"Fixture annotation"}}|REJECT Report an appropriate error and preserve canceled state regardless of the annotation.|FR-10 terminal and invalid-transition rules
Response Schema|Record success response independently of state readback|cancel|{"state":"confirmed","amount":110091}|OBSERVE Capture exact status, media type and body keys/types. Independently confirm the resulting state.|API §4.6 documents target state without a success schema
Response Schema|Record the business-rule error envelope independently of state readback|cancel|{"state":"delivered","amount":110092}|OBSERVE Capture exact status, media type and error keys/types while independently checking terminal state.|FR-10 requires an appropriate error; API §4.6 omits its schema
Response Schema|Record authentication error structure|anonymous|{"state":"confirmed","amount":110093}|OBSERVE Capture exact HTTP status, content type, and response structure for the no-token rejection.|API §4 requires authentication but has no exact error shape for this path
Response Schema|Record response shape for a missing fixture without relying on message text|cancel|{"state":"confirmed","id":"unknown","amount":110094}|OBSERVE Capture exact error fields and status family. The missing-order rejection itself is covered separately.|API §4.6 omits missing-target response schema
Security Review|Inspect main cancellation route authentication|review|{"state":"pending"}|STATIC Verify that the route requires authenticated identity before loading or modifying orders.|API §4; SEC-02
Security Review|Inspect scope of order retrieval by owner|review|{"state":"confirmed"}|STATIC Verify that the customer path restricts target lookup to the authenticated owner.|FR-10 owner cancellation and FR-11 own-order visibility
Security Review|Inspect parameter binding for the order lookup|review|{"state":"shipping"}|STATIC Verify that request-controlled IDs remain parameters in database operations.|SEC-05
State Review|Review the transition matrix against customer path and admin path|review|{"state":"delivered"}|STATIC Verify that the customer route implements the documented owner guards independently of admin status changes.|FR-10; API §§4.6 and 6.2
State Review|Review cancelled-state verification and mutation order|review|{"state":"canceled"}|STATIC Verify the invalid-state return prevents a write and the success response follows a successful commit.|FR-10 invalid transition errors; API §4.6 actual state transition
```

### Independent review and verification

Read all 38 B cases. B-011 claimed a history HTTP check without an HTTP read. B-012 lacked the promised control fixture.

Accept 36 originals and apply 2 corrections. Use the explicit FR-10 rule for B-003.

Verification: Pinned API spec and functional requirements; design audit records and actual evidence where applicable.  
Follow-up: INT-0005.  
Deliverable: cases/B.json

## INT-0004 · Case Generation · API C

Sent 2026-12-06T10:25:48+07:00 · output saved 2026-12-06T10:26:52+07:00. STUDENT_PROXY (/root) to AI_TESTING_ASSISTANT (/root/ai_testing_assistant) via OpenAI Codex collaboration.

Generate product cases with three required fields and explicit exploratory dimensions

### Original prompt

```text
INT-0004. For API C only, use FR-15, FR-12, and API §3.3. Follow up on your distinction between the three required fields and the two optional illustrated fields. Generate 35 or more distinct original cases. Include exact 254/255/256 name length, price sign and JSON type, existing category versus an absent reference, optional fields and duplicate behavior, persistence, and response schema observations. Access control cases must be static source review only; every HTTP create candidate assumes a correctly authenticated seeded admin on a local disposable SUT. No attack, exploit, vulnerability reproduction, crafted token, or alternate-role payload. Output the same six columns technique|title|operation|data JSON|expectation|basis as a fenced code block. Operations are post (merge over valid baseline), raw (use exact JSON), duplicate (same as post with an earlier row of same name), or review. Valid baseline is {"name":"HW06 Fixture Product","price":100000,"description":"Fictional QA product","imageUrl":"https://example.com/product.png","category_id":1}. Existing seeded categories 1–3 and absent 999999999. Expectation token OK, REJECT, OBSERVE or STATIC. Use literal test data, no expression macros, no pipes inside fields. A schema observation should not claim an exact response format. Save full original output in ai-audit/raw/INT-0004.output.md and return its path. Do not edit other files.
```

### Original output

# INT-0004 · Original API C cases

All HTTP candidates use a valid JWT obtained through the ordinary seeded admin login on an isolated EShop instance. Inspect persistence using an independent read and compare the test fixture before and after rejection. The five-field example in API §3.3 is a request example. FR-15 explicitly requires name, price and an existing category; it does not define nullability or formatting on description and image URL. Exact response codes, content type and object fields are observations.

```text
technique|title|operation|data JSON|expectation|basis
Domain/BVA|Product name has exactly 254 ASCII characters|post|{"name":"AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"}|OK Create the product and read back the unchanged 254-character name.|FR-15 maximum of 255 characters
Domain/BVA|Product name has exactly 255 ASCII characters|post|{"name":"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB"}|OK Create the product and read back the unchanged 255-character name.|FR-15 inclusive upper name boundary
Domain/BVA|Product name has exactly 256 ASCII characters|post|{"name":"CCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC"}|REJECT Return a client-visible validation error and create no product.|FR-15 maximum of 255 characters
Domain/BVA|Single-character product name|post|{"name":"P"}|OK Create a product named P and read it back.|FR-15 requires a nonempty name and specifies no larger minimum
Domain/BVA|Empty product name|post|{"name":""}|REJECT Reject the empty required name and create no product.|FR-15 required product name
Domain|Whitespace-only product name|post|{"name":"   "}|OBSERVE Record rejection, trimming or exact storage and retain evidence of the prior and resulting records.|FR-15 gives no whitespace normalization rule
Domain/Schema|Missing product name|raw|{"price":100000,"category_id":1}|REJECT Reject with a client-visible validation error and create no product.|FR-15 required product name
Domain/Schema|Null product name|post|{"name":null}|REJECT Reject absent meaningful name value and create no product.|FR-15 required product name
Domain/Schema|JSON number used as a product name|post|{"name":417}|OBSERVE Record rejection or coercion and verify actual representation if a row exists.|API §3.3 gives a JSON string example without an explicit coercion policy
Domain|Unicode letters in product name|post|{"name":"Bình trà gốm Bát Tràng"}|OK Create the product with the submitted name preserved exactly.|FR-15 permits product names within length limit, with no alphabet restriction
Domain/BVA|Zero price|post|{"name":"Zero Price Fixture","price":0}|REJECT Reject zero and create no product.|FR-15 price must be greater than zero
Domain/BVA|Positive integer immediately above zero|post|{"name":"Unit Price Fixture","price":1}|OK Create the product and read back a numeric price of one.|FR-15 positive price
Domain/BVA|Negative integer immediately below zero|post|{"name":"Negative Price Fixture","price":-1}|REJECT Reject the negative price and create no product.|FR-15 price must be positive
Domain/BVA|Positive fractional price near zero|post|{"name":"Fractional Price Fixture","price":0.01}|OBSERVE Record whether the service accepts and preserves fractional precision, rounds, or rejects.|FR-15 states positive number without currency precision
Domain|Larger positive whole-unit price|post|{"name":"Larger Price Fixture","price":987654321}|OK Create the product with the positive price preserved exactly.|FR-15 gives no upper price limit
Domain/Schema|Valid-looking price expressed as JSON string|post|{"name":"String Price Fixture","price":"100000"}|REJECT Reject the nonnumeric JSON type and create no product.|FR-15 requires a number; API §3.3 depicts a JSON number
Domain/Schema|Boolean price|post|{"name":"Boolean Price Fixture","price":true}|REJECT Reject the nonnumeric JSON type and create no product.|FR-15 price is required to be a positive number
Domain/Schema|Structured price object|post|{"name":"Object Price Fixture","price":{"amount":100000}}|REJECT Reject the object as invalid price and create no product.|FR-15 positive numeric price; API §3.3 primitive price field
Domain/Schema|Missing price|raw|{"name":"Missing Price Fixture","category_id":1}|REJECT Reject missing price and create no product.|FR-15 required price
Domain/Schema|Null price|post|{"name":"Null Price Fixture","price":null}|REJECT Reject null price and create no product.|FR-15 required positive price
Domain|Associate a product with a different existing category|post|{"name":"Category Two Product","category_id":2}|OK Create the product with category reference 2 and preserve stock fixture categories.|FR-15 product categories must be from the existing list
Domain/State|Reject an absent category reference|post|{"name":"Absent Category Fixture","category_id":999999999}|REJECT Reject the nonexistent category reference and create no orphan product.|FR-15 requires an existing category
Domain/Schema|Missing category reference|raw|{"name":"Missing Category Fixture","price":100000}|REJECT Reject missing category reference and create no product.|FR-15 required category
Domain/Schema|Null category reference|post|{"name":"Null Category Fixture","category_id":null}|REJECT Reject null category reference and create no product.|FR-15 requires a reference to an existing category
Domain/Schema|Alternate JSON string encoding of an existing numeric category|post|{"name":"String Category Fixture","category_id":"2"}|OBSERVE Record whether the reference is normalized to category 2 or rejected.|API §3.3 depicts a numeric category ID without a formal binding type
Domain/Schema|Fractional category reference absent from category fixtures|post|{"name":"Fractional Category Fixture","category_id":1.5}|REJECT Reject the unmatched category reference and create no product.|FR-15 requires a category from the existing list
Domain/Schema|Omit only description|raw|{"name":"No Description Product","price":100000,"imageUrl":"https://example.com/one.png","category_id":1}|OK Create with the required fields and preserve supplied image URL.|FR-15 identifies the required fields without description
Domain/Schema|Omit only image URL|raw|{"name":"No Image Product","price":100000,"description":"Fictional QA product","category_id":2}|OK Create with the required fields and preserve supplied description.|FR-15 identifies the required fields without imageUrl
Domain/Schema|Supply only the three required fields|raw|{"name":"Required Fields Product","price":100000,"category_id":3}|OK Create the product and read back name, price and the existing category.|FR-15 required-field set
Domain/Schema|Explicit null description while providing a URL|post|{"name":"Null Description Product","description":null}|OBSERVE Record whether description can be null, is defaulted, or is rejected.|API §3.3 gives no description nullability
Domain/Schema|Explicit null image URL while providing a description|post|{"name":"Null Image Product","imageUrl":null}|OBSERVE Record whether imageUrl can be null, is defaulted, or is rejected.|API §3.3 gives no image URL nullability
Domain/Schema|Explicit empty description|post|{"name":"Empty Description Product","description":""}|OBSERVE Record accepted empty storage, defaulting or rejection.|API §3.3 gives no description minimum length
Domain/Schema|Relative image reference rather than an absolute URL|post|{"name":"Relative Image Product","imageUrl":"/assets/fixture.png"}|OBSERVE Record acceptance and stored value or rejection without requiring network access.|API §3.3 illustrates an absolute URL but specifies no syntax or retrieval requirement
State Persistence|Persist all five ordinary product fields together|post|{"name":"Complete Persistence Product","price":120345,"description":"Ceramic mug, 300 mL","imageUrl":"https://example.com/complete.png","category_id":3}|OK Create and read back all supplied values, identifying the same record independently of a success message.|FR-15 create behavior; API §3.3 request fields
State Isolation|Creation leaves the existing category list unchanged|post|{"name":"Category Isolation Product","price":32001,"category_id":3}|OK Create with category 3; compare before and after to verify existing categories retain identifiers and names.|FR-15 selects an existing category; FR-14 governs category mutations
State|Same product name already exists|duplicate|{"name":"Duplicate Name Fixture","price":150000,"category_id":2}|OBSERVE Seed the same name with a different price, then record whether the second row is accepted, rejected or causes a prior-row change.|FR-15 does not define name uniqueness or collision semantics
Response Schema|Characterize response to a normal successful create|post|{}|OBSERVE Record exact status, media type and object keys/types; independently confirm creation.|API §3.3 gives no success status or response schema
Response Schema|Characterize validation response with a rejection oracle|post|{"name":"Validation Response Fixture","price":-42}|REJECT Reject negative price and create no product; record exact status, media type, and error key/value types as run observations.|FR-15 positive-price rule; API §3.3 gives no error schema
Security Review|Inspect create-product route authentication|review|{}|STATIC Confirm the route requires authenticated identity before writing product data.|FR-12 requires a valid JWT on product writes; SEC-02
Security Review|Inspect create-product route admin authorization|review|{}|STATIC Confirm the route requires the authenticated admin role before writing product data.|FR-12 admin role requirement; SEC-03
Security Review|Inspect create-product value binding to database parameters|review|{}|STATIC Confirm user-controlled field values are passed as bound database parameters.|SEC-05 parameterized query requirement
```

### Independent review and verification

Read all 41 C cases. Checked literal name lengths. C-021, C-035 and C-036 originally lacked fully supported fixtures or checks.

Accept 38 originals and apply 3 corrections. Use readback to distinguish successful insertion from a response-only anomaly.

Verification: Pinned API spec and functional requirements; design audit records and actual evidence where applicable.  
Follow-up: INT-0006.  
Deliverable: cases/C.json

## INT-0005 · Review Follow-Up · API A/B

Sent 2026-12-06T10:29:37+07:00 · output saved 2026-12-06T10:30:02+07:00. STUDENT_PROXY (/root) to AI_TESTING_ASSISTANT (/root/ai_testing_assistant) via OpenAI Codex collaboration.

Challenge actual failures and CI smoke scope

### Original prompt

```text
INT-0005. Follow up on your proposed cases after independent audit and a local Newman run. In A, invalid nine-digit values returned HTTP 200 and the stored phone changed. In B, canceling a shipping order belonging to the ordinary reviewing fixture owner returned HTTP 200 and the state changed, even though the broader API wording was ambiguous. We observed that exact status/response shape was absent and removed an unimplemented claim that B-011 validates the history HTTP view. Please critique whether these are justified business-rule findings or false positives, propose remediation goals without providing security exploit or vulnerability reproduction instructions, and explain what evidence a CI smoke demo can legitimately show when the full suite detects bugs. Keep response short, and write exact original output to ai-audit/raw/INT-0005.output.md. Return its path, with no other edits.
```

### Original output

# INT-0005 · Review of local findings

**A is a justified FR-04 finding.** The stored nine-digit phone is outside FR-04's 10–11-digit range. HTTP 200 corroborates acceptance. Readback establishes the business-rule violation even though API §2.2 omits exact response codes. Validate supplied phone values before persistence, preserve leading zeros, and leave the existing profile intact when input fails validation.

**B is a justified FR-10 finding** when the evidence establishes an ordinary authenticated owner, an initial shipping state, and a final canceled state. The explicit ordinary-user shipping guard in FR-10 resolves the broader wording in API §4.6. Enforce the documented transition matrix before committing an order state change and surface a clear error for a prohibited transition. Keep B-011's history-view coverage claim only if the HTTP view is actually exercised and verified.

**The CI smoke demo is scoped evidence.** A green run can show that the named subset runs end to end and that its assertions pass. A failing run can show that CI detects a disclosed assertion change and publishes the resulting report. Include the case IDs, commits, workflow links and actual reports for both runs. The full suite remains the evidence for its wider scope and observed business-rule failures.

### Independent review and verification

Verified both confirmed examples against Newman, persisted snapshots and the actual CI results.

Report two separate smoke demos and the genuine red full run. Keep all original oracles.

Verification: Pinned API spec and functional requirements; design audit records and actual evidence where applicable.  
Follow-up: None.  
Deliverable: reports/Bug_Report.md and reports/CICD_Report.md

## INT-0006 · Skill Demo · API C

Sent 2026-12-06T10:32:58+07:00 · output saved 2026-12-06T10:33:32+07:00. STUDENT_PROXY (/root) to AI_TESTING_ASSISTANT (/root/ai_testing_assistant) via OpenAI Codex collaboration.

Execute real AI semantic generation with the extracted spec packet

### Original prompt

```text
INT-0006. Demonstrate the new agent-skill by reading agent-skill/SKILL.md and agent-skill/examples/product-contract.md. Propose exactly five JSON test-design candidates for POST /api/products: one domain boundary, one required-field failure, one independent persistence/integrity check, one response observation, and one defensive access-control source review. Use only the extracted packet as the oracle. Normal authenticated admin only where HTTP is intended. Avoid vulnerability reproduction, exploit and attack payloads. Output a fenced json array conforming to the skill schema, followed by a short ambiguity note, to ai-audit/raw/INT-0006.output.md. Return its path. Do not edit other files.
```

### Original output

# INT-0006 · Generator skill demonstration

```json
[
  {
    "id": "DEMO-C-01",
    "technique": "Domain boundary",
    "scenario": "Create with a name at the inclusive 255-character limit.",
    "input": {
      "method": "POST",
      "path": "/api/products",
      "actor": "authenticated admin",
      "body": {
        "name": "DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",
        "price": 100000,
        "category_id": 1
      }
    },
    "outcome": "One product is created with the supplied finite positive price, seeded category reference, and exact 255-character name.",
    "evidence": "Capture request and result. Independently read the new row and verify its name length and value.",
    "oracle": "contract",
    "source": "FR-15 name limit and required data; API §3.3 create request"
  },
  {
    "id": "DEMO-C-02",
    "technique": "Required-field validation",
    "scenario": "Submit a product without its required price.",
    "input": {
      "method": "POST",
      "path": "/api/products",
      "actor": "authenticated admin",
      "body": {
        "name": "Demo Missing Price",
        "category_id": 1
      }
    },
    "outcome": "The create is rejected and the product set is unchanged.",
    "evidence": "Capture the response and verify that the uniquely named fixture does not exist after the request.",
    "oracle": "contract",
    "source": "FR-15 required positive price"
  },
  {
    "id": "DEMO-C-03",
    "technique": "Persistence and reference integrity",
    "scenario": "Persist a new product against an independently verified seeded category.",
    "input": {
      "method": "POST",
      "path": "/api/products",
      "actor": "authenticated admin",
      "body": {
        "name": "Demo Category Integrity",
        "price": 23,
        "category_id": 1
      }
    },
    "outcome": "The new product persists with the requested name, positive price and reference to the seeded existing category.",
    "evidence": "Before sending, verify category 1 exists and the named product does not. Afterward, independently read the product and category, and verify the new product references the same existing category.",
    "oracle": "contract",
    "source": "FR-15 create and existing-category requirements; API §3.3 category_id example"
  },
  {
    "id": "DEMO-C-04",
    "technique": "Response observation",
    "scenario": "Characterize the response to a routine admin create.",
    "input": {
      "method": "POST",
      "path": "/api/products",
      "actor": "authenticated admin",
      "body": {
        "name": "Demo Response Product",
        "price": 48000,
        "description": "Ceramic cup",
        "imageUrl": "https://example.com/cup.png",
        "category_id": 1
      }
    },
    "outcome": "Record actual response status, media type and body shape as observations.",
    "evidence": "Keep the response status, media type and top-level field names and types if JSON parses. Use a separate fixture read to distinguish the response from persistence.",
    "oracle": "observation",
    "source": "API §3.3 gives the request example and omits a response schema or exact status"
  },
  {
    "id": "DEMO-C-05",
    "technique": "Defensive access-control review",
    "scenario": "Review the authentication and admin authorization gates on the create handler.",
    "input": {
      "method": "POST",
      "path": "/api/products",
      "execution": "source review only"
    },
    "outcome": "The route should require a valid signed identity with admin role before any product write can occur.",
    "evidence": "Record route registration and gate references, and verify their ordering on every write path by source inspection.",
    "oracle": "source-review",
    "source": "FR-12 valid JWT and admin role requirements"
  }
]
```

The packet omits exact response schemas, status codes and formatting or nullability rules for description and imageUrl. The demonstration assumes category 1 exists in a disposable fixture and uses a normal authenticated admin for HTTP cases.

### Independent review and verification

Ran the shipped validator on five real candidates. Confirmed one literal 255-character name and two conservative oracle labels.

Preserve the original, extracted JSON and validator output. Keep this skill sample independent of suite totals.

Verification: Pinned API spec and functional requirements; design audit records and actual evidence where applicable.  
Follow-up: None.  
Deliverable: agent-skill/examples/
