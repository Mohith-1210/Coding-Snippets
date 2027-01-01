# Week 5 : Indexes & EXPLAIN

## 3-Line Index Explanation
1. An index stores a sorted B-tree(Balanced-Tree) copy of specific columns with pointers to the actual table rows, letting PostgreSQL find matching rows in a few steps instead of scanning every row.
2. Indexes speed up 'WHERE', 'JOIN', and 'ORDER BY' reads, at the cost of extra disk space and slightly slower 'INSERT'/'UPDATE'/'DELETE' writes.
3. In 'EXPLAIN', a 'Seq Scan' reads the whole table (best for small tables or broad queries), while an 'Index Scan' jumps straight to a few matching rows via the index.