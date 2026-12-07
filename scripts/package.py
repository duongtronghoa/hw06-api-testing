"""Assemble and validate the clearly labeled HW06 submission bundle."""
import argparse
import hashlib
import json
import re
import struct
import subprocess
import zipfile
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "reports/Main_Report.md", "reports/Main_Report.pdf", "reports/CICD_Report.md",
    "reports/Bug_Report.md", "reports/Postman_Features.md", "reports/HW06_Test_Cases.xlsx",
    "postman/HW06.postman_collection.json", "evidence/original-sut/full/Newman_Report.html",
    "evidence/github-issues.json",
    "agent-skill/Generator_Diagram.md", "agent-skill/Pseudocode.md",
    "ai-audit/AI_Audit_Report.md", "ai-audit/AI_Audit_Report.pdf",
    "ai-audit/AI_Critique.md", "ai-audit/AI_Critique.pdf",
    "reports/Case_Reaudit.md",
    "reports/Domain_Partition_Table.md", "reports/State_Transition_Table.md",
    "reports/Security_Review.md", "reports/Response_Schema_Analysis.md",
    "reports/Extension_Causes.md",
    "evidence/original-sut/full/Newman_CLI.log", "evidence/original-sut/full/Test_Manifest.json",
    "evidence/original-sut/run.json", "reports/Fixed_SUT_Fixes.md", "reports/Static_Case_Review.md",
    "reports/Source_Defect_Register.md", "fixed-sut/series.json",
]
SUBMISSION_FILES = {
    ".github/workflows/fixed-full.yml", ".github/workflows/newman-full.yml",
    "git_commit_log.txt", "package.json", "package-lock.json",
    "ai-audit/README.md", "postman/HW06.local.postman_environment.json",
    "evidence/screenshots/README.md", "evidence/screenshots/review.json",
    "scripts/build-collection.mjs", "scripts/loopback.cjs",
    "scripts/materialize-fixed-sut.mjs", "scripts/run-newman.mjs", "scripts/serve-local.mjs",
    "cases/A.json", "cases/B.json", "cases/C.json", "cases/demo.json",
    "fixed-sut/active-stage.txt",
}
SUBMISSION_PATTERNS = (
    "agent-skill/*.md", "agent-skill/examples/*", "agent-skill/scripts/*.py", "evidence/bugs/BUG-*.json",
)
LOCAL_DOCUMENTS = {
    "ai-audit/local/Instructor_AI_Permission.pdf", "ai-audit/local/Instructor_Fixed_SUT_CI_Permission.pdf",
}
EXTERNAL_TRANSCRIPT = "ai-audit/local/External_ChatGPT_Transcript.md"
RUN_FILES = ("Newman_Report.html", "Newman_Report.json", "Newman_CLI.log", "Test_Manifest.json")
FIXED_STAGES = {"passing": ("success", set()), "failing": ("failure", {"A-101"}),
                "restored": ("success", set())}
HOSTED_ORIGINAL = "evidence/original-sut/hosted-47609311711"
SCREENSHOTS = [
    "postman-console.png", "actions-passing.png", "actions-failing.png",
    "actions-passing-log.png", "actions-failing-log.png", "actions-fixed-restored.png",
    "bug-a-01.png", "bug-b-01.png", "bug-c-01.png", "bug-c-02.png", "bug-c-03.png",
    *[f"issue-{index}.png" for index in range(1, 6)],
]
PNG = bytes.fromhex("89 50 4e 47 0d 0a 1a 0a")


def read_json_value(path, expected_type):
    try:
        value = (ROOT / path).read_text(encoding="utf-8-sig")
        data = json.loads(value)
        return data if isinstance(data, expected_type) else expected_type()
    except (OSError, UnicodeError, ValueError):
        return expected_type()


def read_json(path):
    return read_json_value(path, dict)


def artifact(path):
    file = ROOT / path
    if file.is_symlink() or not file.is_file() or file.stat().st_size == 0:
        return False
    if file.suffix == ".json":
        return bool(read_json(path))
    if file.suffix == ".xlsx":
        if not zipfile.is_zipfile(file):
            return False
        with zipfile.ZipFile(file) as archive:
            return "xl/workbook.xml" in archive.namelist() and archive.testzip() is None
    if file.suffix == ".pdf":
        return file.read_bytes().startswith(b"%PDF-")
    return True


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def screenshot(path):
    if path.is_symlink() or not path.is_file():
        return False
    contents = path.read_bytes()
    if not contents.startswith(PNG):
        return False
    pos, header, pixels = len(PNG), False, False
    while pos + 12 <= len(contents):
        size, label = struct.unpack_from(">I4s", contents, pos)
        end = pos + 12 + size
        if end > len(contents) or zlib.crc32(contents[pos + 4:end - 4]) != struct.unpack_from(">I", contents, end - 4)[0]:
            return False
        if not header:
            if label != b"IHDR" or size != 13 or min(struct.unpack_from(">II", contents, pos + 8)) == 0:
                return False
            header = True
        pixels |= label == b"IDAT" and size > 0
        if label == b"IEND":
            return pixels and size == 0 and end == len(contents)
        pos = end
    return False


def verify_fixed_ci(stage, baseline_manifest):
    conclusion, expected_failures = FIXED_STAGES[stage]
    root = f"evidence/fixed-sut-{stage}"
    archive = f"{root}/fixed-{stage}/full"
    run = read_json(f"{root}/run.json")
    report = read_json(f"{archive}/Newman_Report.json")
    manifest = read_json(f"{archive}/Test_Manifest.json")
    steps = [step for job in run.get("jobs", []) for step in job.get("steps", [])]
    suite_result = any(step.get("name", "").startswith("Execute ") and step.get("conclusion") == conclusion for step in steps)
    artifact_uploaded = any(step.get("name", "").startswith("Upload ") and step.get("conclusion") == "success" for step in steps)
    artifacts = all(artifact(f"{archive}/{name}") for name in
                    ("Newman_Report.html", "Newman_Report.json", "Newman_CLI.log", "Test_Manifest.json"))
    cases = report.get("cases", {})
    expected = {row["id"]: row for row in baseline_manifest.get("cases", [])}
    expected_sut = read_json("fixed-sut/series.json").get("stages", {}).get(stage)
    counts = {status: sum(case.get("status") == status for case in cases.values())
              for status in ("PASS", "FAIL", "OBSERVED", "STATIC", "BLOCKED")}
    coverage = set(cases) == set(expected) and bool(cases) and all(
        case.get("kind") == expected[key]["kind"]
        and len(case.get("requests", [])) == expected[key]["requestCount"]
        and case.get("status") == (
            "STATIC" if expected[key]["kind"] == "STATIC" else
            "FAIL" if key in expected_failures else "OBSERVED" if expected[key]["kind"] == "OBSERVE" else "PASS"
        )
        and (expected[key]["kind"] == "STATIC" or case.get("businessStatus") ==
             ("FAIL" if key in expected_failures else "PASS"))
        for key, case in cases.items()
    )
    headers = list(report.get("steps", [])) + [request for case in cases.values() for request in case.get("requests", [])]
    usable = bool(
        run.get("conclusion") == conclusion
        and run.get("headBranch") == "sut-fixed-ci"
        and re.fullmatch(r"[a-f0-9]{40}", run.get("headSha", ""))
        and str(run.get("url", "")).startswith("https://github.com/duongtronghoa/hw06-api-testing/actions/runs/")
        and suite_result
        and artifact_uploaded
        and artifacts
        and manifest == baseline_manifest
        and report.get("suiteSha256") == manifest.get("sha256")
        and report.get("suite") == "full"
        and report.get("sutVariant") == stage
        and bool(expected_sut) and report.get("sutCommit") == expected_sut
        and coverage
        and report.get("totals") == counts
        and report.get("compatibilityFailures") == 0
        and report.get("newman", {}).get("requests", {}).get("total") ==
            sum(row["requestCount"] for row in expected.values())
        and all(row.get("studentId") == "23120127" and str(row.get("url", "")).startswith("http://127.0.0.1:3000/")
                for row in headers)
        and report.get("infrastructure") == []
    )
    return usable, run.get("headSha"), report.get("totals", {})


def verify_hosted_original(local):
    hosted = read_json(f"{HOSTED_ORIGINAL}/Newman_Report.json")
    run = read_json("evidence/original-sut/run.json")
    upload = read_json(f"{HOSTED_ORIGINAL}/artifact.json")
    manifest = ROOT / HOSTED_ORIGINAL / "Test_Manifest.json"
    local_manifest = ROOT / "evidence/original-sut/full/Test_Manifest.json"
    steps = [step for job in run.get("jobs", []) for step in job.get("steps", [])]
    executed = next((step for step in steps if step.get("name") == "Execute full contract suite"), {})
    uploaded = any(step.get("name", "").startswith("Upload ") and step.get("conclusion") == "success" for step in steps)

    def case_outcomes(report):
        return {
            key: (row.get("kind"), row.get("status"), [request.get("code") for request in row.get("requests", [])])
            for key, row in report.get("cases", {}).items()
        }

    matching = all(hosted.get(key) == local.get(key) for key in (
        "sutCommit", "suiteSha256", "totals", "infrastructure", "compatibilityFailures",
    ))
    counts = all(hosted.get("newman", {}).get(key) == local.get("newman", {}).get(key)
                 for key in ("requests", "assertions"))
    return bool(
        all(artifact(f"{HOSTED_ORIGINAL}/{file}") for file in (
            "artifact.json", "Newman_Report.json", "Newman_Report.html", "Newman_Console.log",
            "GitHub_Actions.log", "Test_Manifest.json", "README.md",
        ))
        and upload.get("name") == "newman-full"
        and upload.get("workflow_run", {}).get("id") == 47609311711
        and upload.get("workflow_run", {}).get("head_sha") == run.get("headSha")
        and run.get("conclusion") == executed.get("conclusion") == "failure"
        and uploaded and hosted.get("started", "")[:19] == executed.get("startedAt", "")[:19]
        and hosted.get("started") != local.get("started")
        and local_manifest.is_file() and manifest.read_bytes() == local_manifest.read_bytes()
        and matching and counts and case_outcomes(hosted) == case_outcomes(local)
    )


def evaluate():
    gates = []
    missing = [path for path in REQUIRED if not artifact(path)]
    gates.append(("Submission artifacts", not missing, ", ".join(missing) or "Required files and basic format checks verified"))
    critique = ROOT / "ai-audit/AI_Critique.md"
    critique_words = len(critique.read_text(encoding="utf-8-sig").partition("\n\n")[2].split()) if critique.is_file() else 0
    gates.append(("AI Critique length", 200 <= critique_words <= 300,
                  f"{critique_words} whitespace-delimited words, excluding the title"))
    transcript = ROOT / EXTERNAL_TRANSCRIPT
    appendix = ROOT / "ai-audit/AI_Audit_Report.md"
    external_history = transcript.read_text(encoding="utf-8-sig").strip() if transcript.is_file() else ""
    external_logged = bool(external_history and appendix.is_file() and
                           external_history in appendix.read_text(encoding="utf-8-sig"))
    gates.append(("External ChatGPT history", external_logged,
                  "Student transcript included in the audit" if external_logged else "Awaiting the student's original transcript"))

    local = read_json("evidence/original-sut/full/Newman_Report.json")
    baseline_manifest = read_json("evidence/original-sut/full/Test_Manifest.json")
    prior = read_json("evidence/local/full/Newman_Report.json")
    cases = local.get("cases", {})
    planned = {
        case["id"]: case.get("kind")
        for pool in ("A", "B", "C")
        for case in read_json_value(f"cases/{pool}.json", list)
        if isinstance(case, dict) and isinstance(case.get("id"), str)
    }
    executed = {key for key, case in cases.items() if case.get("kind") != "STATIC"}
    local_ok = (bool(executed) and local.get("suite") == baseline_manifest.get("scope") == "full"
                and bool(baseline_manifest.get("sha256")) and local.get("suiteSha256") == baseline_manifest["sha256"]
                and local.get("sutVariant") == "original" and local.get("sutCommit") ==
                    read_json("fixed-sut/series.json").get("upstreamCommit")
                and local.get("infrastructure") == []
                and all(cases.get(key, {}).get("status") == "FAIL" for key, case in prior.get("cases", {}).items()
                        if case.get("status") == "FAIL")) and (
        {key: case.get("kind") for key, case in cases.items()} == planned
    ) and all(
        cases[key].get("requests") and cases[key].get("status") in {"PASS", "FAIL", "OBSERVED"}
        for key in executed
    )
    reqs = list(local.get("steps", [])) + [row for case in cases.values() for row in case.get("requests", [])]
    headers_ok = local_ok and all(
        row.get("studentId") == "23120127" and str(row.get("url", "")).startswith("http://127.0.0.1:3000/")
        for row in reqs
    )
    gates.append(("Full local Newman execution and student header", headers_ok, f"{len(executed)} planned HTTP cases, {len(reqs)} recorded requests"))
    gates.append(("Hosted Original artifact provenance", headers_ok and verify_hosted_original(local),
                  "Run 47609311711 has separate hosted artifacts, matching manifest and case outcomes"))

    variants = {stage: verify_fixed_ci(stage, baseline_manifest) for stage in FIXED_STAGES}
    distinct = all(info[1] for info in variants.values()) and len({info[1] for info in variants.values()}) == 3
    for stage, (verified, commit, totals) in variants.items():
        gates.append((f"Full fixed-SUT CI {stage}", bool(local_ok and verified and distinct),
                      f"Hosted {commit or 'pending'}; {totals}. OBSERVED remains separately classified"))

    repository = read_json("evidence/github-repo.json")
    issues = read_json("evidence/github-issues.json")
    business_bugs = {row["id"] for row in read_json_value("design/bugs.json", list) if isinstance(row, dict) and "id" in row}
    published = (repository.get("visibility") == "PUBLIC" and repository.get("url") ==
                 "https://github.com/duongtronghoa/hw06-api-testing" and bool(business_bugs) and set(issues) == business_bugs and
                 all(str(url).startswith(repository["url"] + "/issues/") for url in issues.values()))
    gates.append(("Public repository and genuine business issue links", published, "GitHub CLI repository metadata and preserved issue links"))

    review = read_json("ai-audit/local/readiness-review.json")
    review_identity = review.get("reviewedBy") == "Dương Trọng Hòa (23120127)"
    student_screens = review.get("screenshots")
    if not review_identity or not isinstance(student_screens, dict):
        student_screens = {}
    screen_review = read_json("evidence/screenshots/review.json")
    recorded_screens = screen_review.get("screenshots")
    codex_review = (screen_review.get("reviewedBy") == "Codex (Student Proxy)"
                    and screen_review.get("providedBy") == "Dương Trọng Hòa (23120127)"
                    and isinstance(recorded_screens, dict))
    reviewed_hashes = {}
    if codex_review:
        reviewed_hashes = {name: entry.get("sha256") for name, entry in recorded_screens.items()
                           if isinstance(entry, dict)}
    missing_screens = []
    for name in SCREENSHOTS:
        path = ROOT / "evidence/screenshots" / name
        if not screenshot(path) or sha256(path) not in (reviewed_hashes.get(name), student_screens.get(name)):
            missing_screens.append(name)
    gates.append(("GUI evidence", not missing_screens,
                  ", ".join(missing_screens) or f"All {len(SCREENSHOTS)} supplied PNGs match reviewed SHA-256 hashes"))

    course = review.get("course", {})
    if not isinstance(course, dict):
        course = {}
    gates.append(("Issue evidence for source-confirmed findings",
                  review_identity and course.get("sourceOnlyReportingAccepted") is True,
                  "Six groups are documented by source; five HTTP bugs have Issues and attachments"))
    approval = "ai-audit/local/Instructor_Fixed_SUT_CI_Permission.pdf"
    approved = (review_identity and course.get("fixedSutCiApproved") is True and artifact(approval)
                and course.get("fixedSutCiApprovalSha256") == sha256(ROOT / approval))
    gates.append(("Course acceptance of separate fixed-SUT CI", approved,
                  "Student-selected approach; requires course confirmation and the preserved approval source"))
    lecture_note = course.get("lectureReview")
    lecture_ok = (review_identity and lecture_note is not None and isinstance(lecture_note, str)
                  and len(lecture_note.strip()) >= 40)
    gates.append(("Relevant course lectures reviewed", lecture_ok, "Student names the course lecture and notes what was verified"))
    gates.append(("Group API selection is unique", review_identity and course.get("groupSelectionUnique") is True,
                  "Student confirms the comparison with the group selections"))
    exception = artifact("ai-audit/local/Instructor_AI_Permission.pdf")
    review_and_extend_ok = review_identity and (
        (course.get("studentReviewedCases") is True and course.get("studentOwnedExtensions") is True)
        or (exception and course.get("aiReviewAndExtendApproved") is True)
    )
    gates.append(("Human Review and student extensions or course exception", review_and_extend_ok,
                  "The brief requires student review and at least five student additions per API"))
    diagram = ROOT / "agent-skill/Generator_Diagram.md"
    diagram_ok = (review_identity and diagram.is_file() and course.get("diagramHash") == sha256(diagram)
                  and (course.get("diagramAuthor") == "student" and "Student Proxy AI" not in diagram.read_text(encoding="utf-8")
                       or course.get("diagramAuthor") == "course-exception"
                       and exception))
    gates.append(("Self-drawn diagram or documented course exception", diagram_ok,
                  "Current diagram is attributed to the Student Proxy AI; course acceptance requires verification"))
    gates.append(("Student final review", review_identity and review.get("finalReview") is True,
                  "Student verifies the completed bundle and attribution"))
    return gates


def main():
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--grade", type=int, default=76)
    grade = arg.parse_args().grade
    if not 0 <= grade <= 100:
        arg.error("Grade must be between 0 and 100.")
    gates = evaluate()
    ready = all(passed for _, passed, _ in gates)
    status = "READY_FOR_SUBMISSION" if ready else "NOT_READY_FOR_SUBMISSION"
    refs = ["HEAD"]
    for ref in ("refs/remotes/origin/sut-fixed-ci", "refs/heads/sut-fixed-ci"):
        if subprocess.run(["git", "show-ref", "--verify", "--quiet", ref], cwd=ROOT).returncode == 0:
            refs.append(ref)
            break
    log = subprocess.check_output(
        ["git", "log", "--topo-order", "--date=iso-strict", "--pretty=format:%H%x09%ad%x09%an%x09%s", *refs],
        cwd=ROOT,
    )
    (ROOT / "git_commit_log.txt").write_bytes(log + b"\n")
    payload = set(REQUIRED) | SUBMISSION_FILES
    payload.update(file for file in LOCAL_DOCUMENTS if artifact(file))
    payload.update(f"evidence/screenshots/{name}" for name in SCREENSHOTS)
    payload.update(f"evidence/original-sut/{pool}/Newman_Report.html" for pool in "ABC")
    payload.update(f"evidence/original-sut/full/{name}" for name in RUN_FILES)
    payload.update(f"fixed-sut/{patch['file']}" for patch in read_json("fixed-sut/series.json")["patches"])
    for stage in FIXED_STAGES:
        payload.add(f"evidence/fixed-sut-{stage}/run.json")
        payload.update(f"evidence/fixed-sut-{stage}/fixed-{stage}/full/{name}" for name in RUN_FILES)
    for pattern in (*SUBMISSION_PATTERNS, f"{HOSTED_ORIGINAL}/*"):
        payload.update(item.relative_to(ROOT).as_posix() for item in ROOT.glob(pattern))
    output = ROOT / "output"
    output.mkdir(exist_ok=True)
    destination = output / f"23120127_HW06_AI_API_{grade:03}.zip"
    missing = sorted(file for file in payload if not (ROOT / file).is_file() or (ROOT / file).is_symlink())
    if missing:
        raise SystemExit("Missing submission files: " + ", ".join(missing))
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=8) as archive:
        for file in sorted(payload):
            archive.write(ROOT / file, file)
    with zipfile.ZipFile(destination) as archive:
        names = set(archive.namelist())
        invalid = any(Path(name).is_absolute() or ".." in Path(name).parts or "node_modules" in Path(name).parts
                      or name.lower().endswith((".sqlite", ".sqlite-wal", ".env")) for name in names)
        if invalid or archive.testzip() or names != payload:
            raise SystemExit("Archive validation failed")
        print(destination.relative_to(ROOT), len(names), "verified entries", status)
        for gate, passed, proof in gates:
            print(f"{'VERIFIED' if passed else 'PENDING'} - {gate}. {proof}.")


if __name__ == "__main__":
    main()
