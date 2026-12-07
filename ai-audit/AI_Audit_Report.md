# Báo cáo kiểm toán sử dụng AI

Tôi sử dụng công cụ AI cho các công việc sau. Codex hỗ trợ tìm hiểu kỹ thuật kiểm thử, phân tích yêu cầu, sinh và rà soát ca kiểm thử, bổ sung ca, tự động hóa, viết báo cáo, đánh giá và đóng gói.

**Sinh viên** Dương Trọng Hòa · MSSV 23120127. Hai tác nhân Codex tham gia gồm tác nhân đại diện sinh viên (`/root`) và trợ lý kiểm thử AI (`/root/ai_testing_assistant`). Hồ sơ không có mã định danh mô hình cụ thể. Giờ lưu đầu ra lấy từ siêu dữ liệu của tệp đầu ra do trợ lý lưu. Prompt và đầu ra bên dưới giữ nguyên ngôn ngữ gốc để đối chiếu với hồ sơ từng lượt.

Sinh viên cho biết môn học cho phép AI thay thế hoàn toàn. Đề gốc có yêu cầu sinh viên tự rà soát và tự vẽ sơ đồ. Sơ đồ hiện tại được ghi nhận do tác nhân Codex đại diện sinh viên tạo. Sau yêu cầu hạn chế điều khiển giao diện, bằng chứng cho các lượt ghi nhận được lấy từ rà mã nguồn, thực thi bằng dòng lệnh và artifact tải từ máy chủ. Ngày 07/12/2026, sinh viên cung cấp ảnh chụp giao diện. Codex đối chiếu ảnh và tệp đính kèm trực tiếp trên GitHub. [Nguồn ảnh minh chứng](../evidence/screenshots/README.md)

INT-0001 đến INT-0006 là các lượt ban đầu, có nhận xét tương ứng trong hồ sơ gốc. INT-0007 đến INT-0010 thuộc vòng rà soát và khắc phục sau đó. Các nhận xét mới đánh giá lại kết luận trước dựa trên bằng chứng bổ sung.

INT-0011 và INT-0012 xử lý phương án dùng Fixed SUT riêng. Bộ kiểm thử dùng chung được chốt sau khi bổ sung hai ca đọc lịch sử đơn bằng tài khoản của chủ đơn. Các lượt chạy và trao đổi trước đó vẫn có trong hồ sơ.

INT-0005 được gửi lúc 10:29:37 (UTC+07:00). Hai lượt A và B liên quan bắt đầu lúc 10:26:35 và 10:26:58, được lưu tại các commit `a8d30a3` và `dd7fab6`. Lượt chạy toàn bộ sau đó bắt đầu lúc 10:35:09, với artifact được lưu tại `5dc9492`. Các mốc phân biệt giờ chạy A/B, giờ trao đổi và giờ chạy toàn bộ bộ kiểm thử.

Yêu cầu tổng và các chỉ dẫn cá nhân được lưu trong thư mục làm việc. Có thể đối chiếu 12 lượt Codex với [prompt và đầu ra gốc trên GitHub](https://github.com/duongtronghoa/hw06-api-testing/tree/46c74fdef9a0ca5f3bf47243b435edbcddc03244/ai-audit/raw).

## Lịch sử ChatGPT ngoài Codex

Sinh viên yêu cầu bổ sung lịch sử ChatGPT ngoài Codex. Đang chờ transcript gốc có mốc thời gian, prompt và đầu ra để đưa vào phụ lục.

## Dòng thời gian

Các mốc dùng múi giờ UTC+07:00. Mỗi khoảng ghi giờ gửi prompt đầu tiên và giờ lưu đầu ra cuối cùng của giai đoạn. Các Git commit ghi nhận những bước xử lý minh chứng và đóng gói sau đó.

| Ngày và giờ | Công việc | Minh chứng |
|---|---|---|
| 06/12/2026, 10:20:45–10:33:32 | Thảo luận đặc tả, thiết kế ca, rà kết quả chạy và thiết kế trình sinh ca | INT-0001 đến INT-0006 |
| 06/12/2026, 10:55:17–11:08:20 | Rà kiểm tra nghiệp vụ, phạm vi phòng thủ và đề xuất ca bổ sung | INT-0007 đến INT-0010 |
| 06/12/2026, 11:34:00–11:42:53 | Chốt bộ kiểm thử và chẩn đoán hồi quy ban đầu trên Fixed SUT | INT-0011 và INT-0012 |
| 06/12/2026, 12:33:46 | Tách artifact Original chạy cục bộ và chạy trên GitHub Actions | Git commit `b1d87d1` |
| 07/12/2026, 09:15:57 | Kiểm tra và lập danh mục ảnh sinh viên cung cấp | Git commit `fcfc169` |
| 07/12/2026 | Chốt gói nộp và viết phê bình AI bằng tiếng Việt | [Trạng thái trong README](../README.md#submission-status) |

## INT-0001 · Tìm hiểu kỹ thuật · API A/B/C

Gửi lúc 2026-12-06T10:20:45+07:00 · lưu đầu ra lúc 2026-12-06T10:21:22+07:00. `STUDENT_PROXY (/root)` gửi đến `AI_TESTING_ASSISTANT (/root/ai_testing_assistant)` qua OpenAI Codex collaboration.

**Mục tiêu** · Xác định điều kiện đánh giá theo đặc tả và cách chuẩn bị dữ liệu kiểm thử.

### Prompt gốc

```text
INT-0001. You are AI_TESTING_ASSISTANT. STUDENT_PROXY will independently review your work. Read the eight-page assignment (materials) if useful and the contract in .sut/api_specification.md and .sut/README.md. Explain briefly how equivalence partitions, boundary values, state transitions and response checks apply to these specific APIs A PUT /api/users/me, B PUT /api/orders/:id/cancel, C POST /api/products. Identify gaps between examples and normative rules (especially undocumented response shape/status, partial updates, shipping wording and optional product fields). Distinguish pass/fail oracles from observational probes and suggest repeatable fixtures. For security use only defensive source review and normal identity checks, no attacks, vulnerability reproduction, exploitation, crafted auth inputs, or payloads. Do not generate cases yet. Write your full original response in UTF-8 to ai-audit/raw/INT-0001.output.md and return the file path. Do not edit other files.
```

### Đầu ra gốc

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

### Rà soát và kiểm chứng độc lập

Đã đối chiếu thứ tự ưu tiên giữa quy tắc và ví dụ với API §§2.2, 3.3, 4.6 và FR-04/10/12/15.

**Quyết định** · Dùng thay đổi trạng thái và ràng buộc nghiệp vụ để kết luận. Ghi nhận chi tiết phản hồi dưới dạng quan sát.

**Căn cứ kiểm chứng** · Đặc tả API và yêu cầu chức năng đã ghim, hồ sơ rà soát thiết kế và bằng chứng thực tế tương ứng.

**Lượt tiếp nối** · INT-0002.

**Tài liệu liên quan** · `Knowledge_Notes.md`

## INT-0002 · Sinh ca kiểm thử · API A

Gửi lúc 2026-12-06T10:21:48+07:00 · lưu đầu ra lúc 2026-12-06T10:22:46+07:00. `STUDENT_PROXY (/root)` gửi đến `AI_TESTING_ASSISTANT (/root/ai_testing_assistant)` qua OpenAI Codex collaboration.

**Mục tiêu** · Sinh ca cập nhật hồ sơ và phân biệt điều kiện theo đặc tả với kiểm thử thăm dò.

### Prompt gốc

```text
INT-0002. Your analysis identified the missing exact response schema and partial-update rules. For API A only, turn that distinction into 35 or more useful original cases. Use actual FR-04 and API spec §2.2. Include representative 9/10/11/12-digit and leading-zero phone partitions, safe wrong JSON types, normal profile persistence/overwrite, missing auth as a standard control, input optionality probes, and JSON response observations. Avoid exploit, role/identity mutation payloads, and cross-account requests. Use a full valid baseline { "name":"HW06 Fixture","phone":"0912345678","shipping_address":"101 Test Street" }. Output a pipe-delimited table in a fenced code block with exactly six columns: technique|title|operation|data JSON|expectation|basis. Operation is put (merge data object over baseline), raw (send exact data), anonymous (send baseline without authorization), repeat (send merged body twice), or review (no HTTP). Expectation starts with one machine token OK, REJECT, OBSERVE, AUTH, or STATIC, followed by a space and your actual expected outcome. Use plain JSON, no pipes inside fields, no Markdown table separator or line breaks inside rows. Include distinct coverage, no filler. You may include explicit source-review case(s) for security. Save the full original output in ai-audit/raw/INT-0002.output.md and return its path. Do not edit other files.
```

### Đầu ra gốc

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

### Rà soát và kiểm chứng độc lập

Đã đọc 38 ca A và kiểm tra dữ liệu tại các giá trị biên. A-031 và A-033 cần sửa cách diễn đạt và xác minh dữ liệu lưu ở từng bước.

**Quyết định** · Chấp nhận 36 ca gốc, sửa 2 ca và ghi nhận các ca bổ sung riêng.

**Căn cứ kiểm chứng** · Đặc tả API và yêu cầu chức năng đã ghim, hồ sơ rà soát thiết kế và bằng chứng thực tế tương ứng.

**Lượt tiếp nối** · INT-0005.

**Tài liệu liên quan** · `cases/A.json`

## INT-0003 · Sinh ca kiểm thử · API B

Gửi lúc 2026-12-06T10:24:09+07:00 · lưu đầu ra lúc 2026-12-06T10:25:16+07:00. `STUDENT_PROXY (/root)` gửi đến `AI_TESTING_ASSISTANT (/root/ai_testing_assistant)` qua OpenAI Codex collaboration.

**Mục tiêu** · Kiểm tra FR-10 rồi sinh ca cho trạng thái đơn, mã đơn và phản hồi khi chủ đơn hủy.

### Prompt gốc

```text
INT-0003. For API B only, use FR-10 and API §4.6. I accepted your earlier owner-guard interpretation and your point that the exact response, order ID grammar, optional body and outside side effects are unspecified. Propose at least 35 distinct useful original cases across transition, identity, contract/error shape, and exploratory input dimensions. Use only the ordinary owner or a no-token check for legitimate fixture orders. No cross-account requests, crafted credentials, vulnerability reproduction or exploitation. For setup assume disposable orders with deterministic, independently verified states and use expected error without prescribing exact HTTP status. Output the same six pipe-delimited columns technique|title|operation|data JSON|expectation|basis in a fenced code block. B operations: cancel (one request), repeat (cancel same pending or confirmed order twice), anonymous, or review. Data JSON keys only state (pending/confirmed/shipping/delivered/canceled; default pending), id (omit for fixture ID, 'unknown' for known absent ID, 'leading-zero' for the fixture with a zero prefix, or plain safe alternate ID string/number), body (optional exact JSON body), amount/address (optional harmless fixture values). Do not use an empty path segment or any characters usable as an attack payload. Expectation starts OK, REJECT, OBSERVE, AUTH, or STATIC. Limit speculative cases and give each a meaningful purpose. Save original output in ai-audit/raw/INT-0003.output.md and return its path. Do not edit other files.
```

### Đầu ra gốc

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

### Rà soát và kiểm chứng độc lập

Đã đọc 38 ca B. B-011 mô tả kiểm tra lịch sử qua HTTP nhưng thiếu lượt đọc HTTP. B-012 thiếu dữ liệu đối chứng đã nêu.

**Quyết định** · Chấp nhận 36 ca gốc và sửa 2 ca. Dùng quy tắc tường minh của FR-10 cho B-003.

**Căn cứ kiểm chứng** · Đặc tả API và yêu cầu chức năng đã ghim, hồ sơ rà soát thiết kế và bằng chứng thực tế tương ứng.

**Lượt tiếp nối** · INT-0005.

**Tài liệu liên quan** · `cases/B.json`

## INT-0004 · Sinh ca kiểm thử · API C

Gửi lúc 2026-12-06T10:25:48+07:00 · lưu đầu ra lúc 2026-12-06T10:26:52+07:00. `STUDENT_PROXY (/root)` gửi đến `AI_TESTING_ASSISTANT (/root/ai_testing_assistant)` qua OpenAI Codex collaboration.

**Mục tiêu** · Sinh ca tạo sản phẩm cho ba trường bắt buộc và xác định các biến thể cần quan sát.

### Prompt gốc

```text
INT-0004. For API C only, use FR-15, FR-12, and API §3.3. Follow up on your distinction between the three required fields and the two optional illustrated fields. Generate 35 or more distinct original cases. Include exact 254/255/256 name length, price sign and JSON type, existing category versus an absent reference, optional fields and duplicate behavior, persistence, and response schema observations. Access control cases must be static source review only; every HTTP create candidate assumes a correctly authenticated seeded admin on a local disposable SUT. No attack, exploit, vulnerability reproduction, crafted token, or alternate-role payload. Output the same six columns technique|title|operation|data JSON|expectation|basis as a fenced code block. Operations are post (merge over valid baseline), raw (use exact JSON), duplicate (same as post with an earlier row of same name), or review. Valid baseline is {"name":"HW06 Fixture Product","price":100000,"description":"Fictional QA product","imageUrl":"https://example.com/product.png","category_id":1}. Existing seeded categories 1–3 and absent 999999999. Expectation token OK, REJECT, OBSERVE or STATIC. Use literal test data, no expression macros, no pipes inside fields. A schema observation should not claim an exact response format. Save full original output in ai-audit/raw/INT-0004.output.md and return its path. Do not edit other files.
```

### Đầu ra gốc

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

### Rà soát và kiểm chứng độc lập

Đã đọc 41 ca C và kiểm đếm độ dài thực tế của tên. C-021, C-035 và C-036 còn thiếu dữ liệu kiểm thử hoặc điều kiện đối chiếu đủ căn cứ.

**Quyết định** · Chấp nhận 38 ca gốc và sửa 3 ca. Đọc lại dữ liệu đã lưu để phân biệt việc ghi sản phẩm thành công với sai khác chỉ xuất hiện trong phản hồi.

**Căn cứ kiểm chứng** · Đặc tả API và yêu cầu chức năng đã ghim, hồ sơ rà soát thiết kế và bằng chứng thực tế tương ứng.

**Lượt tiếp nối** · INT-0006.

**Tài liệu liên quan** · `cases/C.json`

## INT-0005 · Rà soát sau thực thi · API A/B

Gửi lúc 2026-12-06T10:29:37+07:00 · lưu đầu ra lúc 2026-12-06T10:30:02+07:00. `STUDENT_PROXY (/root)` gửi đến `AI_TESTING_ASSISTANT (/root/ai_testing_assistant)` qua OpenAI Codex collaboration.

**Mục tiêu** · Chất vấn các lỗi thực tế và phạm vi của lượt kiểm tra nhanh trên CI.

### Prompt gốc

```text
INT-0005. Follow up on your proposed cases after independent audit and a local Newman run. In A, invalid nine-digit values returned HTTP 200 and the stored phone changed. In B, canceling a shipping order belonging to the ordinary reviewing fixture owner returned HTTP 200 and the state changed, even though the broader API wording was ambiguous. We observed that exact status/response shape was absent and removed an unimplemented claim that B-011 validates the history HTTP view. Please critique whether these are justified business-rule findings or false positives, propose remediation goals without providing security exploit or vulnerability reproduction instructions, and explain what evidence a CI smoke demo can legitimately show when the full suite detects bugs. Keep response short, and write exact original output to ai-audit/raw/INT-0005.output.md. Return its path, with no other edits.
```

### Đầu ra gốc

# INT-0005 · Review of local findings

**A is a justified FR-04 finding.** The stored nine-digit phone is outside FR-04's 10–11-digit range. HTTP 200 corroborates acceptance. Readback establishes the business-rule violation even though API §2.2 omits exact response codes. Validate supplied phone values before persistence, preserve leading zeros, and leave the existing profile intact when input fails validation.

**B is a justified FR-10 finding** when the evidence establishes an ordinary authenticated owner, an initial shipping state, and a final canceled state. The explicit ordinary-user shipping guard in FR-10 resolves the broader wording in API §4.6. Enforce the documented transition matrix before committing an order state change and surface a clear error for a prohibited transition. Keep B-011's history-view coverage claim only if the HTTP view is actually exercised and verified.

**The CI smoke demo is scoped evidence.** A green run can show that the named subset runs end to end and that its assertions pass. A failing run can show that CI detects a disclosed assertion change and publishes the resulting report. Include the case IDs, commits, workflow links and actual reports for both runs. The full suite remains the evidence for its wider scope and observed business-rule failures.

### Rà soát và kiểm chứng độc lập

Đã kiểm chứng hai ví dụ lỗi bằng Newman, dữ liệu đã lưu và kết quả CI thực tế.

**Quyết định** · Ghi nhận riêng hai lượt kiểm tra nhanh và lượt chạy toàn bộ bộ kiểm thử có lỗi thực tế. Giữ điều kiện đánh giá ban đầu.

**Căn cứ kiểm chứng** · Đặc tả API và yêu cầu chức năng đã ghim, hồ sơ rà soát thiết kế và bằng chứng thực tế tương ứng.

**Lượt tiếp nối** · Không có.

**Tài liệu liên quan** · `reports/Bug_Report.md` và `reports/CICD_Report.md`

## INT-0006 · Minh họa Agent Skill · API C

Gửi lúc 2026-12-06T10:32:58+07:00 · lưu đầu ra lúc 2026-12-06T10:33:32+07:00. `STUDENT_PROXY (/root)` gửi đến `AI_TESTING_ASSISTANT (/root/ai_testing_assistant)` qua OpenAI Codex collaboration.

**Mục tiêu** · Dùng phần đặc tả đã trích xuất làm đầu vào để AI thực sự sinh ca.

### Prompt gốc

```text
INT-0006. Demonstrate the new agent-skill by reading agent-skill/SKILL.md and agent-skill/examples/product-contract.md. Propose exactly five JSON test-design candidates for POST /api/products: one domain boundary, one required-field failure, one independent persistence/integrity check, one response observation, and one defensive access-control source review. Use only the extracted packet as the oracle. Normal authenticated admin only where HTTP is intended. Avoid vulnerability reproduction, exploit and attack payloads. Output a fenced json array conforming to the skill schema, followed by a short ambiguity note, to ai-audit/raw/INT-0006.output.md. Return its path. Do not edit other files.
```

### Đầu ra gốc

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

### Rà soát và kiểm chứng độc lập

Đã chạy công cụ xác thực của dự án trên 5 ca đề xuất. Kiểm đếm một tên dài đúng 255 ký tự và kiểm tra hai nhãn đánh giá thận trọng.

**Quyết định** · Lưu đầu ra gốc, JSON đã trích và kết quả xác thực. Tính các ca minh họa riêng khỏi thống kê bộ kiểm thử.

**Căn cứ kiểm chứng** · Đặc tả API và yêu cầu chức năng đã ghim, hồ sơ rà soát thiết kế và bằng chứng thực tế tương ứng.

**Lượt tiếp nối** · Không có.

**Tài liệu liên quan** · `agent-skill/examples/`

## INT-0007 · Phương pháp rà soát · API A/B/C

Gửi lúc 2026-12-06T10:55:17+07:00 · lưu đầu ra lúc 2026-12-06T10:55:50+07:00. `STUDENT_PROXY (/root)` gửi đến `AI_TESTING_ASSISTANT (/root/ai_testing_assistant)` qua OpenAI Codex collaboration.

**Mục tiêu** · Phân biệt bằng chứng đọc mã phòng thủ với bằng chứng thực thi và xác định điều kiện đánh giá cho mỗi loại.

### Prompt gốc

```text
INT-0007. Continue as AI_TESTING_ASSISTANT for HW06 independent remediation. Use .sut/api_specification.md, .sut/README.md and reports/Security_Review.md. Explain a practical audit taxonomy for explicitly specified business behavior, underspecified representation/normalization, compatibility-only schema, and defensive security evidence. Compare ownership evidence from normal authorized operations and a source review, as well as scope of SEC-01 through SEC-07. Treat the known role/write guard findings as source-only. Do not propose exploit requests, bypass or vulnerability reproduction. Do not draft new cases yet. Write the actual full answer to ai-audit/raw/INT-0007.output.md and return the path. Do not edit other files.
```

### Đầu ra gốc

# INT-0007 · Audit taxonomy and allocation of security evidence

| Evidence category | Audit treatment |
|---|---|
| Explicit business behavior | Cite the requirement and separately verify the operation outcome and persisted state. FR-04 sets the length and leading digit of a supplied phone. FR-10 defines when an ordinary owner can cancel an order, including the shipping prohibition. FR-15 requires a product name of at most 255 characters, a positive numeric price and an existing category. Record the actual HTTP status, but apply an exact status assertion only if the contract provides one. |
| Underspecified input representation or normalization | Record the exact JSON value, response and stored representation. Mark the result observational when the contract leaves room for rejection, normalization or acceptance, such as profile field omission, trimming and optional product field nullability. Keep normative parts visible within an observation. For example, if a representation is accepted and persisted as a phone, the stored phone still has to satisfy FR-04. |
| Compatibility-only response shape | Characterize media type, parseability, key names and types and retain a pinned baseline. The examples in API §§2.2 and 3.3 describe requests, and §4.6 describes the outcome without a response schema. A response change may warrant a compatibility review against the documented baseline or an explicit consumer contract. Grade business compliance separately. |
| Defensive security evidence | Use authenticated routine operations for evidence of the supported path, then inspect the source controls for coverage of all relevant code branches. Record route and guard locations, the governing requirements, and the evidence type. Report the known profile write-allowlist gap and create-product authentication and role-guard gaps as source-only findings from the pinned review. |

A normal authorized operation can show that the signed-in fixture's intended record changed and that comparison fixtures retained their state in that run. This supports identity binding on the path exercised. Source can additionally show whether the signed identity determines the profile write target, whether order lookup is constrained by the authenticated owner, and whether the write depends on that scoped lookup. Authentication by itself does not establish ownership. A successful admin create establishes the supported admin path only. A source review can assess JWT and admin gates before every product write without using an alternate actor. Keep observed state, source conclusions and remaining uncertainty in separate evidence fields.

| Requirement | Scope for the selected endpoints |
|---|---|
| SEC-01 | Password storage is outside the three selected mutation contracts. Supplying normal fixture credentials during setup does not verify how they are stored. |
| SEC-02 | JWT authentication applies to all three selected mutation routes. Routine authorized operations and the observed missing-credential check on guarded routes provide limited execution evidence. The product-create gap remains source-only. |
| SEC-03 | The admin role gate directly applies to product creation through FR-12. Keep the finding and remediation source-only. The customer profile and cancellation routes require their own identity and ownership controls. |
| SEC-04 | Escaping is a property of display paths. Persistence of ordinary profile or product text gives no conclusion about safe frontend rendering. Review the relevant rendering code in a separate scope. |
| SEC-05 | Review parameter binding on the database paths used by the three selected mutations. The pinned report records bound operations for order lookup/update and product insertion. A route-level conclusion supports only the inspected statements. |
| SEC-06 | Profile role immutability is specific to the profile update path. Review the server-side writable-field allowlist and record the existing gap as source-only. |
| SEC-07 | Password-reset OTP requirements are outside the selected routes. They need reset-specific evidence for generation, expiry and one-time use. |

References in the workspace: `.sut/api_specification.md` §§2.2, 3.3 and 4.6, `.sut/README.md` FR-04, FR-10, FR-11, FR-12, FR-15 and SEC-01–07, and `reports/Security_Review.md` for the findings pinned to the upstream revision.

### Rà soát và kiểm chứng độc lập

Đã đối chiếu SEC-01–07 và FR-04/10/11/12 với khai báo ba API, logic ghi và các vị trí trên giao diện. Trợ lý phân biệt một yêu cầu có xác thực thành công với bằng chứng hệ thống thực thi kiểm soát.

**Quyết định** · Bổ sung kiểm tra danh tính hợp lệ và việc từ chối thông tin xác thực trong phạm vi đã định. Ghi nhận các khoảng trống đã biết bằng bằng chứng đọc mã.

**Căn cứ kiểm chứng** · Mã nguồn và yêu cầu EShop đã ghim, bản mốc `5dc9492` và minh chứng ca kiểm thử cũng như lượt chạy sau khi sửa.

**Lượt tiếp nối** · INT-0008.

**Tài liệu liên quan** · `reports/Security_Review.md`

## INT-0008 · Chất vấn điều kiện đánh giá · API A/B/C

Gửi lúc 2026-12-06T10:56:26+07:00 · lưu đầu ra lúc 2026-12-06T10:57:46+07:00. `STUDENT_PROXY (/root)` gửi đến `AI_TESTING_ASSISTANT (/root/ai_testing_assistant)` qua OpenAI Codex collaboration.

**Mục tiêu** · Đối chiếu cách phân loại ca với các thay đổi dữ liệu đã ghi nhận.

### Prompt gốc

```text
INT-0008. Follow-up to INT-0007 on layered test oracles. Inspect the original full run evidence/local/full/Newman_Report.json and the pinned FR-04/10/12/15 with API §§2.2, 3.3, 4.6. A-009 stored whitespace, A-012/A-013 stored non-phone text, A-014/A-015 explicitly cleared phone, A-026 omitted it. Explain which observed rows retain an outcome ambiguity and which postconditions are still assertable. Challenge B-030 through B-033 and C-037's status-only or schema-only checks. Assess whether C-016 or C-017 confirms an input defect under the actual heading "Ràng buộc đầu vào", given SQLite's normalized persistence and RFC 8259's separate wire types. State counterarguments and evidence, without generating a new case set. Do not propose exploit requests or reproduce security findings. Write your full answer to ai-audit/raw/INT-0008.output.md and return the path. Do not edit other files.
```

### Đầu ra gốc

# INT-0008 · Layered oracles in the original full run

The original `evidence/local/full/Newman_Report.json` records test inputs, response metadata and stored snapshots. In the original harness, the `OBSERVE` status test accepted any code from 100 through 599, and the persistence evaluator returned without asserting those rows. B-030–B-033 and C-037 also had labeled compatibility-schema checks. Those checks require the baseline keys and JSON media type and disallow extra fields. They can detect shape drift even when all business rules still hold. Conversely, the expected shape with a wrong HTTP outcome or state could satisfy both original checks.

## A · Representation ambiguity and validity after acceptance

| Evidence | What remains open | What the observed aftermath supports |
|---|---|---|
| A-009 returned 200 and stored the phone with leading and trailing spaces. | FR-04 does not decide whether the incoming value should be trimmed, rejected or otherwise normalized. | The raw stored value is outside the stated phone form. If the database stores a raw display input and some application boundary independently normalizes it before it becomes the effective profile phone, a verified effective-value read could rebut the defect. This run supplies no such read or separate normalized field. |
| A-012 and A-013 returned 200 and stored the same text `[object Object]` for a singleton array and a JSON object, respectively. | Valid coercion of a structured value versus rejection is undocumented. | Neither observed outcome is valid coercion. The resulting populated phone is neither the original valid value nor a phone conforming to FR-04. This supports a postcondition failure without imposing a named response status or blanket rule for every structured input. |
| A-014 stored null and A-015 stored the empty string, both with 200. | FR-04 does not establish whether explicit null/empty is a supported clear operation, a no-op or invalid input. It also does not define a storage representation for a cleared phone. | Both requests replaced an existing valid value with distinct raw absence-like values. Treat clearing as observed. If the empty string is exposed as a populated phone value it fails the format rule. The current evidence does not establish that distinction. |
| A-026 omitted phone, returned 200 and stored null. | API §2.2 does not choose between partial update, replacement or rejection, or specify the default for an omitted field. | The previous phone was cleared and the submitted name/address were persisted. Requiring preservation assumes partial-update semantics. The conforming postconditions independent of omission policy are valid supplied values on successful write, preservation of protected account fields, and FR-04 validity of any populated effective phone. The original snapshots record unchanged role and email for these routine inputs. |

For A-009, A-012 and A-013, retain the input-handling observation while separately evaluating the validity of the resulting populated phone. The A-014/A-015/A-026 results describe three different input semantics even when two results share the same null representation. The contract would need a clearer policy to assign a required response or required retention for those rows.

## B and C · Attach business outcomes to response observations

- **B-030.** The original run observed 200, a string `message`, and `confirmed → canceled`. FR-10 and API §4.6 justify requiring successful owner cancellation and independently observing the selected order in `canceled`. A message compatible with the baseline does not prove the transition.
- **B-031.** The run observed 400, a string `error`, and the selected order remaining `delivered`. FR-10 justifies requiring an appropriate rejection and an unchanged terminal state. A schema check would still accept an error-shaped success that moved the order.
- **B-032.** The run observed 401, a string `error`, and the fixture remaining `confirmed`. API §4's JWT requirement justifies requiring a refused unauthenticated mutation and unchanged fixture state. Keep the precise status and error shape as baseline observations. This routine missing-credential evidence concerns the exercised route and fixture.
- **B-033.** The run observed 404, a string `error`, and the tracked control fixture remaining `confirmed`. Cancellation cannot succeed on a verified nonexistent target. Check rejection and preservation in the monitored fixture scope. The captured control order is evidence for that one order, and the observation does not establish neutrality across the whole store.
- **C-037.** The run observed 200, a `message` string and numeric-shaped `id`, and independently found one new record with the submitted profile of product values. FR-15 and API §3.3 support requiring creation and persisted inputs with the existing category preserved as a reference. The exact status and response keys remain compatibility evidence. The original report shows the field type and stored row ID without reporting the actual response ID value. Do not claim it was matched to the row.

## C-016 and C-017 · Input type versus stored type

FR-15 places “phải là số dương (> 0)” under “Ràng buộc đầu vào.” Under that input-level reading, both rows confirm manifestations of the same price-input validation defect. C-016 sent JSON string `"100000"`, received 200, and created a row with stored price `100000`. C-017 sent JSON boolean `true`, received 200, and created a row with stored price `1`. The declaration and API §3.3's numeric example support evaluating the supplied price as a number before persistence. RFC 8259 §3 distinguishes number, string and true at the JSON boundary. It does not itself set the endpoint's business rule. [RFC 8259, §3](https://www.rfc-editor.org/rfc/rfc8259#section-3)

A coercion-tolerant contract could accept a numeric string and interpret it as the corresponding number. That is a stronger counterargument for C-016 than for C-017, because the string denotes a decimal amount and a Boolean denotes truth rather than price. The API supplies neither a coercion rule nor an exception for either type. SQLite numeric affinity can store numeric text as an integer and SQLite represents booleans as integers. Whatever layer performed the conversion here, the observed numeric database value cannot prove numeric input. The evidence is the conjunction of serialized request type, client-visible acceptance and a new row. Exact HTTP 4xx selection remains unspecified. [SQLite datatypes and affinity](https://sqlite.org/datatype3.html#type_affinity)

FR-12 is a separate authentication and authorization requirement. C-016/C-017 were conducted using the ordinary authenticated admin and support an input-validation finding. Conclusions on the separate product-create guards remain in the source review.

### Rà soát và kiểm chứng độc lập

Đã kiểm tra các trạng thái dữ liệu đã lưu và mục ràng buộc đầu vào FR-15. A-009/012/013 lưu số điện thoại sai dạng. A-014/015/026 chưa xác định được quy tắc xóa giá trị hoặc bỏ trường. RFC 8259 phân biệt kiểu dữ liệu gửi qua HTTP của C-016 và C-017. Sáu schema ban đầu phản ánh tính tương thích.

**Quyết định** · Yêu cầu kiểm tra kết quả nghiệp vụ ở A-037, B-030–033 và C-037. Xếp hai ca giá vào BUG-C-02 và ghi nhận cách diễn giải khác về chuỗi chứa số.

**Căn cứ kiểm chứng** · Mã nguồn và yêu cầu EShop đã ghim, bản mốc `5dc9492` và minh chứng ca kiểm thử cũng như lượt chạy sau khi sửa.

**Lượt tiếp nối** · INT-0009.

**Tài liệu liên quan** · `design/remediation/oracles.json`

## INT-0009 · Hiệu chỉnh ca có mục tiêu · API A/B/C

Gửi lúc 2026-12-06T10:59:13+07:00 · lưu đầu ra lúc 2026-12-06T10:59:47+07:00. `STUDENT_PROXY (/root)` gửi đến `AI_TESTING_ASSISTANT (/root/ai_testing_assistant)` qua OpenAI Codex collaboration.

**Mục tiêu** · Rà các kiểm soát xác thực và quyền sở hữu trong phạm vi thực thi đã định.

### Prompt gốc

```text
INT-0009. Review only the focused remediation candidates in design/remediation/security-candidates.json and the decisions from INT-0007/0008. Propose precise case wording and independent evidence for A-106/A-107 and B-106/B-107 (obviously invalid credential with protected existing middleware; independently logged-in fixture users operating only on their own resources). For the known A-036, C-039 and C-040 discrepancies, formulate defensively worded source-only acceptance criteria and identify what these executions do not verify. For C-037, specify how response ID correlation should be classified given there is no exact response schema. No bypass, privileged field request, unauthorized write to known missing guards, or exploit instructions. Write the full actual answer to ai-audit/raw/INT-0009.output.md and return the path, without editing other files.
```

### Đầu ra gốc

# INT-0009 · Focused remediation wording and evidence

| Case | Wording and independent evidence |
|---|---|
| A-106 | **A plainly invalid credential cannot change a profile.** On the route with the existing JWT middleware, send the ordinary valid profile body using a synthetic test credential that is invalid by construction. Capture the authentication refusal, then independently compare the two distinct fixture profiles before and after. Require unchanged names, phone numbers, addresses, account identifiers and protected attributes for the monitored fixtures. Record the observed status and keep credentials out of the evidence. |
| A-107 | **The second authenticated customer updates their own profile.** Establish each customer's identity through separate normal sign-ins and bind the operation to the second customer's session. Capture distinct initial profile snapshots and use identifiable valid field values in the ordinary self-profile update. Independently verify success, the expected values on the second customer's record and the unchanged first customer's comparison record. Record only fixture labels and required field comparisons. |
| B-106 | **A plainly invalid credential cannot cancel an eligible order.** Establish a disposable owner fixture in pending state and verify the route's existing JWT middleware. Exercise the normal cancellation route with a synthetic credential invalid by construction. Record the authentication refusal and independently verify the same fixture remains pending with the same owner, total and address. A rejected response and unchanged storage are both necessary. |
| B-107 | **The second authenticated customer cancels their own confirmed order.** Establish both identities through separate normal sign-ins. Capture the second customer's confirmed target and the first customer's pending comparison order with distinct IDs and owners. Use the second customer's session for their own order. Require success and a persisted transition to canceled for the target, with other target fields and the first customer's comparison order unchanged. The comparison order is read only by fixture verification. |

The rejection cases exercise the decision reached for one plainly invalid credential on each guarded route. They leave signature validation details, token lifecycle rules and other credential classes unverified. The successful ownership cases show routine identity binding and unchanged monitored comparison records in the runs. Cross-owner rejection, every alternate code path, and whole-store preservation remain outside those observations. Exact response codes and shapes are compatibility evidence unless the specification defines them.

| Source review | Acceptance criteria on the pinned source |
|---|---|
| A-036 | The public profile update constructs its database write from an explicit server-controlled allowlist comprising the documented personal fields. Protected account attributes remain outside this update on every reachable branch. Resolve the write target from authenticated identity. Record route, sanitization and write locations and trace the data flow from parsed values to the final write. |
| C-039 | Every reachable product-create write passes through the server's valid-JWT authentication control before any insertion or other product mutation. The code stops processing when authentication fails. Record route registration, guard and write references and inspect their order. |
| C-040 | After successful authentication, every reachable product-create write checks that the server-trusted identity has the required administrator role before mutation. The code stops processing when authorization fails. Record the trusted identity source, authorization condition and write path. |

Keep all three known discrepancies and their eventual acceptance decisions in source review. Ordinary profile updates demonstrate permitted fields and their observed outcomes. Ordinary admin creates demonstrate the allowed path. Those executions leave prohibited field handling and product-create enforcement outside their dynamic evidence.

**C-037.** Assert creation and persistence from an independent fixture read as the business outcome. When the response includes an `id` treated as a product identifier, capture the actual value and compare it with the independently observed new row ID. This conditional equality is compatibility and response-consistency evidence. A mismatch can be reported as an observed response inconsistency. Absence of the key, its exact type and any mismatch should remain separate from the FR-15 persistence verdict, because API §3.3 supplies no exact response schema or ID promise.

### Rà soát và kiểm chứng độc lập

A-106/B-106 trả 403 và dữ liệu giữ nguyên. A-107/B-107 trả 200, đối chứng dữ liệu độc lập cho thấy các bản ghi đối chứng giữ nguyên. C-037 trả số nguyên trùng mã bản ghi mới. A-036/C-039/C-040 được rà trên mã nguồn đã ghim.

**Quyết định** · Dùng cách diễn đạt theo đúng phạm vi ca và đối chiếu dữ liệu độc lập. Kết luận HTTP giới hạn ở các tình huống đã chạy. Các khoảng trống kiểm soát được ghi riêng theo bằng chứng đọc mã.

**Căn cứ kiểm chứng** · Mã nguồn và yêu cầu EShop đã ghim, bản mốc `5dc9492` và minh chứng ca kiểm thử cũng như lượt chạy sau khi sửa.

**Lượt tiếp nối** · Không có.

**Tài liệu liên quan** · `evidence/local/full/Newman_Report.json`

## INT-0010 · Rà phân lớp đầu vào và dữ liệu kiểm thử · API A/B/C

Gửi lúc 2026-12-06T11:07:33+07:00 · lưu đầu ra lúc 2026-12-06T11:08:20+07:00. `STUDENT_PROXY (/root)` gửi đến `AI_TESTING_ASSISTANT (/root/ai_testing_assistant)` qua OpenAI Codex collaboration.

**Mục tiêu** · Xác định dữ liệu cần đối chiếu khi mã tham chiếu vắng mặt và kiểm tra phân lớp đầu vào.

### Prompt gốc

```text
INT-0010. Validate two focused checklist findings after INT-0008 and INT-0009. For B-015/B-016 and B-018/B-020/B-022, compare single-target snapshots, an independent control, and a full projection of seeded orders. Explain what each establishes about absent references, confirming that numeric spelling policy remains open, and recommend an oracle for the actual fixture and before/after timing. For coverage matrix wording, distinguish explicit, inferred and unspecified constraints for A phone types, B ID/body, C price and category. No new broad case set and no security vulnerability reproduction. Write the full real answer to ai-audit/raw/INT-0010.output.md and return the path. Do not edit other files.
```

### Đầu ra gốc

# INT-0010 · Absent-order evidence and coverage-matrix wording

## Absent references

The current full report records 404 for all five rows. B-015 uses a reserved absent ID and B-016 uses zero. Their recorded before/after objects are real fixture rows with different IDs from the requested route. They establish rejection and preservation of the one tracked row. B-018 (alphabetic spelling), B-020 (long digit spelling) and B-022 (safe-integer-boundary spelling) also record `allOrdersUnchanged: true`. The harness applies a fixture-absence check and compares a deterministic projection of order ID, owner, status, total and address across the run's isolated orders table for those cases. This is stronger evidence of no persisted order changes in the projected fields. The field list and observation interval bound that claim. See `evidence/local/full/Newman_Report.json` and `scripts/run-newman.mjs`.

| Evidence | What it establishes |
|---|---|
| Snapshot of the exact requested row | A failed lookup establishes absence under that lookup's key interpretation at capture time. There is no existing target row to compare for cancellation. Absence alone leaves other orders unexamined. |
| A separate existing control | Before/after equality establishes preservation of that one existing order. The control should have a distinct, documented ID and a meaningful initial state, such as pending. The present B-015/B-016 fixture snapshots function as such controls even though the report places them in the normal before/after fields. |
| A full ordered projection | Identical row IDs, counts and values support preservation of every included order field in the isolated database between captures. The current projection does not include `created_at`; include it if claiming preservation of that field. Direct reads cannot establish that no transient writes or changes to other tables occurred. |

For the five rows, finish seeding, verify the tested reference is absent under the documented fixture lookup, and capture the sorted full order projection immediately before the target HTTP call. Keep the raw path spelling separate from the fixture row ID. Use controlled seeded IDs that do not match the plausible numeric interpretations being considered. Capture the same projection after the response and before the next fixture operation. Assert a client-visible refusal, continued absence and identical projected rows. Record the exact observed HTTP code and shape separately. Apply this same preflight and projection to B-015/B-016 before claiming the stronger assurance already recorded for B-018/B-020/B-022. A lookup comparison against the pinned storage is valid evidence for that fixture. The five observations do not establish an API-wide rule for decimal spelling, zero, numeric precision or alternative normalization.

## Suggested matrix wording

| Input | Explicit requirement | Inference to label | Unspecified behavior |
|---|---|---|---|
| A · phone | FR-04 specifies a valid populated phone beginning with zero and containing 10–11 digits. | API §2.2 illustrates a scalar JSON string. A string can preserve the leading zero. A structured value accepted through conversion still has to yield a valid populated phone. | General coercion of JSON types, digit repertoire, trimming or other normalization, null/empty clearing and omission behavior. A valid populated value is separately assertable. |
| B · ID | API §4.6 targets `:id` and specifies cancellation as a transition to canceled. FR-10 defines the state guards. | The reference must identify an existing eligible owned order for a legitimate successful cancellation. An independently verified absent reference therefore cannot produce a successful cancellation. | Identifier type, grammar, canonical spelling, allowable range, precision, normalization and exact rejection envelope. Zero's absence and unusually large spellings are fixture observations. |
| B · body | No body schema or member rules are provided in §4.6. The same FR-10 state guard applies throughout. | The path and identified order are sufficient for a normal no-body call. If an undocumented body is accepted on an eligible owner fixture, assert the same business transition. | Whether bodies of various shapes are accepted, ignored or rejected, whether unknown members are meaningful, and parser error details. |
| C · price | FR-15 explicitly requires a positive number as input. | API §3.3 illustrates a JSON number. Under the input-level reading, an on-wire string or Boolean violates this rule regardless of subsequent database conversion. | Currency precision, minimum positive step, upper bound and any prospective intentional coercion policy. A numeric-string acceptance exception would need documentation. |
| C · category | FR-15 requires a category selected from the existing list. | API §3.3 illustrates `category_id` with a numeric ID. Compare the resolved reference with independently verified fixture categories. | Identifier spelling, alternate JSON types, coercion and numeric range. Membership is an explicit rule even when representation is not fully specified. |

### Rà soát và kiểm chứng độc lập

Đã so sánh việc chỉ đọc bản ghi đích ở B-015/016 với cách đọc toàn bộ các trường cần đối chiếu ở B-018/020/022. Thời điểm chụp trạng thái phải sau khi tạo xong dữ liệu kiểm thử B và ngay trước khi gửi yêu cầu.

**Quyết định** · Áp dụng kiểm tra mã vắng mặt và đối chiếu đầy đủ cho B-015/016. Ghi riêng ví dụ về dạng biểu diễn, ràng buộc nghiệp vụ và các quy tắc chuẩn hóa chưa xác định.

**Căn cứ kiểm chứng** · Mã nguồn và yêu cầu EShop đã ghim, bản mốc `5dc9492` và minh chứng ca kiểm thử cũng như lượt chạy sau khi sửa.

**Lượt tiếp nối** · Không có.

**Tài liệu liên quan** · `reports/Domain_Partition_Table.md` và `evidence/local/B/Newman_Report.json`

## INT-0011 · Sinh ca bổ sung cho B · API B

Gửi lúc 2026-12-06T11:34:00+07:00 · lưu đầu ra lúc 2026-12-06T11:34:37+07:00. `STUDENT_PROXY (/root)` gửi đến `AI_TESTING_ASSISTANT (/root/ai_testing_assistant)` qua OpenAI Codex collaboration.

**Mục tiêu** · Sinh thêm hai ca tích hợp đọc lịch sử theo chủ đơn trước khi chốt bộ kiểm thử dùng chung.

### Prompt gốc

```text
INT-0011. Continue as AI_TESTING_ASSISTANT. The user selected a separate fixed CI variant while retaining original SUT evidence. The current assignment needs two additional meaningful AI-generated executable B cases, because five of the original 38 B designs are source-only. Review API specification §§4.4 and 4.6, FR-10, FR-11, B-011 and B-004 in cases/B.json, and notes from INT-0010. Draft exactly two normal authenticated owner scenarios with independent SQLite readback plus an actual owner history GET as an integration assertion. One should prove an accepted cancellation remains visible as canceled, the other that refusal from a terminal delivered state leaves the same order visible and unchanged. Explain why this HTTP projection is distinct from B-011/B-004, how to identify the same row, and which response-shape details are unspecified. Use own fixture resources only. No exploit, bypass or vulnerability reproduction. Write the full output to ai-audit/raw/INT-0011.output.md and return the path. Do not edit other files.
```

### Đầu ra gốc

# INT-0011 · Owner history integration cases after cancellation

Use a fresh order owned by the ordinary signed-in fixture customer for each case. Retain the exact SQLite order ID at setup and carry it into the cancellation path and history lookup. Issue both history requests with that same owner's normal session. Attach `X-Student-Id: 23120127` to login, cancellation and both history requests. Capture the mutation response, independent SQLite snapshots and the matching history entries without retaining session credentials.

## B-039 · Accepted cancellation remains visible in the owner's history

**Technique and basis.** State transition and read integration. FR-10 allows cancellation from confirmed. FR-11 requires owner history to show the order and current state. API §§4.4 and 4.6 identify the history and cancellation routes.

**Setup and steps.**

1. Seed a disposable confirmed order for the signed-in customer with a distinct total, for example 217391, and a retained creation timestamp. Independently read its ID, owner, state, total, shipping address and creation time from SQLite.
2. Issue `GET /api/orders/my-orders` and find the fixture by its order ID. Verify it appears as confirmed with the seeded total and order date.
3. Issue the normal `PUT /api/orders/{fixtureId}/cancel` once. Require a successful cancellation outcome.
4. Independently reread the same SQLite row. Require that it remains present with the same ID, owner, total, address and creation time and that its state is canceled.
5. Issue a new `GET /api/orders/my-orders` with the same customer session. Require the identified order to remain in history and report canceled with its original total and order date.

**Distinct assertion.** B-011 now stops at SQLite record retention after a pending cancellation. This case uses an actual customer history request on each side of a confirmed cancellation and can detect stale status or omission in that endpoint even if storage is correct.

## B-040 · Terminal-state refusal preserves the same delivered order in the owner's history

**Technique and basis.** Terminal-state guard and read integration. FR-10 prohibits transitions out of delivered and requires an appropriate error. FR-11 and API §4.4 give the owner history outcome. API §4.6 supplies the cancellation route.

**Setup and steps.**

1. Seed a distinct delivered order owned by the signed-in customer with a recognizable total, for example 217492, and a retained creation timestamp. Independently capture the stored row.
2. Issue `GET /api/orders/my-orders`. Locate the exact fixture ID and capture its delivered state, total and order date.
3. Issue the normal `PUT /api/orders/{fixtureId}/cancel` once. Require an appropriate refusal.
4. Independently reread the exact SQLite row and verify the captured order fields remain unchanged, including the delivered state.
5. Issue a fresh `GET /api/orders/my-orders` with the same session. Require the same fixture ID to appear and its status, total and order date to agree with both the initial history projection and unchanged storage.

**Distinct assertion.** B-004 checks the refusal and persisted state. This case also tests that the failed cancellation leaves the customer-facing HTTP history projection intact.

## Fixture correlation and contract limits

Select the exact order ID captured during fixture creation and confirmed in SQLite. Use the total and order date as secondary comparisons, never match by list position or by total alone. Document the observed client-side mapping from the history response to order ID, current state, total and date. A missing or ambiguous match after a successful setup is a failed history assertion. The contract describes the history fields conceptually but gives no exact JSON names, identifier encoding, envelope, row ordering, timestamp representation, status code or cancellation error schema. Record those details as compatibility evidence. Compare the actual order date semantically where its format is understood. FR-11's UI translation and color rules need separate frontend evidence.

### Rà soát và kiểm chứng độc lập

Đã kiểm tra FR-10/11, API §§4.4/4.6 và mã truy vấn lịch sử theo chủ đơn đã ghim. B-039/B-040 thực sự đọc dữ liệu qua HTTP trước và sau bằng tài khoản chủ đơn trong bộ dữ liệu thử. Các ca B-011/B-004 có phạm vi khác.

**Quyết định** · Ghi nhận hai ca do AI sinh bổ sung. Đối chiếu đúng mã đơn, trạng thái, tổng tiền, ngày đặt và dữ liệu lưu đọc độc lập.

**Căn cứ kiểm chứng** · Mã nguồn và yêu cầu EShop đã ghim, bản mốc `5dc9492` và minh chứng ca kiểm thử cũng như lượt chạy sau khi sửa.

**Lượt tiếp nối** · INT-0012.

**Tài liệu liên quan** · `design/remediation/B-history-ai.json` và `evidence/original-sut/B/Newman_Report.json`

## INT-0012 · Đối chiếu bộ kiểm thử trên Fixed SUT · API A/B/C

Gửi lúc 2026-12-06T11:41:15+07:00 · lưu đầu ra lúc 2026-12-06T11:42:53+07:00. `STUDENT_PROXY (/root)` gửi đến `AI_TESTING_ASSISTANT (/root/ai_testing_assistant)` qua OpenAI Codex collaboration.

**Mục tiêu** · Kiểm tra tính tương đương của các lượt, cách ghi ca quan sát và yêu cầu chỉ một ca hồi quy thất bại.

### Prompt gốc

```text
INT-0012. Follow up to INT-0011 after the final original suite and local variant executions. Inspect evidence/original-sut/full/Test_Manifest.json, the three local reports under output/execution/fixed-*/full, and fixed-sut/series.json. Challenge whether the unchanged suite really supports a passing demonstration while observations remain, and verify the expected single-case A-101 regression versus other response differences. Review the patch scope and whether the source-only access-control and rendering findings should remain separate from the five dynamic defects. Do not propose exploit requests or vulnerability reproduction. Write your full actual output to ai-audit/raw/INT-0012.output.md and return the path. Do not edit other files.
```

### Đầu ra gốc

# INT-0012 · Fixed-variant evidence review

## The four reports use the same full suite

The original manifest and the three variant manifests are byte-identical. Their common suite digest, `321f339da6e31841d72f45daa5388a409755939c726032168b627ecfc981bf21`, also appears in all four reports. The runner computes it from test definitions, the generated collection and runner sources. I compared each report's case IDs, kinds and request counts against the manifest and found no differences. Each report covers 142 designs, with 128 executed cases and 136 Newman requests. Four additional HTTP requests are setup outside that Newman count. The 14 source-only cases each have zero requests. Both B-039 and B-040 ran all three stages in all variants and passed the history and persistence checks.

| Local run | PASS | OBSERVED | FAIL | STATIC | Failed Newman assertions | Compatibility failures |
|---|---:|---:|---:|---:|---:|---:|
| Original pinned SUT | 62 | 33 | 33 | 14 | 30 | 0 |
| Fixed variant · passing | 92 | 36 | 0 | 14 | 0 | 0 |
| Fixed variant · controlled failure | 91 | 36 | 1 | 14 | 1 | 0 |
| Fixed variant · restored | 92 | 36 | 0 | 14 | 0 | 0 |

All four reports show zero blocked cases and no infrastructure errors. The passing and restored versions support a green demonstration of the unchanged full suite against the fixed variant. In those versions, all enforced invariants pass, while 36 cases retain observational classifications because those inputs leave some behavior unspecified. A-009, A-012 and A-013 illustrate the distinction. The original run failed their independent persistence checks. The fixed run returned 400 and left the original profile unchanged, so each case satisfies its invariant and retains its observational label. A literal claim of 128 `PASS` labels would be incorrect. Preserve the 33 original failing cases and five original dynamic defect groups.

## One failed case, two observed response changes

- **A-101 is the only failed case.** The passing and restored versions accepted and stored `0001234567` with HTTP 200. The deliberate second-digit restriction returned 400 and left the baseline phone unchanged. The same case therefore failed its HTTP assertion and independent expected-state check. These are two evidence points for one failed case. FR-04 supplies no second-digit restriction.
- **A-008 also changed response.** The passing version accepted the phone with full-width decimal digits after the leading zero and the controlled-failure version rejected it without altering the profile. Both outcomes satisfy the existing observation's branch-specific invariants, so A-008 remains `OBSERVED`. Among the captured status, media type, field types and message/error values, A-008 and A-101 were the only changes between the passing and controlled-failure reports. Passing and restored matched on all of that response metadata.
- `series.json` matches the recorded SUT revision for each variant. I checked the variant Git tree objects. Passing and restored have the same tree, and passing to controlled failure changes one line in `backend/server.js`. Report the demonstration as **one failed case** and retain A-008's response difference as an observation.

## Patch scope and evidence classification

The three functional patch groups cover profile phone validation, the ordinary owner's guarded and atomic cancellation, and product create validation for name, price and existing category. This corresponds to the five dynamic defect groups: profile phone, owner transition, product name, product price and product category. The profile write allowlist and product JWT/admin guards also address the distinct A-036, C-039 and C-040 source findings. Their acceptance evidence remains review of the patched write and guard paths. The routine authorized suite demonstrates their supported paths.

The rendering patch changes the reviewed profile greeting and admin order address to text rendering, corresponding to A-109 and B-108. The neighboring product-detail review C-106 already described text rendering. The additional admin order-status patch applies role and terminal-state controls to the adjacent admin mutation. The three-route suite does not directly exercise that admin mutation or the UI, so keep those fixes and findings scoped to source review. Neither the local green run nor those patches alone supports a broader claim about security, rendering or all EShop endpoints.

Evidence: `evidence/original-sut/full/Test_Manifest.json`, `evidence/original-sut/full/Newman_Report.json`, the matching reports and manifests in `output/execution/fixed-{passing,failing,restored}/full/`, `fixed-sut/series.json`, and the ordered patches in `fixed-sut/`.

### Rà soát và kiểm chứng độc lập

Đã đối chiếu manifest của bốn lượt chạy thử cục bộ và xác nhận A-101 là ca duy nhất thất bại. Bản hồi quy ban đầu cũng làm thay đổi phản hồi HTTP của A-008.

**Quyết định** · Lưu các lượt thử nghiệm. Thu hẹp hồi quy cố ý vào chữ số ASCII 0 đứng thứ hai và so sánh mã HTTP, nội dung phản hồi và trường schema của cặp lượt hosted cuối. Kết quả cuối chỉ thay đổi ở A-101.

**Căn cứ kiểm chứng** · Mã nguồn và yêu cầu EShop đã ghim, bản mốc `5dc9492` và minh chứng ca kiểm thử cũng như lượt chạy sau khi sửa.

**Lượt tiếp nối** · Không có.

**Tài liệu liên quan** · `reports/CICD_Report.md` và `evidence/fixed-sut-trial-failing/`
