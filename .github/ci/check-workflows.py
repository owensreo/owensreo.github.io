"""Check workflow contracts. Review exceptions in workflow-policy.json alongside the YAML."""
from pathlib import Path
import json
import re
import sys

import yaml


def check(path, policy):
    workflow = yaml.load(path.read_text(), Loader=yaml.BaseLoader)
    expected = policy.get(path.name, {})
    triggers = workflow.get("on", {})
    if not isinstance(triggers, dict) or not triggers:
        raise ValueError(f"{path}: expected an explicit event mapping")
    # Keep event filters and schedules stable, without freezing dispatch form fields.
    events = {k: v for k, v in triggers.items() if k != "workflow_dispatch"}
    if events != expected.get("events", {}) or ("workflow_dispatch" in triggers) != expected.get("manual", False):
        raise ValueError(f"{path}: review event or filter changes")
    jobs = workflow["jobs"]
    if path.name == 'refresh-and-deploy.yml':
        lock = {'group': 'dashboard-pages', 'cancel-in-progress': 'false'}
        if workflow.get('concurrency') != lock:
            raise ValueError('Active Pages deployments must finish')
    required = expected.get("jobs", {})
    if set(required) != set(jobs):
        raise ValueError(f"{path}: review job additions or removals")
    for job_id, job in jobs.items():
        key = f"{path.name}/{job_id}"
        contract = required[job_id]
        if job.get("if") != contract.get("if"):
            raise ValueError(f"{key}: review execution conditions")
        environment = job.get("environment")
        name = environment.get("name") if isinstance(environment, dict) else environment
        if name != contract.get("environment"):
            raise ValueError(f"{key}: review deployment environment")
        if "runs-on" in job:
            timeout = job.get("timeout-minutes", "")
            if not timeout.isdecimal() or not 0 < int(timeout) <= contract["max_minutes"]:
                raise ValueError(f"{key}: timeout outside the reviewed limit")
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
