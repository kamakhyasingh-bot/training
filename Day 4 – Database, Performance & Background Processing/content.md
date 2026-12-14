 #SQL vs. NoSQL Databases

**SQL (relational) databases** store structured data in predefined tables with fixed columns and enforce relationships through primary and foreign keys. 

**NoSQL (non-relational) databases** store semi-structured or unstructured data without rigid table schemas—using documents, key-value pairs, wide columns, or graphs

---

## The Four NoSQL Data Models

"NoSQL" covers four distinct storage architectures, each built for specific read and write patterns:

1. **Document Stores (e.g., MongoDB, Couchbase):** Store self-contained JSON/BSON documents. Fields can vary between documents, making them well-suited for REST APIs, user profiles, and product catalogs.
2. **Key-Value Stores (e.g., Redis, DynamoDB):** Map a unique key directly to a value or data structure. In-memory stores like Redis provide sub-millisecond reads for caching, session storage, and rate limiting.
3. **Wide-Column Stores (e.g., Apache Cassandra, ScyllaDB):** Organize data into rows and dynamic column families rather than rigid tables, handling high-throughput writes for time-series metrics, IoT telemetry, and event logs.
4. **Graph Databases (e.g., Neo4j):** Represent entities as nodes and connections as edges, making multi-hop relationship queries (social networks, recommendation engines, fraud detection) efficient without recursive `JOIN`s.

---

---

## Consistency Models: ACID vs. BASE

* **ACID (SQL standard):**
  * **Atomicity:** A transaction succeeds completely or rolls back entirely.
  * **Consistency:** Every transaction leaves the database in a valid state obeying all constraints and foreign keys.
  * **Isolation:** Concurrent transactions execute without corrupting one another's intermediate state.
  * **Durability:** Once committed, data persists even after a power loss or crash.
* **BASE (Distributed NoSQL standard):**
  * **Basically Available:** The cluster continues serving reads and writes even if individual nodes fail.
  * **Soft State:** Data state across replicas may change over time without new input as background synchronization runs.
  * **Eventual Consistency:** Once writes stop, all replicas converge to the same value after a brief replication delay.

---
# CRUD Operations

**CRUD** stands for **Create, Read, Update, and Delete**—the four basic operations used to manage data in a database and REST API.

* **Create (`POST`):** Adds a new record to the database.
* **Read (`GET`):** Retrieves one or more existing records without changing them.
* **Update (`PATCH` / `PUT`):** Modifies an existing record (`PATCH` updates specific fields; `PUT` replaces the whole record).
* **Delete (`DELETE`):** Removes an existing record from the database.

---
# Indexing, Query Optimization, Filtering, and Pagination

## 1. Indexing
An **index** is a sorted lookup structure that lets the database find matching records directly instead of scanning every document one by one.Instead of scanning every row in a table, the database looks up values in a sorted index structure (such as a B-tree) to jump directly to matching rows

## 2. Query Optimization
**Query optimization** means writing queries so the database scans fewer records and returns only the fields you actually need.
* Use indexes on frequently queried fields.
* Return only required fields (**projection**) instead of full documents.

## 3. Filtering
**Filtering** narrows results inside the database so only records matching specific conditions are returned.


## 4. Pagination
**Pagination** splits large query results into smaller chunks ("pages") instead of sending thousands of records in one response.