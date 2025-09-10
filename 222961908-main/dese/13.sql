SELECT s.name,g.dropped FROM "schools" s
JOIN "graduation_rates" g ON s.id=g.school_id
ORDER BY g.dropped DESC LIMIT 5;
