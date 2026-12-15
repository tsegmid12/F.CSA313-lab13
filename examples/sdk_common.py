import hashlib
import json
import os
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROMPT_PATH = ROOT / "prompts" / "sdk_comparison.md"
RESULTS_PATH = ROOT / "results"
CONTEXT_FILES = (
    "calc.py",
    "tests_hypothesis/test_properties.py",
    "tests_ai1/test_boundary_contracts.py",
    "tests_ai2/test_spec_and_missing_branches.py",
)


def require_environment_variable(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        raise SystemExit(f"Set the required environment variable {name} before running.")
    return value


def build_prompt() -> str:
    sections = [PROMPT_PATH.read_text(encoding="utf-8").strip()]
    for relative_path in CONTEXT_FILES:
        source = (ROOT / relative_path).read_text(encoding="utf-8")
        sections.append(f"## `{relative_path}`\n\n```text\n{source.rstrip()}\n```")
    return "\n\n".join(sections)


def save_response(
    *,
    sdk: str,
    package: str,
    model: str,
    prompt: str,
    response: str,
) -> Path:
    if not response.strip():
        raise RuntimeError("The SDK returned an empty text response; no result was saved.")

    timestamp = datetime.now(timezone.utc)
    record = {
        "timestamp_utc": timestamp.isoformat(timespec="seconds"),
        "sdk": sdk,
        "package": package,
        "package_version": version(package),
        "model": model,
        "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
        "prompt": prompt,
        "response": response,
    }

    RESULTS_PATH.mkdir(parents=True, exist_ok=True)
    filename = f"sdk-run-{sdk}-{timestamp.strftime('%Y%m%dT%H%M%S%fZ')}.json"
    output_path = RESULTS_PATH / filename
    with output_path.open("x", encoding="utf-8") as output_file:
        json.dump(record, output_file, ensure_ascii=False, indent=2)
        output_file.write("\n")
    print(f"Saved successful response record to {output_path.relative_to(ROOT)}")
    return output_path
