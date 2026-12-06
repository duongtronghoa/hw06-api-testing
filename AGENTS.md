# HW06 workspace

- The three selected APIs are fixed. Use the pinned EShop specification as the oracle and note any implementation discrepancies.
- Main Codex agent acts as Student Proxy. Preserve original assistant outputs and identify reviewers and authors truthfully.
- Send X-Student-Id: 23120127 with every request to the isolated local SUT, including setup and observations.
- Preserve upstream SUT code and use disposable fixtures. Keep credentials, tokens, SQLite and raw output with credentials out of published artifacts.
- Preserve specification assertions even when the SUT fails them. Keep CI demonstrations recognizably scoped.
