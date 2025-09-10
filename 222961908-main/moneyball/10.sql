SELECT
    p.first_name,
    p.last_name,
    s.salary,
    pe.HR,
    s.year
FROM salaries s
JOIN players p
    ON s.player_id = p.id
JOIN performances pe
    ON p.id = pe.player_id
   AND s.year = pe.year
ORDER BY
    p.id ASC,
    s.year DESC,
    pe.HR DESC,
    s.salary DESC;
