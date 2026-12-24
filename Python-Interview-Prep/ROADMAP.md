# Python/FastAPI Near-Complete Interview Roadmap

Use this plan for **12–16 weeks**. One topic is complete only when you can explain it, implement it, test edge cases, and discuss trade-offs.

## Phase 0: Baseline (Days 1–3)

1. Run Python, pytest, pip/venv, Git, and a supported FastAPI environment.
2. Complete a timed 45-minute coding diagnostic:
   - strings
   - dictionaries
   - two pointers
   - recursion
3. Write down weak areas. Do not skip fundamentals to jump to FastAPI.

## Phase 1: Python core (Weeks 1–2)

### Week 1
- Installation, REPL, operators, formatting, control flow
- `None`, truthiness, equality vs identity
- strings, bytes, encoding, Unicode
- lists, tuples, sets, dictionaries
- slicing, unpacking, comprehensions
- functions, parameters, `*args`, `**kwargs`
- scope and closures
- exceptions and `with`
- modules, imports, and packages

### Week 2
- classes and object model
- inheritance, composition, polymorphism
- encapsulation conventions
- `@dataclass`, `NamedTuple`, `enum`
- ABCs, protocols, duck typing
- static/class/instance methods
- SOLID and clean code
- logging, argparse/configuration
- regular expressions
- file I/O, CSV/JSON

**Exit criteria:** explain mutable/immutable and aliasing, implement OOP from a requirement, and debug scope/exception examples.

## Phase 2: Intermediate Python (Weeks 3–4)

- iterables, iterators, sequences
- generator functions and expressions
- `yield from`
- decorators and `functools.wraps`
- context managers
- copy/deepcopy
- hashability and custom `__eq__`
- map/filter/reduce and higher-order functions
- typing: generics, overload, cast, TypeVar, Protocol
- pytest, fixtures, mocking, parametrization
- packaging and virtual environments
- profiling and complexity

**Exit criteria:** implement a decorator/context manager, type a reusable module, and write tests for success and failure paths.

## Phase 3: Advanced Python (Weeks 5–6)

- references and CPython memory model
- reference counting and cyclic GC
- GIL: CPU vs I/O implications
- threads, locks, queues
- multiprocessing and process pools
- `asyncio`: tasks, gathering, cancellation, timeouts
- async generators and context managers
- blocking work in async applications
- descriptors and properties
- metaclass/datamodel overview
- weak references
- context variables
- optimization and benchmark methodology

**Exit criteria:** choose concurrency tools correctly and explain race conditions, deadlocks, cancellation, backpressure, and memory trade-offs.

## Phase 4: DSA and coding (Weeks 3–8, ongoing)

Practice in batches:

| Pattern | Minimum problems |
|---|---:|
| Arrays/strings/hash maps | 12 |
| Two pointers/sliding window | 10 |
| Binary search | 8 |
| Stack/queue/monotonic stack | 8 |
| Linked list | 8 |
| Recursion/backtracking | 8 |
| Trees/tries | 10 |
| Graphs/BFS/DFS/topological sort | 10 |
| Heap/interval/greedy | 8 |
| Dynamic programming | 12 |

For every problem:
1. restate constraints
2. give brute force
3. give optimized approach
4. state O(time)/O(space)
5. implement
6. test empty, singleton, duplicates, extremes
7. explain a second solution or trade-off

**Exit criteria:** solve medium problems under 30–40 minutes with clear communication.

## Phase 5: SQL and data (Weeks 6–7)

- CRUD, joins, subqueries
- aggregations and HAVING
- CTEs and window functions
- indexes, explain plans
- transactions and isolation
- constraints and normalization
- 1NF–3NF and denormalization
- N+1 and pagination
- locking/deadlocks
- migrations and schema compatibility
- SQLAlchemy Core/ORM
- PostgreSQL basics

**Exit criteria:** optimize a slow query, explain a transaction, and design a normalized schema.

## Phase 6: FastAPI (Weeks 8–10)

### Core
- ASGI, lifecycle, routing
- path/query/header/cookie/body
- Pydantic validation/custom validators
- response models/status codes
- errors and exception handlers
- OpenAPI
- dependencies and `yield`
- sync/async endpoints
- middleware and CORS
- background tasks

### Production
- JWT, password hashing, OAuth concepts
- authentication vs authorization
- RBAC/ABAC
- database sessions and transactions
- migrations
- TestClient/httpx
- dependency overrides
- logging/tracing/metrics
- health/readiness
- rate limiting and request size limits
- secrets and HTTPS
- Docker/non-root/healthcheck
- workers and scaling
- retries, idempotency, circuit breakers
- upload, streaming, WebSockets/SSE

**Exit criteria:** build and test a complete CRUD/auth service with migrations, Docker, observability, and deployment runbook.

## Phase 7: System design (Weeks 11–12)

Practice:
- URL shortener
- rate limiter
- notification service
- file-upload service
- job scheduler
- social feed
- scalable REST API
- chat/realtime service

For every design:
1. clarify requirements and scale
2. API contracts
3. data model
4. components
5. bottlenecks
6. caching/queue/database choices
7. consistency/availability
8. failure/retry/dead-letter behavior
9. security/observability
10. rollout and trade-offs

## Phase 8: Role-specific practice (Weeks 13–16)

### Junior
Python syntax, OOP, basic SQL, CRUD APIs, debugging, testing.

### Mid-level
Production FastAPI, database transactions, concurrency, testing, API design, performance.

### Senior
Architecture, ownership, incident response, scaling, migrations, security, observability, trade-offs.

## Mock interview schedule

| Round | Length | Target |
|---|---:|---|
| Coding | 45–60 min | 2 medium or 1 hard problem |
| Python | 45 min | internals, OOP, concurrency |
| SQL/data | 45 min | joins, windows, transactions, optimization |
| FastAPI/backend | 60 min | API/database/auth/testing |
| System design | 60 min | requirements, architecture, failures |
| Behavioral | 30–45 min | STAR, ownership, disagreement, failure |

