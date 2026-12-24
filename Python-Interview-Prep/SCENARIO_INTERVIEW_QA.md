# Scenario-Based Python & FastAPI Interview Questions

Use each scenario as a 10–20 minute verbal or whiteboard exercise. Strong answers state assumptions, design, failure behavior, complexity, and trade-offs.

## Python scenarios

### 1. Two functions produce different mutable results
One function appends to a default list parameter and returns reused state. Diagnose and fix.

**Expected points:** default arguments evaluate once, mutable aliasing, use `None` plus a new list, or document intentional shared state. Test instances independently.

### 2. A service processes 1 million records slowly
What do you measure and improve?

**Expected points:** profile before optimizing, I/O vs CPU, batching, streaming, algorithmic complexity, data structures, caching, multiprocessing/async appropriate to the bottleneck. Avoid parallelizing before measuring.

### 3. An async FastAPI endpoint calls `time.sleep`
What happens and how should it be handled?

**Expected points:** `async def` blocks the event loop. Prefer async I/O or an appropriate thread/process executor for blocking work. `def` endpoints are often handled off the event loop. Validate framework/runtime behavior.

### 4. Threads update a shared counter incorrectly
Explain races and choose synchronization.

**Expected points:** lost updates, lock/atomic choices, GIL is not a transaction guarantee, and locking granularity. For long CPU work consider processes or redesign ownership.

### 5. A multiprocessing worker needs an object returned
Discuss process boundaries.

**Expected points:** serialization/pickling, inheritance/fork/spawn differences, IPC overhead, and not expecting shared memory to behave like threads unless mechanisms explicitly provide it.

### 6. A cached function is called with mutable arguments
How should caching behave?

**Expected points:** mutable arguments are often unhashable; keys should derive from immutable relevant state; consider freshness, memory, eviction, stampede, and stale data.

### 7. A decorator loses function metadata
Fix it.

**Expected points:** `functools.wraps`, `__name__`, `__doc__`, annotations/signature behavior, and testing introspection.

### 8. A shallow copy changes nested data unexpectedly
Explain and fix.

**Expected points:** shallow copy duplicates container not nested objects; deep copy is recursive but custom objects/cycles matter; consider immutable structures and explicit copying.

### 9. A custom class should behave as a set key
What methods/contracts are required?

**Expected points:** hashable/equality consistency, stable hash, immutability or cache invalidation, never mutate used fields.

### 10. A service hangs in production
Use debugging steps.

**Expected points:** logs/correlation, thread/task dumps, timeouts, resource limits, lock/leak analysis, recent changes, reproduce in isolation, health checks, and rollback.

### 11. Memory grows continuously
How do you investigate?

**Expected points:** leak vs caches/workload growth; tracemalloc, profiler, object counts, GC, connection pools, descriptors, and long-lived references.

### 12. A function sometimes raises `RuntimeError: dictionary changed size`
Explain and prevent it.

**Expected points:** mutate only after iteration or iterate over a copy/key snapshot; understand iteration and mutation semantics.

### 13. Tests pass individually but fail together
Diagnose.

**Expected points:** shared global state, order dependence, leaked mocks/files/resources, event loop/DB fixtures, cleanup, and isolation.

### 14. CSV import needs to be robust
Design validation.

**Expected points:** encoding, malformed rows, schema validation, type conversion, partial success/rejection report, streaming/batching, idempotency, and atomicity choice.

### 15. A recursive solution hits recursion limits
Choose alternatives.

**Expected points:** iterative, tail-recursion not guaranteed optimized in Python, stack depth, explicit stack/queue, and complexity.

## FastAPI/API scenarios

### 16. API is slow for one external dependency
Where should you put async/timeouts/retries?

**Expected points:** profile end-to-end, async client if supported, bounded timeout, retry only safe operations, backoff/jitter, circuit breaker, bulkhead, and fallback.

### 17. One request returns 500 only when a database row is missing
Design 404/exception behavior.

**Expected points:** typed lookup, `HTTPException(404)`, global exception handlers, no secret internals in response, logs, and tests.

### 18. Pydantic accepts data the endpoint should reject
How do you add validation?

**Expected points:** constraints, custom validators/model validators, response model, 422 behavior, cross-field rules, and not trusting input.

### 19. Different clients need different response fields
How do you avoid exposing internal models?

**Expected points:** DTOs/response models, explicit field selection, no password/internal fields, serialization aliases, and versioning.

### 20. Database session is accidentally shared across requests
Explain risk and fix.

**Expected points:** request-scoped/yield dependency, close/reset session, no mutable shared engine session, and transaction boundaries.

### 21. A write endpoint can run twice after a timeout
Make it safe.

**Expected points:** idempotency key, unique constraint, atomic status/state transition, dedupe, 202/202 vs 200/201 depending semantics.

### 22. N+1 queries appear in a list endpoint
Diagnose and fix.

**Expected points:** SQLAlchemy lazy loading, eager loading/selectin/joined loading, `EXPLAIN`, DTO shape, pagination.

### 23. JWT authentication works but authorization is missing
What changes?

**Expected points:** authN claims/user identity, authZ role/resource policy, server enforcement, scope/tenant checks, fail closed.

### 24. Refresh tokens are stored unsafely
Redesign.

**Expected points:** HTTP-only Secure cookie or appropriate client strategy, CSRF for cookies, rotation, revocation, short access lifetime, signing/encryption/secrets, and threat model.

### 25. CORS blocks a browser frontend
Explain.

**Expected points:** CORS is browser policy, configure exact origins/methods/headers/credentials carefully, not `*` with credentials; verify proxy and preflight.

### 26. Dependency cleanup is not running
Debug.

**Expected points:** `yield` dependency scope/exception handling, ASGI lifespan vs request scope, framework cleanup behavior, database/session closure.

### 27. Upload endpoint is vulnerable to huge files
Design controls.

**Expected points:** limits, streaming, content type/signature, filename handling, virus scanning for applicable systems, object storage, signed URLs, cleanup.

### 28. Background job is lost on restart
Choose durable processing.

**Expected points:** FastAPI `BackgroundTasks` are not durable; use broker-backed queue, at-least/once semantics, dedupe/retries/dead-letter, observable status.

### 29. API must serve 10x traffic
Create a scaling plan.

**Expected points:** load test/baseline, horizontal scaling, statelessness, pools, caching, queues, DB bottleneck, limits, autoscaling, shutdown, and capacity/latency targets.

### 30. Deployment succeeds but `/health` passes while dependencies are down
Improve health/readiness.

**Expected points:** liveness vs readiness, dependency checks with timeout, startup warmup, graceful shutdown, no cascading probes/load amplification.

## SQL/system-design scenarios

### 31. Query is slow
Approach: indexes, explain plan, cardinality, join order, projection, pagination, and caching. Do not blindly add indexes.

### 32. Concurrent transfers may overspend
Use constraints/locking/atomic transaction and discuss isolation/retries.

### 33. Event data must be exported to analytics
Compare transactional, CDC, and batch approaches.

### 34. Design a URL shortener
Cover API, key generation/collision, 301/302, cache, DB partition/sharding triggers, observability, abuse/rate limits.

### 35. Design notifications
Cover channels/templates/preferences, queue, retries, idempotency/dedupe, delivery status, providers, and rate limits.

### 36. Design a rate limiter
Compare fixed window/sliding window/token bucket/leaky bucket, distributed storage, clock limits, and fail-open/fail-closed policy.

### 37. Design file uploads
Cover direct/presigned upload, metadata, scan, virus handling, lifecycle, resume, CDN/object storage, and callback.

### 38. Design an idempotent job scheduler
Cover leases/visibility, retries/backoff/dead-letter, exactly-once limitations, dedupe, and observability.

### 39. Migrating a live database
Cover expand/contract, dual-read/write, backfill, rollback, locks, compatibility, and feature flags.

### 40. Production incident
Use timeline, impact, containment, mitigation, root cause, corrected action, follow-ups, and blameless language.

## Answer quality rubric

Score yourself 0–2 for:
- requirements/assumptions
- correct Python/API behavior
- data model/API contract
- edge/failure cases
- complexity/performance
- security
- testing
- observability
- clear trade-offs

**18–20:** excellent; **15–17:** strong; **12–14:** needs focused practice; below 12: practice foundations and concise structure.

