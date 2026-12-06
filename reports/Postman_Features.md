# Postman and Newman features actually used

- Postman collection v2.1 imported via Postman Collection SDK validation, with documented case IDs, three folders, typed request methods, bodies and fixture variable placeholders. Desktop import remains a student GUI task.
- Environment and collection variables provide the local host, user/admin/second-customer fixture tokens and B order ID placeholder. The wrapper supplies ephemeral values and distinct order IDs per case. The stored collection has no live tokens.
- The collection pre-request script sets and logs the student header. Per-request assertions check HTTP outcomes and six labeled compatibility schemas.
- The Node runner uses Newman programmatically for the generated collection and the built-in Newman CLI reporter for stdout. It independently prepares and reads the fixture DB, counts case results, redacts secrets, and exports HTML, JSON and a compact event log.
- Requests are generated from case JSON ahead of the run. The Postman Desktop Collection Runner with CSV/JSON iterations, cloud monitors and mock servers were not exercised. The `fixtureOrderId` fallback exists only for a targeted manual example; it cannot reproduce the seeded full run by itself.
- Hosted Actions artifacts and the local wrapper evidence use the same case IDs. The student guide uses one safe A request to capture the original Postman Console requirement.

In the final shared suite, the SDK parses 136 request items. B-039/B-040 each include two ordinary owner history GETs around cancellation. Original and Fixed reports share the exact suite manifest. The separate source checkout is a runner input.
