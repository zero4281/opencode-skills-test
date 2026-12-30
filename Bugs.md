# Bug Tracker

## Current Bug Reports

### greet(name) omits trailing exclamation mark for non-empty names

- **Expected behavior:** `greet("Josh")` returns exactly `"Hello, Josh!"`, following the `Hello, {name}!` format.
- **Actual behavior:** `greet("Josh")` returns `"Hello, Josh"` without the trailing exclamation mark.
- **Reproduction status:** Reproduced.
- **Environment:** Linux; Python 3.14.4; project built-in `unittest`.
- **Steps to reproduce:**
  1. From the project root, run `PYTHONDONTWRITEBYTECODE=1 python3 -c 'from greeting import greet; print(repr(greet("Josh"))); print(repr(greet("")))'`.
  2. Observe `'Hello, Josh'`.
  3. Observe that `'Hello, World!'` remains correct for the empty name.
- **Automated evidence:** `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests` ran 2 tests with 1 failure: `AssertionError: 'Hello, Josh' != 'Hello, Josh!'`.
- **Suspected cause (hypothesis):** The normal-name return at `greeting.py:4` omits the required trailing `!`.
- **Severity:** Major. The sole documented functional behavior is incorrect for every non-empty input.
- **Priority rationale:** High or normal based on project release policy; directly user-visible, but narrow, deterministic, and has no data-loss or security impact.
- **Modules:** `greeting.py`, with existing verification in `tests/test_greeting.py`.
- **Dependencies:** None identified.
- **Requirements:** `REQ-001`.
- **Regression follow-up:** Coverage already exists and reproduces the defect. Preserve `test_greet_with_normal_name` and `test_greet_with_empty_name`; no test modification is required for logging this bug.
- **Resolution:** Updated `greeting.py` to append `!` to the non-empty-name greeting.
- **Verification:** Manual check returned `'Hello, Josh!'` and `'Hello, World!'`; the primary suite exited 0 (`Ran 2 tests`, `OK`) on Python 3.14.4.
- **Status:** Resolved — Verified
