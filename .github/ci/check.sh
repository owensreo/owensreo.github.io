#!/usr/bin/env bash
set -euo pipefail
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
archive=actionlint_1.7.12_linux_amd64.tar.gz
curl --fail --silent --show-error --location --retry 3 --max-time 60 \
  "https://github.com/rhysd/actionlint/releases/download/v1.7.12/$archive" -o "$work/lint.tgz"
echo "8aca8db96f1b94770f1b0d72b6dddcb1ebb8123cb3712530b08cc387b349a3d8  $work/lint.tgz" | sha256sum -c -
tar -xzf "$work/lint.tgz" -C "$work" actionlint
"$work/actionlint" -shellcheck= -pyflakes= .github/workflows/*.y*ml
python3 -m venv "$work/env"
"$work/env/bin/python" -m pip install --disable-pip-version-check --only-binary=:all: PyYAML==6.0.3
"$work/env/bin/python" .github/ci/check-workflows.py
"$work/env/bin/python" .github/ci/test_contracts.py
