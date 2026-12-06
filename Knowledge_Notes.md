# Verified testing notes

## Domain partitions

Use disjoint groups where a common outcome is expected. For FR-04, A-001–A-004 isolate 9/10/11/12 digits with the same leading zero. For FR-15, C-001–C-003 isolate 254/255/256 ASCII characters. Category validity depends on seeded membership (C-021/C-022), so a large ID is not an inferred upper bound. A-009/A-012/A-013 exercise representation variations while checking validity of a populated effective phone. A-014/A-015/A-026 keep clear and omission policy open. [ISTQB CTFL v4.0.1 §4.2](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf)

## State transitions and observation timing

Read the actor, event, state and guard independently. FR-10 overrides ambiguity from the broader cancel description. A successful owned confirmed cancellation should change only status (B-002/B-030); shipping cannot be canceled by the ordinary owner (B-003). After pre-seeding all orders, B-015/B-016 and B-018–B-022 snapshot the relevant full order projection immediately before request and after completion. This tightens preservation evidence without claiming lexical rules. [State transition table](reports/State_Transition_Table.md)

## Authentication, authority and ownership

JWT authentication identifies the caller. FR-12 additionally restricts a management route to admin. FR-04 and FR-10 bind mutations to the intended owner and record. A-106/B-106 verify routine invalid-credential rejection on guarded paths, and A-107/B-107 use two legitimate identities and a passive peer to observe allowed mutation isolation. The known protected-field and create guard discrepancies remain source-only, as do scoped rendering checks. [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## Schema and HTTP outcomes

An API request example does not create a response contract. B-031 is required to refuse and preserve delivered state; error key shape is separate. C-037 requires exactly one inserted product and checks observed ID equality separately. C-016/C-017 record raw JSON input types even when SQLite stores numbers. Treat normalization rules as conventions only when stated. [RFC 8259 §3](https://www.rfc-editor.org/rfc/rfc8259#section-3)

## Postman orchestration

The v2.1 collection describes and labels requests. Scripts add the required header and check HTTP outcomes. The wrapper supplies valid local tokens, individually seeded order IDs, persistence verification and safe event exports. Newman provides built-in native CLI output. Count cases, requests, static reviews and HTTP assertions independently. [Newman documentation](https://learning.postman.com/docs/reference/newman-cli/command-line-integration-with-newman/)
