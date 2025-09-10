WITH hits10 AS (
  SELECT p.id
  FROM players p
  JOIN salaries s ON p.id = s.player_id
  JOIN performances pe ON p.id = pe.player_id
  WHERE s.year = 2001 AND pe.year = 2001
    AND pe.H > 0
  ORDER BY (s.salary * 1.0 / pe.H) ASC
  LIMIT 10
),
rbi10 AS (
  SELECT p.id
  FROM players p
  JOIN salaries s ON p.id = s.player_id
  JOIN performances pe ON p.id = pe.player_id
  WHERE s.year = 2001 AND pe.year = 2001
    AND pe.RBI > 0
  ORDER BY (s.salary * 1.0 / pe.RBI) ASC
  LIMIT 10
)
SELECT DISTINCT p.first_name, p.last_name
FROM players p
WHERE p.id IN (SELECT id FROM hits10)
   AND p.id IN (SELECT id FROM rbi10)
ORDER BY p.id,p.last_name;
