-- Neura seed: DBMS course, concepts, prerequisite links

INSERT INTO course (code, title)
VALUES ('DBMS', 'Database Management Systems')
ON CONFLICT (code) DO NOTHING;

INSERT INTO concept (course_id, name, topic)
SELECT c.id, v.name, v.topic
FROM course c,
(VALUES
  ('Data vs Information',            'Introduction'),
  ('Database and DBMS',              'Introduction'),
  ('File System vs DBMS',            'Introduction'),
  ('Database Architecture',          'Introduction'),
  ('Data Independence',              'Introduction'),
  ('Data Models',                    'Introduction'),
  ('Entities and Attributes',        'ER Model'),
  ('Relationships and Cardinality',  'ER Model'),
  ('Keys',                           'ER Model'),
  ('Weak Entities',                  'ER Model'),
  ('Generalization and Specialization','ER Model'),
  ('ER to Relational Mapping',       'ER Model'),
  ('Relational Model',               'Relational Model'),
  ('Integrity Constraints',          'Relational Model'),
  ('Foreign Keys',                   'Relational Model'),
  ('Relational Algebra',             'Relational Model'),
  ('SQL DDL',                        'SQL'),
  ('SQL DML',                        'SQL'),
  ('SQL Joins',                      'SQL'),
  ('Aggregate Functions',            'SQL'),
  ('Subqueries',                     'SQL'),
  ('Views',                          'SQL'),
  ('Triggers and Stored Procedures', 'SQL'),
  ('Functional Dependencies',        'Normalization'),
  ('Attribute Closure',              'Normalization'),
  ('Anomalies',                      'Normalization'),
  ('First Normal Form',              'Normalization'),
  ('Second Normal Form',             'Normalization'),
  ('Third Normal Form',              'Normalization'),
  ('BCNF',                           'Normalization'),
  ('Decomposition',                  'Normalization'),
  ('Transactions and ACID',          'Transactions'),
  ('Concurrency Problems',           'Transactions'),
  ('Serializability',                'Transactions'),
  ('Locking Protocols',              'Transactions'),
  ('Deadlock',                       'Transactions'),
  ('Recovery and Logging',           'Transactions'),
  ('Indexing',                       'Storage and Indexing'),
  ('Query Processing',               'Storage and Indexing')
) AS v(name, topic)
WHERE c.code = 'DBMS'
ON CONFLICT (course_id, name) DO NOTHING;

-- Links are written as (prerequisite, concept)
INSERT INTO concept_relation (prerequisite_id, concept_id)
SELECT p.id, k.id
FROM (VALUES
  ('Data vs Information','Database and DBMS'),
  ('Database and DBMS','File System vs DBMS'),
  ('Database and DBMS','Database Architecture'),
  ('Database Architecture','Data Independence'),
  ('Database and DBMS','Data Models'),
  ('Data Models','Entities and Attributes'),
  ('Entities and Attributes','Relationships and Cardinality'),
  ('Entities and Attributes','Keys'),
  ('Relationships and Cardinality','Weak Entities'),
  ('Keys','Weak Entities'),
  ('Relationships and Cardinality','Generalization and Specialization'),
  ('Relationships and Cardinality','ER to Relational Mapping'),
  ('Weak Entities','ER to Relational Mapping'),
  ('Relational Model','ER to Relational Mapping'),
  ('Data Models','Relational Model'),
  ('Keys','Relational Model'),
  ('Relational Model','Integrity Constraints'),
  ('Integrity Constraints','Foreign Keys'),
  ('Keys','Foreign Keys'),
  ('Relational Model','Relational Algebra'),
  ('Relational Model','SQL DDL'),
  ('Integrity Constraints','SQL DDL'),
  ('SQL DDL','SQL DML'),
  ('Relational Algebra','SQL DML'),
  ('SQL DML','SQL Joins'),
  ('Foreign Keys','SQL Joins'),
  ('SQL DML','Aggregate Functions'),
  ('SQL Joins','Subqueries'),
  ('Aggregate Functions','Subqueries'),
  ('SQL DML','Views'),
  ('Subqueries','Views'),
  ('SQL DML','Triggers and Stored Procedures'),
  ('Keys','Functional Dependencies'),
  ('Relational Model','Functional Dependencies'),
  ('Functional Dependencies','Attribute Closure'),
  ('Relational Model','Anomalies'),
  ('Anomalies','First Normal Form'),
  ('First Normal Form','Second Normal Form'),
  ('Functional Dependencies','Second Normal Form'),
  ('Attribute Closure','Second Normal Form'),
  ('Second Normal Form','Third Normal Form'),
  ('Third Normal Form','BCNF'),
  ('Attribute Closure','BCNF'),
  ('Third Normal Form','Decomposition'),
  ('Attribute Closure','Decomposition'),
  ('SQL DML','Transactions and ACID'),
  ('Transactions and ACID','Concurrency Problems'),
  ('Concurrency Problems','Serializability'),
  ('Serializability','Locking Protocols'),
  ('Locking Protocols','Deadlock'),
  ('Transactions and ACID','Recovery and Logging'),
  ('Relational Model','Indexing'),
  ('Indexing','Query Processing'),
  ('Relational Algebra','Query Processing'),
  ('SQL Joins','Query Processing')
) AS v(pre, con)
JOIN concept p ON p.name = v.pre
JOIN concept k ON k.name = v.con
ON CONFLICT DO NOTHING;