"""Extract test-design evidence from EShop-style Markdown and lint generated cases."""
import argparse
import json
import re
from pathlib import Path


def text_file(path):
    return Path(path).read_text(encoding="utf-8-sig")


def level_three_sections(text):
    return [section for section in re.split(r"(?m)(?=^### )", text) if section.startswith("### ")]


def extract(args):
    route = args.method.upper() + " " + args.endpoint
    spec = [section for section in level_three_sections(text_file(args.spec))
            if re.search(r"(?<!\w)" + re.escape(route) + r"\x60", section)]
    if len(spec) != 1:
        raise SystemExit(f"Expected one section for {route}, found {len(spec)}")
    sections = level_three_sections(text_file(args.requirements))
    reqs = []
    for ref in args.refs:
        selected = [section for section in sections if section.startswith(f"### {ref}:")]
        if len(selected) != 1:
            raise SystemExit(f"Expected one requirement for {ref}, found {len(selected)}")
        reqs.append(selected[0].split("\n## ", 1)[0].strip())
    return "\n\n".join([f"# Evidence packet for {route}", spec[0].split("\n## ", 1)[0].strip(), *reqs])


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def validate(args):
    cases = json.loads(text_file(args.cases))
    if not isinstance(cases, list) or not cases:
        raise SystemExit("Expected a nonempty JSON array")
    ids, signatures = set(), set()
    required = {"id", "technique", "scenario", "input", "outcome", "evidence", "oracle", "source"}
    for n, case in enumerate(cases, 1):
        if not isinstance(case, dict) or not required <= case.keys():
            raise SystemExit(f"Row {n} has missing fields")
        for key in required - {"input"}:
            if not isinstance(case[key], str) or not case[key].strip():
                raise SystemExit(f"Row {n} has empty or invalid {key}")
        if case["oracle"] not in {"contract", "observation", "source-review"}:
            raise SystemExit(f"Row {n} has unknown oracle")
        signature = canonical({key: case[key] for key in ("technique", "scenario", "input", "outcome", "oracle")})
        if case["id"] in ids or signature in signatures:
            raise SystemExit(f"Duplicate ID or exact scenario in row {n}")
        ids.add(case["id"])
        signatures.add(signature)
    return json.dumps({"rows": len(cases), "uniqueIds": len(ids), "result": "validated"}, indent=2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="command", required=True)
    router = modes.add_parser("extract")
    for param in ("spec", "requirements", "method", "endpoint", "refs"):
        router.add_argument(param, **({"nargs": "+"} if param == "refs" else {}))
    router.add_argument("--out")
    check = modes.add_parser("validate")
    check.add_argument("cases")
    check.add_argument("--out")
    args = parser.parse_args()
    result = extract(args) if args.command == "extract" else validate(args)
    if args.out:
        Path(args.out).write_text(result + "\n", encoding="utf-8")
    else:
        print(result)


if __name__ == "__main__":
    main()
