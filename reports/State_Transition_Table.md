# State transition table

Source: pinned FR-04, FR-10, FR-11, FR-15 and API §§2.2, 3.3, 4.6, 6.2. Fixture preparation directly seeds SQLite state. The selected cancellation operation is exercised through HTTP. The tests do not execute separate administrator transitions to reach a state.

| Resource and start | Event or guard | Verified expectation | Case IDs and outcome |
|---|---|---|---|
| Owned order · pending | Ordinary owner cancels | canceled, same identity, total and address | B-001, B-008, B-011, B-012 PASS. B-012 also checks its independent control. |
| Owned order · confirmed | Ordinary owner cancels | canceled, other orders unchanged | B-002, B-009, B-101, B-107 PASS. B-107 uses a different customer's order as the control. |
| Owned order · shipping | Ordinary owner cancels | Reject, remain shipping | B-003 FAIL, state became canceled. FR-10 is explicit about the owner path; §4.6 is broader. |
| Owned order · delivered | Ordinary owner cancels | Reject, remain delivered | B-004/B-010/B-028/B-031/B-102 PASS |
| Owned order · canceled | Ordinary owner repeats cancellation | Reject, remain canceled | B-005/B-029 PASS |
| Owned order · pending or confirmed | First cancel, then repeat | First success, second refusal, both sampled states canceled | B-006/B-007/B-103 PASS |
| Owned eligible order | Missing/invalid credential | Refused, unchanged | B-013/B-032/B-106 PASS, SEC-02 and API §4 |
| Terminal order | Missing credential | Refused, unchanged | B-014 PASS |
| No order exists for supplied ID | Cancel | Reject, existing rows unchanged | B-015/B-016/B-018–B-022/B-033/B-104 PASS. B-018–B-022 and B-033 compare the full seeded order projection. |
| Owned eligible order | Ambiguous ID spelling or request representation | Accept and cancel one order, or reject and preserve state | B-017/B-023–B-027/B-105 OBSERVED, with persistence assertions |
| Owned order · history before/after | Cancel and read exact fixture ID | Confirmed becomes canceled; delivered stays delivered after refusal. Verify date and total as well as DB. | B-039/B-040 PASS on Original and Fixed. |
| Profile · authenticated | Ordinary self-edit | Intended record updated, identity and monitored peers retained | A-032/A-033/A-037/A-104/A-107 PASS |
| Profile · valid stored phone | Accepted representation with invalid populated value | Persisted phone conforms to FR-04 | A-009/A-012/A-013 FAIL; A-014/A-015/A-026 clearing remains observational |
| Product · absent | Valid admin create | One new persisted product | C-034/C-035/C-037/C-101 PASS |
| Product · invalid required input | Create | Reject, no new product | C-003/C-011/C-016–C-020/C-022–C-026 illustrate distinct partitions. C-025 remains an encoding observation. |
| Product · same name already exists | Create | Prior row unchanged. Observe duplicate-name acceptance or refusal. | C-036 OBSERVED |
