SELECT "first_name","last_name" ,ROUND((("height"+"weight")/2),2) AS "average" FROM "players"
WHERE "debut" LIKE '1990-%'
ORDER BY "first_name";
