# AI_GUIDELINES.md

## 1. Purpose

This document defines how AI tools were used during development and the constraints applied to ensure system correctness, integrity, and maintainability.

AI was treated as an assistant for acceleration, not as an authority for architectural decisions.

All domain rules and structural decisions were validated manually.


## 2. Scope of AI Usage

AI tools were used for:

- Initial project scaffolding
- Boilerplate route generation
- Drafting test structures
- Edge case brainstorming
- Documentation refinement
- Reviewing potential failure scenarios

AI was NOT used to:

- Define core domain rules without validation
- Modify transition logic without updating tests
- Introduce architectural changes without review
- Automatically refactor critical state logic


## 3. Domain Rule Protection

The task state transition logic is the core invariant of the system.

AI was constrained with the following rules:

- State transition rules must not be bypassed.
- All transitions must go through the Task model.
- No route may directly modify the task state field.
- Any modification to ALLOWED_TRANSITIONS requires corresponding test updates.
- AI-generated changes must preserve test success.

This prevents invalid states from entering the system.


## 4. Test Enforcement Policy

AI-generated code was only accepted if:

- Existing tests passed.
- No transition tests failed.
- Invalid transitions remained blocked.
- HTTP status codes remained consistent.

Tests act as a safety boundary against unintended AI modifications.

No AI-generated change was merged without running the full test suite.


## 5. Architectural Boundaries

AI was instructed to respect layered architecture:

Routes -> Domain Logic -> Database

Constraints:

- Business logic must remain inside the model.
- Routes must not contain workflow rules.
- Frontend must not enforce state rules independently.
- Database constraints must not be removed.

AI was not allowed to flatten architecture for convenience.


## 6. Safety Constraints Applied to AI

The following prompting rules were used:

- Do not bypass model-level validation.
- Do not introduce hidden side effects.
- Do not modify database schema without migration explanation.
- Prefer simple, readable code over clever abstractions.
- Do not introduce unnecessary frameworks.

Generated code was manually reviewed for:

- Overengineering
- Implicit behavior
- Hidden mutation
- Inconsistent naming
- Violation of single responsibility


## 7. Change Management

If a new feature is added (example: new state type):

Required steps:

1. Update ALLOWED_TRANSITIONS map.
2. Update transition tests.
3. Verify existing transitions still pass.
4. Confirm frontend dynamically adapts.

AI suggestions must follow this process.


## 8. Known Risks of AI Usage

Potential risks include:

- Introducing logic duplication
- Relaxing validation unintentionally
- Expanding API surface without safeguards
- Silent changes to transition constraints

Mitigation:

- Manual code review
- Strict test enforcement
- Clear architectural boundaries
- Limited scope of AI authority


## 9. Philosophy

AI accelerates implementation but does not replace:

- Domain reasoning
- Architectural discipline
- Invariant protection
- Test verification
- Engineering judgment

The system integrity always takes priority over speed.


## 10. Summary

AI was used as a productivity tool within strict constraints.

All core workflow invariants are:

- Model-enforced
- Test-protected
- Manually reviewed

The integrity of the task transition system is preserved independently of AI-generated code.