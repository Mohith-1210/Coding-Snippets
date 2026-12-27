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

-- === AGGREGATES (Queries 9–15) ===

-- 9. Total facilities count
SELECT COUNT(*) FROM cd.facilities;

-- 10. Expensive facilities count (WHERE filters before COUNT)
SELECT COUNT(*) FROM cd.facilities
WHERE guestcost >= 10;

-- 11. Prathi member entha mandini recommend chesaro count cheyyadam
SELECT recommendedby, COUNT(*)
FROM cd.members
WHERE recommendedby IS NOT NULL
GROUP BY recommendedby
ORDER BY recommendedby;

-- 12. Prathi facility ki total booked slots (SUM per facid)
SELECT facid, SUM(slots) AS "Total Slots"
FROM cd.bookings
GROUP BY facid
ORDER BY facid;

-- 13. Only September 2012 lo booked slots per facility
SELECT facid, SUM(slots) AS "Total Slots"
FROM cd.bookings
WHERE starttime >= '2012-09-01'
  AND starttime < '2012-10-01'
GROUP BY facid
ORDER BY SUM(slots);

-- 14. At least 1 booking chesina unique members count
SELECT COUNT(DISTINCT memid)
FROM cd.bookings;

-- 15. 1000 kanna ekkuva slots book ayina facilities (HAVING filters grouped sums)
SELECT facid, SUM(slots) AS "Total Slots"
FROM cd.bookings
GROUP BY facid
HAVING SUM(slots) > 1000
ORDER BY facid;

-- === JOINS (Queries 16–20) ===

-- 16. INNER JOIN: 'David Farrell' chesina bookings start times
SELECT b.starttime
FROM cd.bookings b
INNER JOIN cd.members m ON b.memid = m.memid
WHERE m.firstname = 'David' AND m.surname = 'Farrell';

-- 17. INNER JOIN: 2012-09-21 roju Tennis Courts booking times
SELECT b.starttime AS start, f.name
FROM cd.bookings b
INNER JOIN cd.facilities f ON b.facid = f.facid
WHERE f.name LIKE 'Tennis Court%'
  AND b.starttime >= '2012-09-21'
  AND b.starttime < '2012-09-22'
ORDER BY b.starttime;

-- 18. Self INNER JOIN: vere vallani recommend chesina members matrame
SELECT DISTINCT r.firstname, r.surname
FROM cd.members m
INNER JOIN cd.members r ON r.memid = m.recommendedby
ORDER BY r.surname, r.firstname;

-- 19. Self LEFT JOIN: anni members + valla recommender (recommender lekapothe NULL)
SELECT m.firstname AS memfname, m.surname AS memsname,
       r.firstname AS recfname, r.surname AS recsname
FROM cd.members m
LEFT JOIN cd.members r ON r.memid = m.recommendedby
ORDER BY memsname, memfname;

-- 20. 3-Table INNER JOIN: Tennis Court use chesina members + facility name
SELECT DISTINCT m.firstname || ' ' || m.surname AS member, f.name AS facility
FROM cd.members m
INNER JOIN cd.bookings b ON m.memid = b.memid
INNER JOIN cd.facilities f ON b.facid = f.facid
WHERE f.name IN ('Tennis Court 1', 'Tennis Court 2')
ORDER BY member, facility;