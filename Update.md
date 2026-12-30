# Implementation Gap Update

## Summary

- **Target:** Version 1.0.0, as defined in `Requirements.md:3-20`.
- **Implementation baseline:** `greet(name)` in `greeting.py:1-2` returns `"Hi, " + name`.
- **Revision scope:** No revision history is recorded in `Requirements.md`. `Plan.md:3-7` identifies no intermediate or skipped revisions, so this assessment is directly from the available baseline to Version 1.0.0.
- **Status:** REQ-001's normal and empty-name requirements are non-compliant. The `greet(name)` API decision is compliant.
- **Call path:** The only identified Python implementation and `greet` symbol is `greeting.py:1`; no local caller or wrapper was found. Direct invocation is the available path.

## Missing or Incomplete Requirements

### GAP-001 — Normal greeting uses the wrong format

- **Requirement:** `greet("Josh")` must return exactly `"Hello, Josh!"`.
- **Evidence:** `Requirements.md:8-15,18-19` and `Plan.md:11,15,23-24` specify the required format. `greeting.py:1-2` currently returns `"Hi, " + name`, producing `"Hi, Josh"`; the prefix is wrong and the exclamation mark is missing.
- **Action:** Preserve the `greet(name)` signature and change the normal return formatting at `greeting.py:2` to produce `Hello, <name>!`.
- **Dependency:** None.

### GAP-002 — Empty-name greeting is missing

- **Requirement:** `greet("")` must return exactly `"Hello, World!"`.
- **Evidence:** `Requirements.md:20` and `Plan.md:11,16,23-24` specify the empty-name result. `greeting.py:1-2` has no empty-name branch and currently returns `"Hi, "` for an empty string.
- **Action:** In the same function, add an explicit empty-string case before the normal formatting logic while preserving the corrected non-empty behavior.
- **Dependency:** GAP-002 should be implemented together with GAP-001.

## Implemented but Non-Required: Features to Remove

None confirmed. The requirements contain no explicit prohibition or removal authority that would qualify an existing feature for removal. No feature should be removed without such explicit authority.

## Uncertain / Requires Decision

### UNCERTAIN-001 — Input domain outside documented string cases

- **Scope:** `Requirements.md:8-20` does not specify behavior for `None`, numbers, whitespace-only strings, or other non-string values.
- **Observed behavior:** `greeting.py:1-2` has no type annotation or validation and relies on string concatenation.
- **Decision needed:** If scope expands beyond the documented normal string and empty-string cases, decide and document the supported input domain and required behavior before implementation.
- **Disposition:** Do not remove or expand behavior based on this uncertainty. It does not block Version 1.0.0.

## Compliance Table

| Item | Required or assessed behavior | Current evidence | Status |
|---|---|---|---|
| REQ-001 normal case | `greet("Josh") == "Hello, Josh!"` | `Requirements.md:8-15,18-19`; `Plan.md:11,15,23-24`; `greeting.py:1-2` returns `"Hi, Josh"` | Non-compliant — GAP-001 |
| REQ-001 empty case | `greet("") == "Hello, World!"` | `Requirements.md:20`; `Plan.md:11,16,23-24`; `greeting.py:1-2` returns `"Hi, "` | Non-compliant — GAP-002 |
| Public function API | Retain `greet(name)` | `Plan.md:23`; `greeting.py:1` | Compliant |
| Formatting decision | Normal string uses `Hello, <name>!`; empty string uses `Hello, World!` | `Requirements.md:8-20`; `Plan.md:11,15-16,23-24`; `greeting.py:2` uses current `Hi, ` formatting | Non-compliant |
| Removals | Remove only with explicit authority | Requirements provide no prohibition/removal authority | No removals |
| Undocumented inputs | Await an explicit input-domain decision if scope expands | `Requirements.md:8-20` and `greeting.py:1-2` | Uncertain — UNCERTAIN-001 |

## Dependencies and Decisions

1. Retain the existing `greet(name)` API; this decision is already compliant (`Plan.md:23`, `greeting.py:1`).
2. Implement GAP-001 and GAP-002 together in `greeting.py` so normal and empty-string formatting remain coherent.
3. No drift is confirmed: the plan marks the required behavior as outstanding, and the implementation remains incomplete in the corresponding ways.
4. Do not authorize removals or expansion to undocumented input types without explicit requirements authority.

## Immediate Next Steps

1. Edit `greeting.py` to add an explicit empty-string check in `greet(name)` before normal formatting, returning exactly `"Hello, World!"`.
2. In the same implementation change, replace the normal return formatting at `greeting.py:2` so `greet("Josh")` returns exactly `"Hello, Josh!"`.
3. Preserve the `greet(name)` API and do not add input-domain behavior not defined for Version 1.0.0.
