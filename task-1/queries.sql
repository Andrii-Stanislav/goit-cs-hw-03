-- Для зручності можна виставляти змінні в psql:
-- \set user_id 1
-- \set task_id 5
-- \set status_name 'in progress'
-- \set email_pattern '%@example.com'

-- 1. Усі завдання певного користувача
SELECT * FROM tasks WHERE user_id = :user_id;

-- 2. Завдання зі статусом 'new'
SELECT * FROM tasks
WHERE status_id = (SELECT id FROM status WHERE name = 'new');

-- 3. Оновити статус конкретного завдання на 'in progress'
UPDATE tasks
SET status_id = (SELECT id FROM status WHERE name = 'in progress')
WHERE id = :task_id;

-- 4. Користувачі без жодного завдання
SELECT *
FROM users
WHERE id NOT IN (SELECT DISTINCT user_id FROM tasks);

-- 5. Додати нове завдання користувачу
INSERT INTO tasks (title, description, status_id, user_id)
VALUES ('New Task', 'Description text',
        (SELECT id FROM status WHERE name = :status_name),
        :user_id);

-- 6. Усі незавершені завдання
SELECT *
FROM tasks
WHERE status_id <> (SELECT id FROM status WHERE name = 'completed');

-- 7. Видалити конкретне завдання
DELETE FROM tasks WHERE id = :task_id;

-- 8. Знайти користувачів за частиною email
SELECT * FROM users WHERE email LIKE :email_pattern;

-- 9. Оновити ім’я користувача
UPDATE users SET fullname = 'Updated Name' WHERE id = :user_id;

-- 10. Кількість завдань за статусом
SELECT s.name, COUNT(t.id) AS task_count
FROM status s
LEFT JOIN tasks t ON t.status_id = s.id
GROUP BY s.name
ORDER BY s.name;

-- 11. Завдання користувачів із певним доменом
SELECT t.id, t.title, u.email
FROM tasks t
JOIN users u ON u.id = t.user_id
WHERE u.email LIKE :email_pattern;

-- 12. Завдання без опису
SELECT * FROM tasks WHERE description IS NULL OR description = '';

-- 13. Користувачі та їхні завдання в статусі 'in progress'
SELECT u.fullname, t.title
FROM users u
JOIN tasks t ON t.user_id = u.id
JOIN status s ON s.id = t.status_id
WHERE s.name = 'in progress';

-- 14. Користувачі та кількість їхніх завдань (включно з 0)
SELECT u.id, u.fullname, COUNT(t.id) AS task_count
FROM users u
LEFT JOIN tasks t ON t.user_id = u.id
GROUP BY u.id, u.fullname
ORDER BY task_count DESC, u.fullname ASC;
