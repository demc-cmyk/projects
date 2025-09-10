SELECT "artist",AVG("contrast") AS moyenne FROM "views"
WHERE "english_title" LIKE 'The%'
ORDER BY "contrast";
