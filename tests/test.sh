#!/bin/bash

# Resolve this script's directory so the test file is found regardless of
# where the harness mounts the tests folder.
TEST_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

mkdir -p /logs/verifier

# report.json is asserted via a relative path, so run from the workspace.
cd /workspace

pytest "$TEST_DIR/test_outputs.py" -v --ctrf /logs/verifier/ctrf.json
PYTEST_EXIT=$?

if [ "$PYTEST_EXIT" -eq 0 ]; then
    echo -n "1.0" > /logs/verifier/reward.txt
else
    echo -n "0.0" > /logs/verifier/reward.txt
fi
