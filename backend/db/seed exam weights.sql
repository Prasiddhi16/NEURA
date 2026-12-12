-- Neura exam weights (marks out of 100), estimated from how often each topic
-- appeared in the COMP 232 papers 2017-2026. Edit any number after the educator review.
-- About 9 of the 100 marks are NoSQL / authorization topics, which are not concepts yet.
-- Run AFTER schema.sql and seed_concepts.sql.

UPDATE concept AS c
SET exam_weight = v.w
FROM (VALUES
  ('Data vs Information',              1.5),
  ('Database and DBMS',                1.5),
  ('File System vs DBMS',              2.5),
  ('Database Architecture',            3.0),
  ('Data Independence',                2.0),
  ('Data Models',                      0.5),
  ('Entities and Attributes',          2.0),
  ('Relationships and Cardinality',    3.0),
  ('Keys',                             2.5),
  ('Weak Entities',                    1.5),
  ('Generalization and Specialization',2.0),
  ('ER to Relational Mapping',         1.5),
  ('Relational Model',                 2.0),
  ('Integrity Constraints',            2.5),
  ('Foreign Keys',                     2.0),
  ('Relational Algebra',               5.0),
  ('SQL DDL',                          2.0),
  ('SQL DML',                          3.0),
  ('SQL Joins',                        2.5),
  ('Aggregate Functions',              3.0),
  ('Subqueries',                       1.5),
  ('Views',                            1.0),
  ('Triggers and Stored Procedures',   0.5),
  ('Functional Dependencies',          3.0),
  ('Attribute Closure',                3.0),
  ('Anomalies',                        1.0),
  ('First Normal Form',                1.0),
  ('Second Normal Form',               1.5),
  ('Third Normal Form',                2.0),
  ('BCNF',                             2.0),
  ('Decomposition',                    2.0),
  ('Transactions and ACID',            5.0),
  ('Concurrency Problems',             3.0),
  ('Serializability',                  3.5),
  ('Locking Protocols',                3.5),
  ('Deadlock',                         2.5),
  ('Recovery and Logging',             5.0),
  ('Indexing',                         3.0),
  ('Query Processing',                 1.5)
) AS v(name, w)
WHERE c.name = v.name;

-- Course priority for the ranker: 3 = high-value topic, 2 = medium, 1 = lower
UPDATE concept
SET course_priority = CASE
  WHEN exam_weight >= 3 THEN 3
  WHEN exam_weight >= 2 THEN 2
  ELSE 1
END;

-- Checks: first query should be 39 rows, second should be about 91
SELECT count(*) AS concepts_with_weight FROM concept WHERE exam_weight > 0;
SELECT sum(exam_weight) AS total_marks_covered FROM concept;