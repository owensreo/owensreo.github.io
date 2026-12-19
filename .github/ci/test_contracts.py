"""Exercise policy failures without executing any workflow jobs."""
from copy import deepcopy
from pathlib import Path
import json
import runpy
from tempfile import TemporaryDirectory
import unittest

check = runpy.run_path(str(Path(__file__).with_name("check-workflows.py")))["check"]


class WorkflowContracts(unittest.TestCase):
    def test_regressions(self):
        events = {"pull_request": {}, "schedule": [{"cron": "0 6 * * 1"}],
                  "push": {"branches": ["main"]}}
        guard = "github.ref == 'refs/heads/main'"
        policy = {"demo.yml": {"events": events, "jobs": {
            "validate": {"max_minutes": 10, "environment": "production", "if": guard}}}}
        source = {"on": events, "permissions": {"contents": "read"}, "jobs": {
            "validate": {"runs-on": "ubuntu-latest", "environment": "production",
                         "timeout-minutes": "10", "if": guard, "steps": [{"run": "true"}]}}}
        with TemporaryDirectory() as tmp:
            file = Path(tmp) / "demo.yml"
            file.write_text(json.dumps(source))
            check(file, policy)
            for case, mutate in {
                "pr": lambda w: w["on"].pop("pull_request"),
                "schedule": lambda w: w["on"].pop("schedule"),
                "branch": lambda w: w["on"]["push"].pop("branches"),
                "job": lambda w: w["jobs"].pop("validate"),
                "guard": lambda w: w["jobs"]["validate"].pop("if"),
                "target": lambda w: w["jobs"]["validate"].update(environment="other"),
                "timeout": lambda w: w["jobs"]["validate"].update({"timeout-minutes": "11"}),
                "missing limit": lambda w: w["jobs"]["validate"].pop("timeout-minutes"),
                "write": lambda w: w["permissions"].update(contents="write"),
                "suppression": lambda w: w["jobs"]["validate"]["steps"][0].update({"continue-on-error": "true"}),
                "unpinned": lambda w: w["jobs"]["validate"].update(steps=[{"uses": "actions/checkout@main"}]),
            }.items():
                with self.subTest(case=case):
                    modified = deepcopy(source)
                    mutate(modified)
                    file.write_text(json.dumps(modified))
                    with self.assertRaises(ValueError):
                        check(file, policy)



    def test_deployment_cancellation(self):
        import yaml
        policy = json.loads(Path(".github/ci/workflow-policy.json").read_text())
        for name in ['refresh-and-deploy.yml']:
            path = Path(".github/workflows") / name
            check(path, policy)
            source = yaml.load(path.read_text(), Loader=yaml.BaseLoader)
            source["concurrency"]["cancel-in-progress"] = "true"
            with TemporaryDirectory() as tmp:
                file = Path(tmp, name)
                file.write_text(json.dumps(source))
                with self.assertRaisesRegex(ValueError, "Active Pages"):
                    check(file, policy)


if __name__ == "__main__":
    unittest.main()
