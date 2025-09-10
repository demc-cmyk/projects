--How much would the A’s need to pay to get the best home run hitter this past season?
--In 8.sql, write a SQL query to find the 2001 salary of the player who hit the most home runs in 2001.

    --Your query should return a table with one column, the salary of the player.
SELECT "salary" FROM "salaries" s
WHERE s.player_id=(
    SELECT p.player_id FROM "performances" p
    WHERE p.HR=(
        SELECT MAX(p.HR) FROM "performances" p
        WHERE "year"=2001
    )
    AND p.year=2001
)
AND s.year=2001;
