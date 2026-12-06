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
    "README.md", "FINAL_STATUS.md", "HUONG_DAN_BO_SUNG_MINH_CHUNG.md",
    "reports/Main_Report.md", "reports/Main_Report.pdf", "reports/CICD_Report.md",
    "reports/Bug_Report.md", "reports/Postman_Features.md", "reports/HW06_Test_Cases.xlsx",
    "postman/HW06.postman_collection.json", "evidence/local/full/Newman_Report.html",
    "evidence/github-issues.json", "evidence/ci/passing/run.json", "evidence/ci/failing/run.json",
    "agent-skill/Generator_Diagram.md", "agent-skill/Pseudocode.md",
    "ai-audit/AI_Audit_Report.md", "ai-audit/AI_Audit_Report.pdf",
    "ai-audit/AI_Critique.md", "ai-audit/AI_Critique.pdf",
    "REMEDIATION_REPORT.md", "reports/Case_Reaudit.md",
    "reports/Domain_Partition_Table.md", "reports/State_Transition_Table.md",
    "reports/Security_Review.md", "reports/Response_Schema_Analysis.md",
    "reports/Extension_Causes.md",
    "evidence/local/full/Newman_CLI.log",
]
SCREENSHOTS = [
    "postman-console.png", "actions-passing.png", "actions-failing.png",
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


def ci_evidence(folder, conclusion):
    run = read_json(f"evidence/ci/{folder}/run.json")
    report = read_json(f"evidence/ci/{folder}/Newman_Report.json")
    steps = [step for job in run.get("jobs", []) for step in job.get("steps", [])]
    suite_result = any(step.get("name", "").startswith("Execute ") and step.get("conclusion") == conclusion for step in steps)
    artifact_uploaded = any(step.get("name", "").startswith("Upload ") and step.get("conclusion") == "success" for step in steps)
    usable = (
        run.get("conclusion") == conclusion
        and re.fullmatch(r"[a-f0-9]{40}", run.get("headSha", ""))
        and str(run.get("url", "")).startswith("https://github.com/duongtronghoa/hw06-api-testing/actions/runs/")
        and suite_result
        and artifact_uploaded
        and report
        and report.get("infrastructure") == []
    )
    return report if usable else {}


def evaluate():
    gates = []
    missing = [path for path in REQUIRED if not artifact(path)]
    gates.append(("Submission artifacts", not missing, ", ".join(missing) or "Required files and basic format checks verified"))

    local = read_json("evidence/local/full/Newman_Report.json")
    cases = local.get("cases", {})
    planned = {
        case["id"]: case.get("kind")
        for pool in ("A", "B", "C")
        for case in read_json_value(f"cases/{pool}.json", list)
        if isinstance(case, dict) and isinstance(case.get("id"), str)
    }
    executed = {key for key, case in cases.items() if case.get("kind") != "STATIC"}
    local_ok = bool(executed) and local.get("suite") == "full" and local.get("infrastructure") == [] and (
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

    full = ci_evidence("full-remediation", "success")
    full_cases = full.get("cases", {})
    full_http = {key for key, case in full_cases.items() if case.get("kind") != "STATIC"}
    full_ok = local_ok and executed == full_http and full.get("suite") == "full" and full.get("sutCommit") == local.get("sutCommit") and all(
        full_cases[key].get("status") == "PASS" and full_cases[key].get("requests") for key in full_http
    )
    gates.append(("Full-scope all-passing GitHub Actions run", full_ok,
                  "Full-scope success verified" if full_ok else "Full-scope passing proof is absent; scoped smoke runs cannot satisfy this gate"))
    single = ci_evidence("failing", "failure")
    single_cases = single.get("cases", {})
    one_fail = (sum(row.get("status") == "FAIL" for row in single_cases.values()) == 1
                and all(row.get("status") in {"FAIL", "PASS"} and row.get("requests") for row in single_cases.values()))
    gates.append(("GitHub Actions run with exactly one failed case", one_fail, "Historical controlled CI evidence and case counts"))

    repository = read_json("evidence/github-repo.json")
    issues = read_json("evidence/github-issues.json")
    business_bugs = {row["id"] for row in read_json_value("design/bugs.json", list) if isinstance(row, dict) and "id" in row}
    published = (repository.get("visibility") == "PUBLIC" and repository.get("url") ==
                 "https://github.com/duongtronghoa/hw06-api-testing" and bool(business_bugs) and set(issues) == business_bugs and
                 all(str(url).startswith(repository["url"] + "/issues/") for url in issues.values()))
    gates.append(("Public repository and genuine business issue links", published, "GitHub CLI repository metadata and preserved issue links"))

    review = read_json("ai-audit/local/readiness-review.json")
    verified_screens = review.get("screenshots", {})
    if not isinstance(verified_screens, dict):
        verified_screens = {}
    missing_screens = []
    review_identity = review.get("reviewedBy") == "Dương Trọng Hòa (23120127)"
    for name in SCREENSHOTS:
        path = ROOT / "evidence/screenshots" / name
        if not screenshot(path) or not review_identity or verified_screens.get(name) != sha256(path):
            missing_screens.append(name)
    gates.append(("Mandatory GUI evidence", not missing_screens, ", ".join(missing_screens) or "All 13 images reviewed and matched by SHA-256"))

    course = review.get("course", {})
    if not isinstance(course, dict):
        course = {}
    lecture_note = course.get("lectureReview")
    lecture_ok = (review_identity and lecture_note is not None and isinstance(lecture_note, str)
                  and len(lecture_note.strip()) >= 40)
    gates.append(("Relevant course lectures reviewed", lecture_ok, "Student names the course lecture and notes what was verified"))
    gates.append(("Group API selection is unique", review_identity and course.get("groupSelectionUnique") is True,
                  "Student confirms the comparison with the group selections"))
    diagram = ROOT / "agent-skill/Generator_Diagram.md"
    diagram_ok = (review_identity and diagram.is_file() and course.get("diagramHash") == sha256(diagram)
                  and (course.get("diagramAuthor") == "student" and "Student Proxy AI" not in diagram.read_text(encoding="utf-8")
                       or course.get("diagramAuthor") == "course-exception"
                       and artifact("ai-audit/local/Instructor_AI_Permission.pdf")))
    gates.append(("Self-drawn diagram or documented course exception", diagram_ok,
                  "Current diagram is attributed to the Student Proxy AI; course acceptance requires verification"))
    gates.append(("Student final review", review_identity and review.get("finalReview") is True,
                  "Student verifies the completed bundle and attribution"))
    return gates


def main():
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--grade", type=int, default=78)
    grade = arg.parse_args().grade
    if not 0 <= grade <= 100:
        arg.error("Grade must be between 0 and 100.")
    gates = evaluate()
    ready = all(passed for _, passed, _ in gates)
    status = "READY_FOR_SUBMISSION" if ready else "NOT_READY_FOR_SUBMISSION"
    log = subprocess.check_output(
        ["git", "log", "--date=iso-strict", "--pretty=format:%H%x09%ad%x09%an%x09%s"],
        cwd=ROOT,
    )
    (ROOT / "git_commit_log.txt").write_bytes(log + b"\n")
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode("utf-8").split("\0")
    payload = set(filter(None, tracked)) | set(REQUIRED) | {"git_commit_log.txt"}
    for directory in ("ai-audit/local", "evidence/screenshots"):
        root = ROOT / directory
        payload.update(item.relative_to(ROOT).as_posix() for item in root.glob("*")
                       if item.is_file() and not item.is_symlink())
    output = ROOT / "output"
    output.mkdir(exist_ok=True)
    destination = output / f"23120127_HW06_AI_API_{grade:03}.zip"
    manifest = "# " + status + "\n\n" + "\n".join(
        f"- {'VERIFIED' if passed else 'PENDING'} — {gate}. {proof}." for gate, passed, proof in gates
    ) + "\n"
    (output / "SUBMISSION_STATUS.md").write_text(manifest, encoding="utf-8", newline="\n")
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=8) as archive:
        archive.writestr("SUBMISSION_STATUS.md", manifest)
        for file in sorted(payload):
            path = ROOT / file
            if path.is_file() and not path.is_symlink():
                archive.write(path, file)
    with zipfile.ZipFile(destination) as archive:
        names = set(archive.namelist())
        invalid = any(Path(name).is_absolute() or ".." in Path(name).parts or "node_modules" in Path(name).parts
                      or name.lower().endswith((".sqlite", ".sqlite-wal", ".env")) for name in names)
        if invalid or archive.testzip() or (ready and not set(REQUIRED).issubset(names)):
            raise SystemExit("Archive validation failed")
        print(destination.relative_to(ROOT), len(names), "verified entries", status)


if __name__ == "__main__":
    main()
