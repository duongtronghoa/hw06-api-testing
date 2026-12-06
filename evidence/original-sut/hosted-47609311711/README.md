# Hosted Original SUT execution · 47609311711

The [Original full workflow](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609311711) ran from repository commit `d34e48a5ae3b81d7c324cc619078fac243883434`. GitHub's `newman-full` artifact has ID `15970746846`. [Artifact metadata](artifact.json) identifies its run, workflow commit and archive digest. The four files below were downloaded from the artifact without modifying their contents. The job log was exported separately from the same run.

- [Hosted HTML](Newman_Report.html), [hosted JSON](Newman_Report.json), [wrapper event log](Newman_Console.log), [hosted manifest](Test_Manifest.json).
- [GitHub Actions job log containing Newman output](GitHub_Actions.log), [recorded workflow metadata](../run.json).

## Local and hosted comparison

| Field | Windows local execution | GitHub Actions execution |
|---|---|---|
| Report start, UTC | 2026-12-06 04:37:44.982 | 2026-12-06 04:40:10.864 |
| Report finish, UTC | 2026-12-06 04:37:58.284 | 2026-12-06 04:40:13.273 |
| Node.js | v25.9.0 | v24.22.3 |
| SUT revision | `85af3ba875c88283615e22cb108f13e2fccaf0e9` | Same |
| Test manifest | `321f339da6e31841d72f45daa5388a409755939c726032168b627ecfc981bf21` | Byte-identical file |
| Case statuses | 62 PASS / 33 FAIL / 33 OBSERVED / 14 STATIC / 0 BLOCKED | Same status for each of the 142 case IDs |
| Requests | 136 Newman + 4 setup; all 140 carried the student ID | Same |
| Newman assertions | 142 total, 30 failed | Same |
| Compatibility and infrastructure failures | 0 / 0 | 0 / 0 |

The two runs share the 33 failing case IDs. The case total includes three wrapper persistence failures beyond the 30 failed Newman assertions. The hosted job's execution step began at 04:40:10 UTC, returned failure for the contract cases, and successfully uploaded the artifact at 04:40:14 UTC.

The [Windows local report](../full/Newman_Report.json) and [local native Newman CLI log](../full/Newman_CLI.log) remain in `evidence/original-sut/full/`. Use those files for the local traces in the assignment. Use this directory for the hosted Original workflow evidence.
