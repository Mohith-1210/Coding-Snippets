-- Week 5 : 5 JOIN queries for TaskFlow (users / projects / tasks)

-- 1. INNER JOIN: Every project along with its owner's email
-- (Users with 0 projects will NOT appear)
SELECT p.id AS project_id, p.name AS project_name, u.email AS user_email
FROM projects p
INNER JOIN users u ON p.owner_id = u.id
ORDER BY p.id;

-- 2. LEFT JOIN: ALL users and their projects
-- (Users with 0 projects STILL appear, with project_name = NULL)
SELECT u.id AS user_id, u.email, p.id AS project_id
FROM users u
LEFT JOIN projects p ON p.owner_id = u.id
ORDER BY u.id, p.id;

-- 3. LEFT JOIN + IS NULL: Find empty projects that have ZERO tasks
-- (If a project has no matching task, t.id becomes NULL)
SELECT p.id AS project_id, p.name AS project_name
FROM projects p
LEFT JOIN tasks t ON t.project_id = p.id
WHERE t.id IS NULL
ORDER BY p.id;

-- 4. 3-Table INNER JOIN: Every task with its project name and owner's email
-- (Chain: tasks -> projects -> users)
SELECT t.id AS task_id, t.tile, t.status, p.name AS project_name, u.email AS user_email
FROM tasks t
INNER JOIN projects p ON p.id = t.project_id
INNER JOIN users u ON p.owner_id = u.id
ORDER BY t.id;

-- 5. 3-Table INNER JOIN + WHERE: All 'todo' tasks for one specific user, sorted by due date
SELECT t.id AS task_id, t.title, t.priority, t.due_at, p.name AS project_name
FROM tasks t
INNER JOIN projects p ON t.project_id = p.id
INNER JOIN users u ON u.id = p.owner_id
WHERE u.email = "mohith@example.com" AND t.status = 'todo'
ORDER BY t.due_at ASC, t.id ASC;