"""Create the public audit index and bug report from original artifacts."""
import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

AUDIT = Path("ai-audit")
TZ = timezone(timedelta(hours=7))
REVIEWS = [
    ("Verified the rule hierarchy and display examples against API §§2.2, 3.3 and 4.6 and FR-04/10/12/15.",
     "Use state changes and business constraints for verdicts. Exact responses remain observations.", "INT-0002"),
    ("Read all 38 A cases; verified literal boundaries. A-031 and A-033 needed wording and phase-specific readback.",
     "Accept 36 originals and apply 2 corrections; extend separately.", "INT-0005"),
    ("Read all 38 B cases. B-011 claimed a history HTTP check without an HTTP read. B-012 lacked the promised control fixture.",
     "Accept 36 originals and apply 2 corrections. Use the explicit FR-10 rule for B-003.", "INT-0005"),
    ("Read all 41 C cases. Checked literal name lengths. C-021, C-035 and C-036 originally lacked fully supported fixtures or checks.",
     "Accept 38 originals and apply 3 corrections. Use readback to distinguish successful insertion from a response-only anomaly.", "INT-0006"),
    ("Verified both confirmed examples against Newman, persisted snapshots and the actual CI results.",
     "Report two separate smoke demos and the genuine red full run. Keep all original oracles.", None),
    ("Ran the shipped validator on five real candidates. Confirmed one literal 255-character name and two conservative oracle labels.",
     "Preserve the original, extracted JSON and validator output. Keep this skill sample independent of suite totals.", None),
]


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
        "Postman Desktop was opened earlier, before that instruction, and no GUI evidence was captured. All "
        "subsequent recorded evidence was produced from source, CLI execution or downloaded server artifacts.", "",
        "The local archive also contains the supplied master prompt and student directions from this session. "
        "No prior external AI session was available for audit. Original messages and outputs recorded here contain "
        "no reusable credentials. No hidden reasoning was collected.", "",
    ]
    index = []
    for n, path in enumerate(sorted((AUDIT / "interactions").glob("INT-*.json"))):
        record = get_json(path)
        review, decision, followup = REVIEWS[n]
        prompt = (AUDIT / record["prompt"]).read_text(encoding="utf-8-sig").rstrip()
        output_path = AUDIT / record["output"]
        output = output_path.read_text(encoding="utf-8-sig").rstrip()
        record.update(
            model="OpenAI Codex; exact runtime model not exposed",
            timeLocal=datetime.fromisoformat(record["sentAt"]).astimezone(TZ).isoformat(timespec="seconds"),
            outputSavedLocal=datetime.fromtimestamp(output_path.stat().st_mtime, TZ).isoformat(timespec="seconds"),
            review=review,
            decision=decision,
            verification="Pinned API spec and functional requirements; design audit records and actual evidence where applicable.",
            followup=followup,
            deliverable=["Knowledge_Notes.md", "cases/A.json", "cases/B.json", "cases/C.json",
                         "reports/Bug_Report.md and reports/CICD_Report.md", "agent-skill/examples/"][n],
        )
        put(path, json.dumps(record, ensure_ascii=False, indent=2))
        index.append(record)
        out += [f"## {record['id']} · {record['phase'].title()} · API {record['api']}", "",
                f"Sent {record['timeLocal']} · output saved {record['outputSavedLocal']}. "
                f"{record['sender']} to {record['receiver']} via {record['tool']}.", "",
                record["purpose"], "", "### Original prompt", "", "\x60\x60\x60text", prompt, "\x60\x60\x60", "",
                "### Original output", "", output, "", "### Independent review and verification", "",
                review, "", decision, "",
                f"Verification: {record['verification']}", "",
                f"Follow-up: {followup or 'None'}.", "",
                f"Deliverable: {record['deliverable']}", ""]
    put(AUDIT / "interaction_index.json", json.dumps(index, ensure_ascii=False, indent=2))
    put(AUDIT / "AI_Audit_Report.md", "\n".join(out))


def bugs():
    rows = get_json(Path("design/bugs.json"))
    links = get_json(Path("evidence/github-issues.json"))
    out = ["# Bug Report", "", "Five business defects were reproduced with ordinary accounts in the disposable "
           "EShop fixture. Each response and before/after trace comes from Newman and the independent local SQLite "
           "snapshot. This report groups 30 failed cases by the verified business rules.", "",
           "Environment: Windows, Node.js 25.9.0, 127.0.0.1:3000, EShop commit "
           "85af3ba875c88283615e22cb108f13e2fccaf0e9.", ""]
    for row in rows:
        key = row["id"]
        evidence = get_json(Path("evidence/bugs") / (key + ".json"))
        req = evidence["observations"][0]
        out += [f"## {key} · {row['title']}", "", f"Requirement: {row['ref']}.", "",
                f"Precondition: {row['setup']}", "", f"Procedure: {row['steps']}", "",
                f"Representative request: {req['method']} {req['url']}. Case: {row['caseId']}.", "",
                f"Expected: {row['expected']}", "", f"Actual: {row['actual']}", "",
                f"Severity {row['severity']}. Priority {row['priority']}. "
                f"Case outcomes independently reproduced in per-API and full local runs and the hosted full run.", "",
                "Related cases: " + ", ".join(row["cases"]) + ".", "",
                f"[GitHub Issue]({links[key]}) · [Newman trace](../evidence/bugs/{key}.json) · "
                f"[Full run row](../evidence/local/full/Newman_Report.html#{row['caseId']}). "
                "Screenshot pending.", ""]
    put(Path("reports/Bug_Report.md"), "\n".join(out))


def sample():
    output = (AUDIT / "raw/INT-0006.output.md").read_text(encoding="utf-8")
    result = re.search(r"\x60\x60\x60json\s*(.*?)\s*\x60\x60\x60", output, re.S)
    if not result:
        raise SystemExit("Generator demo output has no JSON fence")
    put(Path("agent-skill/examples/product-candidates.json"), result.group(1))


if __name__ == "__main__":
    audit()
    bugs()
    sample()
