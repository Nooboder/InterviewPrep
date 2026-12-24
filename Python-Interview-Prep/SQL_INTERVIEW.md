# SQL and Data Interview Guide

## Core concepts

- SELECT, WHERE, GROUP BY, HAVING
- INNER/LEFT/RIGHT/FULL joins
- UNION and UNION ALL
- EXISTS vs IN
- CTEs and recursive CTEs
- window functions
- constraints and referential integrity
- normalization and denormalization
- transactions and isolation levels
- ACID
- indexes and query plans

## Window functions

Common patterns:

```sql
-- rank per partition
SELECT *,
       ROW_NUMBER() OVER (PARTITION BY department_id ORDER BY salary DESC) AS rn
FROM employee;

-- running total
SELECT sale_date,
       amount,
       SUM(amount) OVER (ORDER BY sale_date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running
FROM sale;
```

Discuss `ROW_NUMBER`, `RANK`, `DENSE_RANK`, `LAG`, `LEAD`, and frame definitions.

## Query optimization workflow

1. Capture slow query and parameters.
2. Inspect `EXPLAIN`/`EXPLAIN ANALYZE`.
3. Verify cardinality and joins.
4. Check indexes, selectivity, projections, and SARGability.
5. Consider join order and denormalization only after evidence.
6. Avoid premature indexes and leading wildcards.
7. Test on representative data.

## Transactions

At a high level, isolation levels trade anomalies for concurrency:

- Read uncommitted: dirty reads possible
- Read committed: statement receives committed snapshots
- Repeatable read: repeatable snapshot semantics vary by DB
- Serializable: strongest, can cause serialization failures

Discuss lost updates, dirty reads, non-repeatable reads, phantoms, locking, optimistic concurrency, retries, and database-specific behavior.

## Schema and ORM scenarios

- 1NF–3NF and trade-offs
- tenant isolation
- soft delete
- audit history
- enum/check constraints
- migrations/expand-contract
- N+1
- selectin/joined loading
- cursor vs offset pagination
- bulk operations
- connection pooling

## Practice set

1. Second-highest salary per department.
2. Consecutive-login streak.
3. Top 3 products by revenue.
4. Employees with no direct reports.
5. Monthly active users.
6. Detect duplicate orders.
7. Median or percentile.
7. N+1 query in ORM.
8. Transfer funds atomically.
9. Find/resolve deadlocks.
10. Migrate a live table with a zero-downtime rollout.

