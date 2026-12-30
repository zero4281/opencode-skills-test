# Testing Strategy

## Testing Framework

Use Python's built-in unittest framework.

## Test Location

Tests are stored in the tests/ directory.

## Primary Test Suite

python3 -m unittest discover -s tests

## Full Test Suite

python3 -m unittest discover -s tests

## Canonical Workflow Tests

| Test | Workflow and expected result | Coverage |
| --- | --- | --- |
| `test_greet_with_normal_name` | Calls `greet("Josh")` and verifies `"Hello, Josh!"`. | REQ-001 normal-name branch |
| `test_greet_with_empty_name` | Calls `greet("")` and verifies `"Hello, World!"`. | REQ-001 empty-name branch |

## Test Inventory

| Test file | Test count | Tests |
| --- | ---: | --- |
| `tests/test_greeting.py` | 2 | `test_greet_with_normal_name`, `test_greet_with_empty_name` |
| **Total** | **2** | |

## Manual Verification

Execute the greeting function with "Josh" and verify that it returns "Hello, Josh!"

Also verify that an empty name returns "Hello, World!"

## Testing Requirements

REQ-001 normal-name and empty-name coverage gaps are resolved by the two automated tests above.

- Test normal input.
- Test empty input.
- Do not weaken assertions to make tests pass.
- Preserve existing test coverage.

