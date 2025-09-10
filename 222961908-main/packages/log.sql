
-- *** The Lost Letter ***

SELECT
    a.address,
    a.type
FROM addresses AS a
JOIN packages AS p  ON a.id = p.to_address_id
JOIN scans AS s     ON s.package_id      = p.id
JOIN addresses a2   ON s.address_id= a2.id
WHERE a2.address = '900 Somerville Avenue'
  AND p.contents LIKE '%congratulatory%';


-- *** The Devious Delivery ***
SELECT
    a.address AS final_address,
    a.type   AS final_address_type,
    p.contents
FROM packages p
JOIN scans s     ON s.package_id = p.id
JOIN addresses a ON s.address_id = a.id
WHERE p.from_address_id IS NULL
  AND p.contents LIKE '%duck%'
ORDER BY s.timestamp DESC
LIMIT 1;


-- *** The Forgotten Gift ***
SELECT
    d.name,
    p.contents
FROM drivers d
Join scans s ON  d.id=s.driver_id
JOIN packages p ON s.package_id = p.id
JOIN addresses a ON p.from_address_id = a.id
WHERE a.address = '109 Tileston Street'
  AND s.action = 'Pick'
ORDER BY s.timestamp DESC LIMIT 1;
