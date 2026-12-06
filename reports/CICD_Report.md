# CI/CD Report

## Execution

GitHub Actions uses Ubuntu, Node.js 24 and the pinned EShop backend. It installs npm lockfiles, launches EShop in a disposable loopback workspace, waits for a populated category list, logs in with both seeds, prepares test fixtures, runs Newman, independently checks persisted state and exports HTML, JSON and console logs. Artifacts upload on both success and failure.

| Scope | Commit | Actual result |
|---|---|---|
| Smoke pass | `b319cd851e134d250248f31db7951c6360522067` | [Success · 3 pass / 0 fail](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603594223) |
| Smoke controlled failure | `7971090bdae71f5869fa6fc9f5dd7bdf4a7ac527` | [Failure · 2 pass / 1 fail](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603623220) |
| Full suite | `b319cd851e134d250248f31db7951c6360522067` | [Failure · 45 pass / 30 fail / 47 observed / 10 static](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603594177) |
| Smoke restored | `6389da8b47e3c42050c2e912240a01153946ff63` | [Success · correct assertions restored](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603712368) |

The smoke workflow runs A-002, B-001 and C-001. On the demonstration commit, A-002 included a deliberate assertion expecting HTTP 418. The real response was 200. The other two cases passed. The subsequent commit removed this assertion. The full workflow still detects the actual contract failures with the genuine assertions in place. The scope of the passing pair is smoke, because the full suite cannot pass against the pinned defective EShop.

See [actual hosted pass evidence](../evidence/ci/passing/Newman_Console.log), [fail evidence](../evidence/ci/failing/Newman_Console.log), and the [full workflow log artifact](../evidence/ci/full/Newman_Console.log). GitHub CLI metadata is preserved beside the reports. Required screenshots are pending. [Manual evidence guide](../HUONG_DAN_BO_SUNG_MINH_CHUNG.md)
