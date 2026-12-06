# GitHub Actions and Newman evidence

GitHub Actions uses Node.js 24 on Ubuntu, locks the backend revision and dependencies, starts the isolated database and loopback server, runs Newman, checks SQLite, and uploads the HTML/JSON/event-log artifacts even when the suite exits with code 1. GitHub logs also preserve the built-in Newman CLI output on the remediation run.

| Scope | Source commit | Verified hosted result |
|---|---|---|
| Historical smoke pass | `b319cd851e134d250248f31db7951c6360522067` | [Success · 3 pass / 0 fail](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603594223) |
| Historical controlled smoke failure | `7971090bdae71f5869fa6fc9f5dd7bdf4a7ac527` | [Failure · 2 pass / 1 fail](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603623220) |
| Historical smoke restored | `6389da8b47e3c42050c2e912240a01153946ff63` | [Success · assertion restored](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603712368) |
| Remediation smoke | `4818cdb7d6a6ed778a46b05e08a122871ad43177` | [Success · 3 pass / 0 fail](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47606809971) |
| Remediation full | `4818cdb7d6a6ed778a46b05e08a122871ad43177` | [Failure · 60 pass / 33 fail / 33 observed / 14 static](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47606810007) |

The smoke workflow covers A-002, B-001 and C-001. The controlled demo adds one intentionally wrong status assertion in A-002 and restores it in a subsequent real commit. The full suite preserves all 30 baseline failures, plus three cases whose missing business assertions were restored. The full all-passing requirement remains unmet. A defensible full green run would require a course-approved corrected SUT and a rerun of the same business oracles, or explicit instructor acceptance of alternate evidence. No replacement result is claimed.

[Historical failed smoke artifact](../evidence/ci/failing/Newman_Report.json) · [Remediated hosted report](../evidence/ci/full-remediation/Newman_Report.json) · [Hosted native CLI job log](../evidence/ci/full-remediation/GitHub_Actions.log) · [Manual screenshots](../HUONG_DAN_BO_SUNG_MINH_CHUNG.md)
