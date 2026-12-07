# Full-suite GitHub Actions evidence

The student's selected approach keeps the lecturer's pinned **Original SUT** for evaluation and uses a **separate Fixed SUT** to demonstrate fixes and CI. Acceptance of this split for the course remains pending. Neither implementation nor evidence in the lecturer's repository was changed.

## Common suite and partitioned evidence

Each entry runs the same 128 executable cases, 136 Newman requests and 142 Newman assertions. Four readiness/login requests carry the same student header. Fourteen STATIC cases remain outside HTTP counts. The case/fixture/runner manifest SHA-256 is `321f339da6e31841d72f45daa5388a409755939c726032168b627ecfc981bf21`; the four archived manifests are identical.

| Hosted run | Workflow commit | Actual reconstructed SUT | PASS / FAIL / OBSERVED / STATIC | Scope and result |
|---|---|---|---|---|
| [Original full](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609311711) | `d34e48a5ae3b81d7c324cc619078fac243883434` | `85af3ba875c88283615e22cb108f13e2fccaf0e9` | 62 / 33 / 33 / 14 | Full, red; direct hosted artifact |
| [Fixed passing](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609314502) | `63fbe1333b76858fafee3b4eb4f6d5a94c934cc2` | `a70ced2220e0df4a1bd9be4fbd6d8015ac6771da` | 92 / 0 / 36 / 14 | Full, green; all applicable business checks passed |
| [Fixed regression](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609624336) | `1e5858b531975b6fc936f681b3f05721aaead264` | `2fe2088fa278de28058cbacf52ef279beee41f47` | 91 / 1 / 36 / 14 | Full, red; A-101 alone failed |
| [Fixed restored](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609759902) | `15ca388c7f0673fc6335881de033646c8f7f2c42` | `9f508d4040c83228ba4659e50e95ca69feb479c7` | 92 / 0 / 36 / 14 | Full, green; restored source tree equals passing |

CI checks 2xx/4xx outcomes, contract-approved database effects, the case manifests and actual per-case execution. For fixed passing and restored, all 128 executable cases satisfy their business assertions, while 36 still report OBSERVED because representation or response policy is unspecified. A-009/A-012/A-013 account for the difference from 33 original observations: they now satisfy the conditional business invariant without resolving representation policy. Six response schema checks remain compatibility comparisons. There were zero blocked cases or compatibility failures. The built-in assertion failures were 30 on original, 0 on passing, 1 on regression and 0 after restore. The three original SQLite-only phone failures make the original case-failure count 33.

## Source versions and controlled regression

The original branch retains the upstream clone. The dedicated [sut-fixed-ci branch](https://github.com/duongtronghoa/hw06-api-testing/tree/sut-fixed-ci) reconstructs the selected source revision from the original plus [the versioned Git patch sequence](../fixed-sut/series.json). The workflow verifies each reconstructed SHA, installs the pinned backend/Newman and uploads artifacts even on contract failure. The [fix ledger](Fixed_SUT_Fixes.md) records the five dynamic bugs and separately groups six source findings.

The final deliberate change is a real validation regression: it adds an extra condition rejecting a second leading ASCII zero. FR-04 has no second-digit restriction. A-101 returned 400 with the earlier phone retained, against the correct expectation that its valid digits persist. It was the sole failed case and sole recorded response-code/body/field-shape difference from the passing run. The full job's execute step failed and the artifact upload succeeded. The restore removed the added restriction and the source diff to the initial fixed passing tree is empty.

A preliminary demonstration also affected the HTTP outcome of A-008 without failing its invariant. Its evidence is archived on GitHub as [trial failing](https://github.com/duongtronghoa/hw06-api-testing/blob/46c74fdef9a0ca5f3bf47243b435edbcddc03244/evidence/fixed-sut-trial-failing/run.json) and [trial restored](https://github.com/duongtronghoa/hw06-api-testing/blob/46c74fdef9a0ca5f3bf47243b435edbcddc03244/evidence/fixed-sut-trial-restored/run.json). The narrower final regression leaves A-008 unchanged. Historical smoke [3/3 pass](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603594223) and [2/3 pass](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603623220) remain in history as earlier demonstrations.

## Artifacts

- **Hosted Original · 47609311711.** Started 04:40:10.864 UTC on Node.js v24.22.3. [Artifact HTML](../evidence/original-sut/hosted-47609311711/Newman_Report.html), [artifact JSON](../evidence/original-sut/hosted-47609311711/Newman_Report.json), [wrapper event log](../evidence/original-sut/hosted-47609311711/Newman_Console.log), [manifest](../evidence/original-sut/hosted-47609311711/Test_Manifest.json), [Actions job log with Newman output](../evidence/original-sut/hosted-47609311711/GitHub_Actions.log).
- **Local Original.** Started 04:37:44.982 UTC on Windows and Node.js v25.9.0. [Local HTML](../evidence/original-sut/full/Newman_Report.html), [local JSON](../evidence/original-sut/full/Newman_Report.json), [local native Newman log](../evidence/original-sut/full/Newman_CLI.log), [local manifest](../evidence/original-sut/full/Test_Manifest.json).
- Fixed passing: [HTML](../evidence/fixed-sut-passing/fixed-passing/full/Newman_Report.html), [JSON](../evidence/fixed-sut-passing/fixed-passing/full/Newman_Report.json), [native Newman log](../evidence/fixed-sut-passing/fixed-passing/full/Newman_CLI.log), [manifest](../evidence/fixed-sut-passing/fixed-passing/full/Test_Manifest.json).
- Fixed regression: [HTML](../evidence/fixed-sut-failing/fixed-failing/full/Newman_Report.html), [JSON](../evidence/fixed-sut-failing/fixed-failing/full/Newman_Report.json), [native Newman log](../evidence/fixed-sut-failing/fixed-failing/full/Newman_CLI.log), [manifest](../evidence/fixed-sut-failing/fixed-failing/full/Test_Manifest.json).
- Fixed restored: [HTML](../evidence/fixed-sut-restored/fixed-restored/full/Newman_Report.html), [JSON](../evidence/fixed-sut-restored/fixed-restored/full/Newman_Report.json), [native Newman log](../evidence/fixed-sut-restored/fixed-restored/full/Newman_CLI.log), [manifest](../evidence/fixed-sut-restored/fixed-restored/full/Test_Manifest.json).

The hosted Original and local Original match on manifest bytes, case statuses, failing IDs, request counts and assertion totals. Timestamps, runtime versions and individual execution records preserve their separate provenance. Final packaging downloaded artifact `15970746846` again and confirmed all four files match the submitted copies byte for byte. [Comparison and artifact metadata](../evidence/original-sut/hosted-47609311711/README.md)

## GitHub Actions screenshots

| Hosted run | Screenshot evidence |
|---|---|
| Fixed passing · 47609314502 | [Run summary at `63fbe13`](../evidence/screenshots/actions-passing.png) · [Full-suite log with zero failures](../evidence/screenshots/actions-passing-log.png) |
| Fixed regression · 47609624336 | [Run summary at `1e5858b`](../evidence/screenshots/actions-failing.png) · [Full-suite log with A-101 as the sole failure](../evidence/screenshots/actions-failing-log.png) |
| Fixed restored · 47609759902 | [Run summary at `15ca388`](../evidence/screenshots/actions-fixed-restored.png) |

The captures were checked against the hosted run IDs, commits, conclusions and archived counts. Course acceptance of the separate Fixed SUT remains pending. [Evidence index](../evidence/screenshots/README.md)
