"""Check workflow contracts. Review exceptions in workflow-policy.json alongside the YAML."""
from pathlib import Path
import json
import re
import sys

import yaml


def check(path, policy):
    workflow = yaml.load(path.read_text(), Loader=yaml.BaseLoader)
    expected = policy.get(path.name, {})
    if workflow.get("on", {}).get("push") != expected.get("push") or (
        ("push" in workflow["on"]) != ("push" in expected)
    ):
        raise ValueError(f"{path}: review push filters and update the policy")
    for job_id, job in workflow["jobs"].items():
        key = f"{path.name}/{job_id}"
        if "runs-on" in job and "timeout-minutes" not in job and job_id not in expected.get("legacy_timeouts", []):
            raise ValueError(f"{key}: missing timeout")
        permissions = job.get("permissions", workflow.get("permissions"))
        if not isinstance(permissions, dict):
            raise ValueError(f"{key}: require explicit scoped permissions")
        writes = sorted(k for k, v in permissions.items() if v == "write")
        if writes != expected.get("write", {}).get(job_id, []):
            raise ValueError(f"{key}: review write permissions")
        for step in [job, *job.get("steps", [])]:
            uses = step.get("uses", "")
            if uses and not uses.startswith("./") and not re.fullmatch(r"[^@]+@[0-9a-f]{40}", uses):
                raise ValueError(f"{key}: pin external action to a commit")
            if step.get("continue-on-error", "false") != "false":
                if step.get("name") not in expected.get("advisory", {}).get(job_id, []):
                    raise ValueError(f"{key}: unexpected failure suppression")
            if re.search(r"\|\|\s*(true|:)\s*(?:$|[;#])", step.get("run", ""), re.M):
                raise ValueError(f"{key}: unexpected shell failure suppression")


if __name__ == "__main__":
    rules = json.loads(Path(".github/ci/workflow-policy.json").read_text())
    files = list(Path(".github/workflows").glob("*.y*ml"))
    if set(rules) - {p.name for p in files}:
        sys.exit("Review removed workflow contracts")
    for file in files:
        check(file, rules)
