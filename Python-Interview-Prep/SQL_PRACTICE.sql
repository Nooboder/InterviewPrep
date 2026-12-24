-- SQLite exercises for joins, windows, CTEs, and indexes.

DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS employees;

CREATE TABLE employees (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    salary INTEGER NOT NULL
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    employee_id INTEGER,
    amount INTEGER NOT NULL,
    ordered_on TEXT NOT NULL,
    FOREIGN KEY (employee_id) REFERENCES employees(id)
);

INSERT INTO employees VALUES
    (1, 'Asha', 'Engineering', 900),
    (2, 'Ravi', 'Engineering', 1100),
    (3, 'Mira', 'Sales', 700),
    (4, 'Noah', 'Sales', 850);

INSERT INTO orders VALUES
    (1, 1, 100, '2026-01-01'),
    (2, 1, 150, '2026-01-03'),
    (3, 2, 300, '2026-01-02'),
    (4, 3, 50, '2026-01-04'),
    (5, 4, 250, '2026-01-05');

-- 1. Department average salary.
SELECT department, AVG(salary) AS average_salary
FROM employees
GROUP BY department;

-- 2. Each employee's order total. Include employees with no orders.
SELECT e.name, COALESCE(SUM(o.amount), 0) AS order_total
FROM employees e
LEFT JOIN orders o ON o.employee_id = e.id
GROUP BY e.id, e.name;

-- 3. Rank employees by salary inside their department.
SELECT name,
       department,
       salary,
       RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS salary_rank
FROM employees;

-- 4. Running order amount by date.
SELECT ordered_on,
       amount,
       SUM(amount) OVER (ORDER BY ordered_on ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_amount
FROM orders;

-- 5. Employees earning above their department average (correlated subquery/CTE).
WITH department_average AS (
    SELECT department, AVG(salary) AS average_salary
    FROM employees
    GROUP BY department
)
SELECT e.name, e.department, e.salary
FROM employees e
JOIN department_average d ON d.department = e.department
WHERE e.salary > d.average_salary;

CREATE INDEX idx_orders_employee ON orders(employee_id);
CREATE INDEX idx_orders_date ON orders(ordered_on);

