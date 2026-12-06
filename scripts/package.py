"""Assemble and validate the clearly labeled HW06 submission bundle."""
import argparse
import subprocess
import zipfile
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
]
SCREENSHOTS = [
    "postman-console.png", "actions-passing.png", "actions-failing.png",
    "bug-a-01.png", "bug-b-01.png", "bug-c-01.png", "bug-c-02.png", "bug-c-03.png",
    *[f"issue-{index}.png" for index in range(1, 6)],
]
PNG = bytes.fromhex("89 50 4e 47 0d 0a 1a 0a")


def main():
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--grade", type=int, default=80)
    grade = arg.parse_args().grade
    if not 0 <= grade <= 100:
        arg.error("Grade must be between 0 and 100.")
    status = []
    for file in REQUIRED:
        if not (ROOT / file).is_file():
            raise SystemExit(f"Required file missing: {file}")
    for name in SCREENSHOTS:
        path = ROOT / "evidence/screenshots" / name
        if not path.is_file() or path.read_bytes()[:8] != PNG:
            status.append("Pending GUI evidence: " + path.relative_to(ROOT).as_posix())
    status.extend([
        "The pinned SUT has real business failures. The green and exactly-one-failure examples are scoped smoke workflows.",
        "The workspace contains the supplied brief and no separate course lecture slides.",
        "The student authorized AI substitution; the supplied handout retains its human review and self-drawn wording.",
        "The submission remains subject to the course's grading and evidence rules.",
    ])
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
    manifest = "# NOT_READY_FOR_SUBMISSION\n\n" + "\n".join("- " + item for item in status) + "\n"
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
        if invalid or archive.testzip() or not set(REQUIRED).issubset(names):
            raise SystemExit("Archive validation failed")
        print(destination.relative_to(ROOT), len(names), "verified entries")


if __name__ == "__main__":
    main()
