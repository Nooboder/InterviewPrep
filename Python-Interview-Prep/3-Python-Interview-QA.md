# Most Asked Python Interview Questions

## Python basics

**What is the difference between a list and tuple?**  
A list is mutable and commonly used for collections that change. A tuple is immutable and can be used as a dictionary key if its contents are hashable.

**How does Python pass arguments?**  
Python passes references (object references) to objects; behavior depends on mutability. Reassigning a parameter in a function does not rebind the caller's variable, but mutating a mutable object is visible.

**What are `is` and `==`?**  
`is` checks object identity; `==` invokes equality. Do not use `is` for comparing ordinary values except `is None`.

**Why can a small integer/string have the same `is` result sometimes?**  
CPython caches or interns some objects. Never rely on this for value comparison.

**What is a shallow copy vs deep copy?**  
Shallow copy creates a new outer container but reuses nested objects. Deep copy recursively copies nested objects, subject to custom objects and cycles.

**What are `*args` and `**kwargs`?**  
They collect extra positional and keyword arguments. They are useful for flexible APIs but can hide overly broad interfaces.

## Functions and OOP

**What is a closure?**  
A function that retains references from an enclosing scope even after that scope has returned.

**What are decorators?**  
Callables that wrap another callable to extend behavior. Use `functools.wraps` to preserve metadata.

**When should you use `@staticmethod` or `@classmethod`?**  
Use static methods for helpers with no class/instance dependency and class methods for operations that depend on or alter class state.

**What are abstract base classes?**  
Classes that define an interface and can require subclasses to implement selected methods. Protocols can provide structural typing without inheritance.

**What is multiple inheritance?**  
Python supports it with MRO (C3 linearization). Use composition or mixins when inheritance hierarchy becomes unclear.

## Iteration and advanced concepts

**Iterable vs iterator vs generator?**  
An iterable can return iterators. An iterator implements `__iter__` and `__next__`. A generator is a convenient iterator created with `yield` or generator expressions.

**What is the GIL?**  
CPython's GIL allows only one thread to execute Python bytecode at a time. Threads can still help I/O; CPU-bound work often uses processes or native extensions.

**What does `asyncio` solve?**  
Concurrent I/O wait paths in a single event loop. It does not make blocking CPU work faster.

**How would you choose threading, multiprocessing, or asyncio?**  
- async I/O: many network/disk waits without blocking work
- threads: blocking I/O and libraries that release or tolerate the GIL
- processes: CPU-bound Python work and process isolation

**How does Python manage memory?**  
Objects are reference counted, plus cyclic garbage collection handles unreachable reference cycles. Temporary objects and caches can affect observed memory.

## Testing and engineering

- Prefer tests near behavior boundaries, use fixtures, and isolate external systems.
- A unit test should fail for one meaningful reason.
- Logging should include context, not secrets or excessively noisy payloads.
- Virtual environments isolate dependencies.
- Pin application/runtime dependencies appropriately and use lock files for reproducible builds.
- Profile before optimizing; use `cProfile` or appropriate tracing tools.

## Coding and system-design follow-ups

1. Explain complexity, then implementation.
2. Discuss invalid inputs and edge cases.
3. Use a hash map for expected O(n) lookup after stating memory cost.
4. For API design, consider authentication, pagination, idempotency, validation, rate limits, observability, and backward compatibility.
5. For scaling, identify bottleneck, state ownership, caching, queues, and database trade-offs.

