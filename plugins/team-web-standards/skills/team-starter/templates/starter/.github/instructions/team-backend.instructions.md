---
description: 'Team backend rules for FastAPI services: domain folder layout, single error contract, repository-only database access, and one test per acceptance criterion'
applyTo: 'backend/**/*.py'
---

# Team Backend Rules

FastAPI backend code에 적용하는 팀 규칙입니다.

## Structure

- Place each feature in `backend/app/<domain>/` with `routes.py`, `service.py`, `repository.py`, `schemas.py`.
- Keep HTTP handling in `routes.py`, business rules in `service.py`, database access in `repository.py`.
- Add type hints to every public function.

## Error Contract

- Raise exceptions from `app.errors` only. Do not raise `HTTPException` directly.
- Return every error as `{"error": {"code": "...", "message": "..."}}`.
- Use 404 for missing resources, 409 for duplicates, 422 for invalid input.

### Good Example

```python
from app.errors import ValidationError

if not title.strip():
    raise ValidationError("제목은 1~60자로 입력하세요")
```

### Bad Example

```python
from fastapi import HTTPException

raise HTTPException(status_code=400, detail="bad title")
```

## Data Access

- Write to the database only through `repository.py`.
- Use bound parameters. Do not build SQL with string formatting.

## Testing

- Write one test per acceptance criterion and put the criterion in the test name.
- Do not weaken a test to make it pass. Fix the implementation.

## Validation

- Tests: `cd backend && uv run pytest`
- Conformance: run the `team-check` skill
