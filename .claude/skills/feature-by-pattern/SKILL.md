---
name: feature-by-pattern
description: Add a small endpoint, field or function by copying an existing pattern in the repo. Use when the ticket's Task type is "Feature by pattern".
---
# Feature by pattern

1. **Find the reference.** The ticket's Context names a reference implementation; if it does not,
   pick the closest existing route or function and state which one in your plan.
2. **Layers, in order:** model change in `domain/models.py` (if needed) → logic in `domain/service.py`
   → route in `api/<resource>.py` → tests. Keep logic out of routes.
3. **Match the reference exactly:** naming, status codes, error handling, `Depends(get_store)`, response models.
4. **Tests:** one API test per acceptance criterion via the `client` fixture, plus a domain unit test
   for any new service function. Include the empty case (no tasks) and one error case.
5. **Route order:** a fixed path such as `/tasks/stats` must be declared *before* `/tasks/{task_id}`
   in the router, or FastAPI will match it as an id.
6. Continue with step 4 (Verify) of `implement-verify-report`.
