"""Create the public audit index and bug report from original artifacts."""
import json
import re
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

AUDIT = Path("ai-audit")
TZ = timezone(timedelta(hours=7))
REVIEWS = {
    "INT-0007": ("Compared SEC-01–07 and FR-04/10/11/12 with the three route registrations, write logic and the UI surfaces. "
                 "The assistant distinguished authenticated success from enforcement.",
                 "Add positive identity binding and safe credential-denial coverage. Keep known gaps source-only.",
                 "INT-0008", "reports/Security_Review.md"),
    "INT-0008": ("Checked all recorded snapshots and the FR-15 input heading. A-009/012/013 persisted malformed populated "
                 "phones. A-014/015/026 do not settle clear/omit semantics. RFC 8259 supports the distinct C-016/017 wire "
                 "types. Six baseline schemas describe compatibility.",
                 "Require business outcomes for A-037, B-030–033 and C-037. Keep both price cases as two manifestations "
                 "of BUG-C-02. Document the numeric-string counterargument.",
                 "INT-0009", "design/remediation/oracles.json"),
    "INT-0009": ("A-106/B-106 returned 403 without changes. A-107/B-107 returned 200 with independently unchanged control "
                 "rows. C-037 returned an integer that matched the new row ID. Reviewed A-036/C-039/C-040 on pinned source.",
                 "Adopt the scoped case wording and out-of-band comparisons. Document that safe runs establish neither "
                 "adversarial ownership enforcement nor known missing guards.",
                 "INT-0010", "evidence/local/full/Newman_Report.json"),
    "INT-0010": ("Compared B-015/016 target-only readback with the earlier B-018/020/022 full projection. Confirmed why the "
                 "snapshot must be taken after all B fixtures are materialized and immediately before request execution.",
                 "Apply verified absence and full projection to B-015/016 as well. Keep lexical examples, input business "
                 "requirements and unresolved normalization distinct.",
                 None, "reports/Domain_Partition_Table.md and evidence/local/B/Newman_Report.json"),
    "INT-0011": ("Checked FR-10/11, API §§4.4/4.6, and the pinned owner-scoped history route. "
                 "B-039/B-040 differ from B-011/B-004 by performing real before/after HTTP reads as the fixture owner.",
                 "Retain both cases as AI-generated additions. Compare the exact order ID, projected status, total "
                 "and order date plus independent persisted state.",
                 "INT-0012", "design/remediation/B-history-ai.json and evidence/original-sut/B/Newman_Report.json"),
    "INT-0012": ("Reconciled the preliminary local four-run manifests and confirmed A-101 was the only failed case. "
                 "The review detected that the first controlled regression also changed A-008's HTTP response.",
                 "Keep preliminary runs. Narrow the deliberate defect to a second ASCII zero and compare all "
                 "recorded response code, body and schema fields in the final hosted pair. A-101 alone differs.",
                 None, "reports/CICD_Report.md and evidence/fixed-sut-trial-failing/"),
}


def get_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def put(path, value):
    path.write_text(value.rstrip() + "\n", encoding="utf-8", newline="\n")


def audit():
    out = [
        "# AI Audit Report", "",
        "I use AI tools for the following tasks. Codex supported testing study, requirements analysis, "
        "case generation and review, test extensions, automation, reporting, assessment and packaging.", "",
        "Student: Dương Trọng Hòa (23120127). Two separate Codex agents participated: the Student Proxy "
        "(/root) and AI Testing Assistant (/root/ai_testing_assistant). This is an attributable AI-assisted workflow. "
        "The precise runtime model identifiers were not exposed. Timestamps below are UTC+07:00; "
        "output times come from the assistant's saved output metadata.", "",
        "Student reported that the course allows full substitution. The local handout contains human-review and "
        "self-drawn wording; authorship is attributed to the Student Proxy AI. The student later prohibited Computer Use. "
        "The execution evidence for the recorded exchanges came from source review, CLI runs and downloaded server "
        "artifacts. On 2026-12-07, the student supplied GUI captures. Codex reviewed the files and verified the "
        "live GitHub attachments. [Screenshot provenance](../evidence/screenshots/README.md)", "",
        "Interactions INT-0001 through INT-0006 and their original reviews are preserved. INT-0007 through INT-0010 "
        "are a separate remediation round. The later review reassesses earlier claims without rewriting the original exchange.", "",
        "INT-0011 and INT-0012 concern the subsequent separate fixed-SUT decision. The same common suite was "
        "frozen after two additional ordinary owner-history cases. Earlier run and interaction evidence remains archived.", "",
        "INT-0005 was sent at 10:29:37 UTC+07:00. The contemporaneous A and B runs started at 10:26:35 and 10:26:58, "
        "preserved by commits a8d30a3 and dd7fab6. The later baseline full artifact at 5dc9492 started at 10:35:09. "
        "These timestamps distinguish execution, later commit time and full-suite execution.", "",
        "The local workspace retains the supplied master prompt and student directions. During final packaging the "
        "student confirmed there was no external AI history to add.", "",
        "## Timeline", "",
        "The timestamps below are in UTC+07:00. Interaction ranges show the first recorded prompt and the final "
        "saved output in each phase. Git commits identify later evidence and packaging work.", "",
        "| Date and time | Work | Evidence |",
        "|---|---|---|",
        "| 06 Dec 2026, 10:20:45–10:33:32 | Contract discussion, case design, execution review and generator design | INT-0001 through INT-0006 |",
        "| 06 Dec 2026, 10:55:17–11:08:20 | Review of business assertions, defensive coverage and additional case proposals | INT-0007 through INT-0010 |",
        "| 06 Dec 2026, 11:34:00–11:42:53 | Suite freeze and diagnosis of the preliminary Fixed SUT regression | INT-0011 and INT-0012 |",
        "| 06 Dec 2026, 12:33:46 | Separation of local and hosted Original artifacts | Git commit `b1d87d1` |",
        "| 07 Dec 2026, 09:15:57 | Student-supplied screenshots verified and indexed | Git commit `fcfc169` |",
        "| 07 Dec 2026 | Final packaging and Vietnamese critique | [Final checklist](../CHECKLIST.md) |", "",
    ]
    index = []
    for path in sorted((AUDIT / "interactions").glob("INT-*.json")):
        record = get_json(path)
        prompt = (AUDIT / record["prompt"]).read_text(encoding="utf-8-sig").rstrip()
        output_path = AUDIT / record["output"]
        output = output_path.read_text(encoding="utf-8-sig").rstrip()
        if "review" not in record:
            review, decision, followup, deliverable = REVIEWS[record["id"]]
            record.update(
                model="OpenAI Codex; exact runtime model not exposed",
                timeLocal=datetime.fromisoformat(record["sentAt"]).astimezone(TZ).isoformat(timespec="seconds"),
                outputSavedLocal=datetime.fromtimestamp(output_path.stat().st_mtime, TZ).isoformat(timespec="seconds"),
                review=review, decision=decision, followup=followup, deliverable=deliverable,
                verification="Pinned EShop source and requirements, baseline bundle at 5dc9492, and remediated case/run evidence.",
            )
            put(path, json.dumps(record, ensure_ascii=False, indent=2))
        index.append(record)
        out += [f"## {record['id']} · {record['phase'].title()} · API {record['api']}", "",
                f"Sent {record['timeLocal']} · output saved {record['outputSavedLocal']}. "
                f"{record['sender']} to {record['receiver']} via {record['tool']}.", "",
                record["purpose"], "", "### Original prompt", "", "\x60\x60\x60text", prompt, "\x60\x60\x60", "",
                "### Original output", "", output, "", "### Independent review and verification", "",
                record["review"], "", record["decision"], "",
                f"Verification: {record['verification']}", "",
                f"Follow-up: {record.get('followup') or 'None'}.", "",
                f"Deliverable: {record['deliverable']}", ""]
    put(AUDIT / "interaction_index.json", json.dumps(index, ensure_ascii=False, indent=2))
    put(AUDIT / "AI_Audit_Report.md", "\n".join(out))


def bugs():
    rows = get_json(Path("design/bugs.json"))
    links = get_json(Path("evidence/github-issues.json"))
    updates = get_json(Path("evidence/github-issue-updates.json"))
    screen_review = Path("evidence/screenshots/review.json")
    attachments = get_json(screen_review)["issueAttachments"] if screen_review.is_file() else {}
    original = Path("evidence/original-sut/full/Newman_Report.json")
    local = original if original.is_file() else Path("evidence/local/full/Newman_Report.json")
    full = get_json(local)
    out = ["# Bug Report", "", "Five business defects were reproduced with ordinary accounts in the disposable "
           "EShop fixture. Each response and before/after trace comes from Newman and the independent local SQLite "
           f"snapshot. This report groups {full['totals']['FAIL']} failed cases by the verified business rules.", "",
           f"Environment: Windows, Node.js {full['node']}, {full['baseUrl']}, EShop commit {full['sutCommit']}.", ""]
    for row in rows:
        key = row["id"]
        proof = attachments.get(key)
        images = "Screenshot pending."
        if proof and proof["caseId"] == row["caseId"] and proof["issueUrl"] == links[key]:
            images = (f"[Newman screenshot](../evidence/screenshots/{proof['bugScreenshot']}) · "
                      f"[Issue page with attachment](../evidence/screenshots/{proof['issueScreenshot']}) · "
                      f"[Live attachment]({proof['attachmentUrl']})")
        req = full["cases"][row["caseId"]]["requests"][0]
        out += [f"## {key} · {row['title']}", "", f"Requirement: {row['ref']}.", "",
                f"Precondition: {row['setup']}", "", f"Procedure: {row['steps']}", "",
                f"Representative request: {req['method']} {req['url']}. Case: {row['caseId']}.", "",
                f"Expected: {row['expected']}", "", f"Actual: {row['actual']}", "",
                f"Severity {row['severity']}. Priority {row['priority']}. "
                f"Case outcomes independently reproduced in per-API and full local runs and the hosted full run.", "",
                "Related cases: " + ", ".join(row["cases"]) + ".", "",
                f"[GitHub Issue]({links[key]}) · [Remediation comment]({updates[key]}) · "
                f"[Newman trace](../evidence/bugs/{key}.json) · "
                f"[Local full run row](../{local.with_suffix('.html').as_posix()}#{row['caseId']}) · " + images, ""]
    out += ["## Reaudit notes", "", "A-009, A-012 and A-013 joined BUG-A-01 after adding the populated-phone "
            "postcondition. A-014, A-015 and A-026 document clearing or omission without assuming exact semantics. "
            "C-016 and C-017 remain grouped under BUG-C-02 because FR-15 applies to the wire input. "
            "A coercion policy could change the numeric-string oracle if the course or API contract documents it.", "",
            "Read-only control discrepancies from the selected source paths are documented in Security Review. "
            "This report and its public Issues contain the dynamically verified business defects.", ""]
    if original.is_file():
        out += ["## Fixed SUT verification, with Original SUT evidence preserved", "",
                "The pinned Original still reproduced all 33 failing business cases. The five existing Issues "
                "remain evidence about that revision. The separately patched SUT was used to verify fixes only. "
                "[Fix ledger](Fixed_SUT_Fixes.md) · [Static Review](Static_Case_Review.md)", "",
                "Representative requests from the local Original execution and complete recorded JSON envelopes are below. Tokens are "
                "redacted. Request paths use the fixture order ID allocated in that run.", ""]
        for row in rows:
            req = full["cases"][row["caseId"]]["requests"][0]
            trace = f"../evidence/original-sut/full/Newman_Report.html#{row['caseId']}"
            out += [f"### {row['id']} · {row['caseId']}", "",
                    f"{req['method']} {req['url']}  ",
                    "X-Student-Id: 23120127 · Authorization: redacted  ",
                    "JSON body: " + (req.get("requestBody") or "(omitted)"), "",
                    f"HTTP {req['code']} · `{json.dumps(req['responseBody'], ensure_ascii=False)}`.", "",
                    f"Fixture: {row['setup']}", "",
                    f"Severity {row['severity']} because this defect compromises " +
                    {"A": "stored contact details", "B": "fulfillment state", "C": "catalog data integrity"}[row["api"]] +
                    f". Priority {row['priority']} because it violates {row['ref']}.", "",
                    f"[Local Original trace]({trace}) · [Hosted Original case](../evidence/original-sut/hosted-47609311711/Newman_Report.html#{row['caseId']}) · "
                    f"[GitHub Issue]({links[row['id']]})", ""]
    out += ["## Source-confirmed defects", "",
            "Six source-confirmed groups are recorded in a separate [defect register](Source_Defect_Register.md). "
            "Three concern selected API paths and three concern adjacent surfaces. Their source evidence and patch "
            "verification are separate from the five HTTP business defects and existing GitHub Issues.", ""]
    put(Path("reports/Bug_Report.md"), "\n".join(out))


def sample():
    output = (AUDIT / "raw/INT-0006.output.md").read_text(encoding="utf-8")
    result = re.search(r"\x60\x60\x60json\s*(.*?)\s*\x60\x60\x60", output, re.S)
    if not result:
        raise SystemExit("Generator demo output has no JSON fence")
    put(Path("agent-skill/examples/product-candidates.json"), result.group(1))


def reaudit():
    baseline = "5dc94921cd0cf1ba3473cf9b24c41a574dd5c1ae"
    name = "evidence/local/full/Newman_Report.json"
    old = json.loads(subprocess.check_output(["git", "show", f"{baseline}:{name}"]))["cases"]
    original_run = Path("evidence/original-sut/full/Newman_Report.json")
    new = get_json(original_run if original_run.is_file() else Path(name))["cases"]
    link = "../evidence/original-sut/full/Newman_Report.html#" if original_run.is_file() else "../evidence/local/full/Newman_Report.html#"
    original = [key for key, case in old.items() if case.get("original")]
    observed = [key for key, case in old.items() if case["status"] == "OBSERVED"]
    if len(original) != 117 or len(observed) != 47 or not set(old).issubset(new):
        raise ValueError("Baseline and remediation case IDs do not reconcile")

    def cell(value):
        return str(value).replace("|", "/").replace("\n", " ")

    def summary(case):
        codes = " / ".join(str(row["code"]) for row in case["requests"])
        return case["status"] + (f" · {codes}" if codes else "")

    def row(cells):
        return "| " + " | ".join(map(cell, cells)) + " |"

    out = [
        "# Case-by-case independent reaudit", "",
        f"Baseline commit: `{baseline}`. The 117 original cases remain attributable to INT-0002–0004. "
        "This second pass compares each original purpose and contract reference with actual HTTP and persistence handling. "
        "The audit verdict labels the case design. The execution status labels the SUT evidence.", "",
        "Contract sources: [pinned API specification](https://github.com/ttbhanh/eshop-sut/blob/85af3ba875c88283615e22cb108f13e2fccaf0e9/api_specification.md) "
        "and [functional/security requirements](https://github.com/ttbhanh/eshop-sut/blob/85af3ba875c88283615e22cb108f13e2fccaf0e9/README.md).", "",
        "## 117 originals", "",
        "| Case | Source requirement | Design verdict before → after | Runtime before → after | Independent review |",
        "|---|---|---|---|---|",
    ]
    for key in original:
        prev, now = old[key], new[key]
        out.append(row([
            f"[{key}]({link}{key})", now["basis"],
            f"{prev['audit']} → {now['audit']}", f"{summary(prev)} → {summary(now)}", now["reason"],
        ]))
    out.extend(["", "## All 47 formerly OBSERVED cases", "",
                "The former OBSERVE branch accepted all status codes and exempted the row from persisted business checks. "
                "The table lists the actual new checks. The exact response and ambiguous input policy remain observational.", "",
                "| Case | Source requirement | Runtime before → after | Remediated assertion evidence |",
                "|---|---|---|---|"])
    for key in observed:
        prev, now = old[key], new[key]
        req = now["requests"][0]
        evidence = "; ".join(req.get("businessChecks", []))
        if req.get("allOrdersUnchanged"):
            evidence += "; all seeded order projections unchanged"
        if now["faults"]:
            evidence += "; " + "; ".join(now["faults"])
        out.append(row([f"[{key}]({link}{key})", now["basis"],
                        f"{summary(prev)} → {summary(now)}", evidence]))
    if original_run.is_file():
        out += ["", "## Additional AI-generated HTTP cases before suite freeze", "",
                "| Case | Requirement | Result on original | Independent review |", "|---|---|---|---|"]
        for key in ("B-039", "B-040"):
            item = new[key]
            out.append(row([f"[{key}]({link}{key})", item["basis"], summary(item), item["reason"]]))
        out += ["", "The B pool now contains 35 AI-generated HTTP cases and five original STATIC reviews. "
                "Two new cases came from INT-0011, followed by independent review and real execution."]
    put(Path("reports/Case_Reaudit.md"), "\n".join(out))


if __name__ == "__main__":
    audit()
    bugs()
    sample()
    reaudit()
