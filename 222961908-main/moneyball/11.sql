
SELECT p.first_name,p.last_name,(s.salary/pe.H) AS "dollars per hit" FROM "salaries" s
JOIN "players" p ON p.id=s.player_id
JOIN "performances" pe ON pe.player_id=p.id
WHERE pe.year=s.year
AND s.year=2001
AND NOT pe.H=0
ORDER BY "dollars per hit",p.first_name,p.last_name LIMIT 10;
