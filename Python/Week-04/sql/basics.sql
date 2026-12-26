-- 1. Table lo unna anni columns & rows teeyadam (* = all columns)
SELECT * FROM cd.facilities;

-- 2. Specific columns matrame select cheyyadam
SELECT name, membercost FROM cd.facilities;

-- 3. WHERE tho rows filter cheyyadam (fee > 0 unna facilities matrame)
SELECT * FROM cd.facilities
WHERE membercost > 0;

-- 4. Multiple conditions (AND) + arithmetic calculation
SELECT facid, name, membercost, monthlymaintenance
FROM cd.facilities
WHERE membercost > 0
  AND membercost < (monthlymaintenance / 50.0);

-- 5. String pattern match (% = any characters before/after 'Tennis')
SELECT * FROM cd.facilities
WHERE name LIKE '%Tennis%';

-- 6. IN operator = multiple OR conditions ki clean shortcut
SELECT * FROM cd.facilities
WHERE facid IN (1, 5);

-- 7. CASE WHEN = SQL lo if/else (rows ni buckets ga label cheyyadam)
SELECT name,
  CASE
    WHEN monthlymaintenance > 100 THEN 'expensive'
    ELSE 'cheap'
  END AS cost
FROM cd.facilities;

-- 8. DISTINCT (duplicates remove) + ORDER BY (sort) + LIMIT (top 10)
SELECT DISTINCT surname
FROM cd.members
ORDER BY surname
LIMIT 10;