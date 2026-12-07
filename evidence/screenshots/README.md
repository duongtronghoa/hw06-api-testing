# Evidence screenshots

The student supplied the captures on 2026-12-07. Codex (Student Proxy) checked their contents and renamed 16 PNGs without changing their bytes. The [review manifest](review.json) records the original filenames and SHA-256 values. It also records the five GitHub attachments, downloaded and matched byte for byte with the Newman captures. Student final review is tracked separately.

| Evidence | What the capture shows | Source |
|---|---|---|
| [Postman Console](postman-console.png) | Case A-034, collection pre-request log `X-Student-Id: 23120127`, loopback `PUT /api/users/me` and the expected HTTP 401 | [Collection](../../postman/HW06.postman_collection.json) |
| [Fixed passing summary](actions-passing.png) · [Job log](actions-passing-log.png) | Commit `63fbe13`, Success, 92 PASS / 0 FAIL / 36 OBSERVED / 14 STATIC | [Run 47609314502](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609314502) · [Job](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609314502/job/145955102334) |
| [Fixed failing summary](actions-failing.png) · [Job log](actions-failing-log.png) | Commit `1e5858b`, Failure, 91 PASS / 1 FAIL / 36 OBSERVED / 14 STATIC. A-101 is the sole failure. | [Run 47609624336](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609624336) · [Job](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609624336/job/145956075723) |
| [Fixed restored summary](actions-fixed-restored.png) | Commit `15ca388`, Success after restoring the intended rule | [Run 47609759902](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609759902) |

The Postman draft from 08:53:35 showed an invalid request URL and was kept outside the ZIP. The 08:55:09 capture shows the successful request submission and expected authorization rejection.

| Bug and representative case | Original Newman capture | GitHub page with the attachment |
|---|---|---|
| BUG-A-01 · A-001 | [Phone persisted](bug-a-01.png) | [Capture](issue-1.png) · [Issue #1](https://github.com/duongtronghoa/hw06-api-testing/issues/1) |
| BUG-B-01 · B-003 | [Shipping order canceled](bug-b-01.png) | [Capture](issue-2.png) · [Issue #2](https://github.com/duongtronghoa/hw06-api-testing/issues/2) |
| BUG-C-01 · C-003 | [Overlong name persisted](bug-c-01.png) | [Capture](issue-3.png) · [Issue #3](https://github.com/duongtronghoa/hw06-api-testing/issues/3) |
| BUG-C-02 · C-011 | [Zero price persisted](bug-c-02.png) | [Capture](issue-4.png) · [Issue #4](https://github.com/duongtronghoa/hw06-api-testing/issues/4) |
| BUG-C-03 · C-022 | [Absent category persisted](bug-c-03.png) | [Capture](issue-5.png) · [Issue #5](https://github.com/duongtronghoa/hw06-api-testing/issues/5) |

[Original Newman report](../original-sut/full/Newman_Report.html) · [CI/CD report](../../reports/CICD_Report.md) · [Bug report](../../reports/Bug_Report.md)
