import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
EXPECTED = {
    "github-copilot": "microsoft-copilot-sdk",
    "openai": "openai",
}


def main() -> int:
    records = []
    for path in sorted(RESULTS.glob("sdk-run-*.json")):
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            print(f"INVALID: {path.name}: {error}")
            continue
        if record.get("sdk") in EXPECTED:
            records.append((path, record))

    latest = {}
    for path, record in records:
        latest[record["sdk"]] = (path, record)

    missing = set(EXPECTED) - set(latest)
    if missing:
        print("FAIL: missing successful SDK response(s): " + ", ".join(sorted(missing)))
        return 1

    hashes = set()
    for sdk, package in EXPECTED.items():
        path, record = latest[sdk]
        if record.get("package") != package:
            print(f"FAIL: {path.name} package mismatch: {record.get('package')!r}")
            return 1
        if not record.get("model") or not record.get("response", "").strip():
            print(f"FAIL: {path.name} is missing model or non-empty response.")
            return 1
        if not record.get("prompt_sha256"):
            print(f"FAIL: {path.name} is missing prompt_sha256.")
            return 1
        hashes.add(record["prompt_sha256"])
        print(
            f"FOUND: {sdk} | {package}=={record.get('package_version')} | "
            f"model={record['model']} | file={path.name}"
        )

    if len(hashes) != 1:
        print("FAIL: the two SDK runs did not use the same prompt/context hash.")
        return 1

    print("PASS: two distinct SDK packages returned non-empty responses using the same prompt.")
    print("NOTE: this does not prove an AI-generated mistake; review the response text manually.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
