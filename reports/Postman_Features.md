# Postman and Newman features actually used

- Postman collection v2.1 validated with the Postman Collection SDK. The student also imported it into Postman Desktop and sent A-034 from the three-folder collection. [Desktop capture](../evidence/screenshots/postman-console.png)
- Environment and collection variables provide the local host, user/admin/second-customer fixture tokens and B order ID placeholder. The wrapper supplies ephemeral values and distinct order IDs per case. The stored collection has no live tokens.
- The collection pre-request script sets and logs the student header. Per-request assertions check HTTP outcomes and six labeled compatibility schemas.
- The Node runner uses Newman programmatically for the generated collection and the built-in Newman CLI reporter for stdout. It independently prepares and reads the fixture DB, counts case results, redacts secrets, and exports HTML, JSON and a compact event log.
- Requests are generated from case JSON ahead of the run. The Postman Desktop Collection Runner with CSV/JSON iterations, cloud monitors and mock servers were not exercised. The `fixtureOrderId` fallback exists only for a targeted manual example; it cannot reproduce the seeded full run by itself.
- The Postman Console capture shows the collection script logging `X-Student-Id: 23120127` before the loopback PUT. The missing Authorization header yields the expected HTTP 401. [Evidence index](../evidence/screenshots/README.md)

In the final shared suite, the SDK parses 136 request items. B-039/B-040 each include two ordinary owner history GETs around cancellation. Original and Fixed reports share the exact suite manifest. The separate source checkout is a runner input.
