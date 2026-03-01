# FlowTrack - Rule-Driven Task Workflow System

## 1. Overview

FlowTrack is a minimal, rule-driven task workflow system designed to enforce strict state transitions and prevent invalid system states.

The focus of this project is not feature richness or UI polish, but:

- Correctness
- Clear boundaries
- Controlled evolution
- Safety against invalid state transitions
- Change resilience

The system is intentionally small and structured to remain understandable and correct as it evolves.


## 2. System Architecture

### Stack (As Required)

Backend:
- Python
- Flask (App Factory Pattern)
- SQLAlchemy ORM
- SQLite (Relational Database)

Frontend:
- React
- REST API integration

Testing:
- Pytest
- In-memory SQLite for isolation


### Layered Architecture

The system follows a strict layered design:

Routes -> Domain Logic (Model) -> Database

Responsibilities are clearly separated:

- Routes: HTTP handling and input validation
- Models: Business rules and state enforcement
- Database: Persistence and relational integrity
- Frontend: Purely consumes backend rules

Business logic is intentionally NOT implemented in the frontend.


## 3. Core Domain Model

### Project
- id
- name
- created_at

### Task
- id
- title
- description
- state
- project_id (foreign key)
- created_at
- updated_at

Relational integrity:
- A task must belong to a valid project.
- A project cannot be deleted if tasks exist.


## 4. Strict State Transition Enforcement

The system enforces controlled transitions at the domain model layer.

Allowed transitions:

CREATED -> IN_PROGRESS
CREATED -> CANCELLED
IN_PROGRESS -> COMPLETED
IN_PROGRESS -> CANCELLED
COMPLETED -> (no transitions)
CANCELLED -> (no transitions)

Invalid transitions are rejected with HTTP 400 responses.

Examples:
- CREATED -> COMPLETED is blocked
- COMPLETED -> IN_PROGRESS is blocked

This enforcement occurs inside the Task model, not the HTTP layer, ensuring that:

- Business rules cannot be bypassed
- Any client must respect workflow constraints
- The system remains correct even as the API evolves


## 5. Interface Safety

The system prevents misuse through:

- Required field validation
- Foreign key checks (project existence)
- Controlled state update endpoint
- Rejection of invalid transitions
- Explicit HTTP status codes (400, 404)

The API surface is intentionally small and predictable.


## 6. Verification Strategy

Automated tests are included to protect behavior as the system evolves.

Test coverage includes:

- Valid state transitions
- Invalid state transitions
- Project creation
- Task creation
- Enforcement of transition constraints

Tests run using an in-memory SQLite database to ensure:

- Isolation
- Deterministic behavior
- No external dependencies

If future modifications break state transition rules, the test suite will fail immediately.

This ensures change resilience.


## 7. Observability and Diagnosability

The system provides:

- Clear JSON error responses
- Structured HTTP status codes
- Explicit transition failure messages
- Logging-ready architecture for production extension

Failures are visible and explainable.


## 8. Change Resilience

The architecture supports safe evolution:

- Adding a new state requires updating a single transition map.
- Transition rules are centralized.
- Tests guard against regressions.
- Frontend dynamically renders allowed transitions from backend responses.

This minimizes widespread impact from changes.


## 9. AI Usage and Governance

AI tools were used for:

- Code scaffolding
- Test generation drafts
- Edge case exploration
- Documentation refinement

However:

- All generated code was manually reviewed.
- Business logic was verified through tests.
- AI was not allowed to modify domain rules without corresponding tests.
- AI guidance constraints are documented separately in AI_GUIDELINES.md.

AI was treated as an assistant, not an authority.


## 10. Tradeoffs

- Authentication was intentionally excluded to maintain focus on workflow correctness.
- UI is intentionally minimal to emphasize backend integrity.
- SQLite chosen for simplicity and portability.
- Logging is lightweight for development scope.

The system prioritizes structural clarity over feature count.


## 11. Future Extensions

The system can be extended safely with:

- Role-based permissions
- Task audit history
- Task comments
- Pagination and filtering
- Event-based notifications
- Structured logging

Each extension would be protected by corresponding tests.


## 12. How to Run

Backend:

cd backend
venv\Scripts\activate
python app.py

Run tests:

venv\Scripts\python.exe -m pytest -v

Frontend:

cd frontend
npm install
npm start


## 13. Summary

FlowTrack demonstrates:

- Controlled domain logic
- Strict state enforcement
- Clean architectural boundaries
- Automated verification
- AI-assisted but human-validated development
- Resilience to change

The system is intentionally small, structured, and correctness-focused.