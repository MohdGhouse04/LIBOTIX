#!/bin/sh
set -u
cd "$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)" || exit 1

if [ ! -f reference/api/tests/validate_contracts.py ]; then
    echo 'FAIL: contract validation (missing reference/api/tests/validate_contracts.py)'
    echo 'NOT RUN: mock tests'
    exit 1
fi
if python reference/api/tests/validate_contracts.py; then
    echo 'PASS: contract validation'
else
    echo 'FAIL: contract validation'
    echo 'NOT RUN: mock tests'
    exit 1
fi
if [ ! -f reference/api/tests/test_mock.py ]; then
    echo 'FAIL: mock tests (missing reference/api/tests/test_mock.py)'
    exit 1
fi
if python -m pytest -q reference/api/tests/test_mock.py; then
    echo 'PASS: mock tests'
else
    echo 'FAIL: mock tests'
    exit 1
fi
