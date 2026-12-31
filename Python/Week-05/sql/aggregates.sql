-- Week 5 : Aggregates, GROUP BY, HAVING & Subqueries for TaskFlow

-- 1. How many tasks per project?
-- (LEFT JOIN + COUNT(t.id) ensures projects with 0 tasks show 0 instead of disappearing or showing 1)
SELECT p.id AS project_id, p.name AS project_name, COUNT(t.id) AS task_count
FROM projects p
LEFT JOIN tasks t ON t.project_id = p.id
GROUP bY p.id, p.name
ORDER BY task_count DESC, p.id ASC;

-- 2. How many tasks per status?
-- (Groups all tasks by status: 'todo', 'in_progress', 'done')
SELECT status, COUNT(*) AS task_count
FROM tasks
GROUP BY status
ORDER BY task_count DESC;

-- 3. How many tasks per user?
-- (Chain: users -> projects -> tasks; LEFT JOIN + COUNT(t.id) keeps users with 0 tasks as 0)
SELECT u.id AS user_id, u.email, COUNT(t.id) AS task_count
FROM users u
LEFT JOIN projects p ON p.owner_id = u.id
LEFT JOIN tasks t ON t.project_id = p.id
GROUP BY u.id, u.email
ORDER BY task_count DESC, u.id ASC;
