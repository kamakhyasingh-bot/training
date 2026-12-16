### 1\. Password Hashing & Authentication Security
 Authentication security comes down to two simple questions: How do we safely check who you are? (Password Hashing) and How do we remember you on the next request? (Sessions or Tokens).
-   **Where it is used:** User registration, `/login`, password resets, and auth middleware protecting private API routes.

-   **Types:**

    -   **Hashing:** `Argon2id` (best/modern), `bcrypt` (standard, 72-byte limit), `scrypt`. Never MD5/SHA-256.

    -   **Auth State:** **Stateful** (Session ID in Redis + `HttpOnly` cookie) vs. **Stateless** (Short-lived JWT Access Token + Rotating Refresh Token).

-   **Situations:**

    -   *Database gets leaked:* Salted `Argon2id` or `bcrypt` hashes prevent attackers from cracking passwords or using rainbow tables.

    -   *User's laptop is stolen / account compromised:* With Sessions, delete the key in Redis for instant logout. With JWTs, revoke the Refresh Token in the DB; the Access Token dies within 5–15 minutes.

    -   *Attacker hammers `/login`:* Hashing won't stop online guessing—apply **rate limiting** per IP/email and return a generic `"Invalid credentials"` to prevent user enumeration.

### 2\. CORS, CSRF, SQL Injection, XSS

-   **Where it is used:** API gateway/middleware (CORS, CSRF), database query layer (SQLi), and frontend/input sanitization layer (XSS).

-   **Types:**

    -   **CORS[Cross-Origin Resource Sharing]:** Simple (`GET`/`POST` basic), Preflighted (`OPTIONS` sent first for JSON/Auth headers/`PUT`/`DELETE`), Credentialed (cookies sent; `*` wildcard is forbidden).For handling cors we use middleware

    -   **XSS[Cross-Site Scripting]:** **Stored** (saved in DB, e.g., malicious comment), **Reflected** (in URL query params), **DOM-based** (client-side JS vulnerability).

    -   **SQLi[SQL Injection]:** **In-band** (attacker sees DB output directly) vs. **Blind** (attacker infers data via true/false responses or delays).

-   **Situations:**

    -   *React frontend (`:5173`) gets blocked calling API (`:8000`) with cookies:* Configure CORS middleware with the exact origin (`http://localhost:5173`) and `credentials: true`.

    -   *User posts `<script>stealCookies()</script>` in a bio field:* Escape/sanitize output, use CSP headers, and mark auth cookies `HttpOnly` so JS cannot read them.

    -   *Attacker enters `' OR '1'='1` in a login form:* Use **parameterized queries** or an ORM (SQLAlchemy, Mongoose, Prisma) so input is never executed as code.

    -   *Malicious site tricks a logged-in user into hitting `POST /transfer`:* Use `SameSite=Lax/Strict` cookies and CSRF tokens.

### 3\. Centralized Error Handling

-   **Where it is used:** A single global middleware/exception handler placed at the very end of your request pipeline.

-   **Types:**

    -   **Operational Errors (Expected):** Invalid input (`400`), unauthorized (`401`), not found (`404`), DB timeout (`503`). Safe to return a clean message.

    -   **Programmer Errors (Bugs):** `TypeError`, `NullPointer`, unhandled promise rejections (`500`). Must be logged with full stack traces internally, never exposed to the client.

-   **Situations:**

    -   *A database query throws a raw SQL error:* The route passes the error to the global handler, which logs the raw stack trace for developers and sends `{"error": "Internal server error"}` (`500`) to the user.

### 4\. Logging Levels & Structured Logs

-   **Where it is used:** Request/response middleware, `catch` blocks, auth events, and background jobs.

-   **Types:**

    -   **Levels:** `DEBUG` (dev only), `INFO` (normal events), `WARN` (handled anomalies), `ERROR` (failed request), `CRITICAL` (app/DB down).

    -   **Formats:** Unstructured (plain text—hard to search) vs. **Structured (JSON)** with keys like `timestamp`, `level`, `request_id`, `user_id`, `latency_ms`.

-   **Situations:**

    -   *Checkout fails for 1% of users in production:* You filter structured JSON logs by `level="ERROR"` and `endpoint="/checkout"`, then trace the exact failure using the `request_id` without grepping through gigabytes of text.

### 5\. Unit & Integration Testing

-   **Where it is used:** Locally during development and automatically inside CI pipelines before code can be merged.

-   **Types:**

    -   **Unit Tests:** Test one function/class in isolation; mock databases and external APIs. Fast, cheap, high volume.

    -   **Integration Tests:** Test multiple layers together (e.g., FastAPI/Express route + real test database). Slower, catches wiring and query bugs.

-   **Situations:**

    -   *Testing a discount calculation function:* Write a **Unit Test**—no DB needed.

    -   *Testing `POST /users` to verify email uniqueness and DB insertion:* Write an **Integration Test** against a temporary test database (or Docker test container).

### 6\. Dev vs. Staging vs. Production

-   **Where it is used:** Environment configuration (`.env` files, cloud secrets managers) and deployment branches.

-   **Types:**

    -   **Dev:** Local machine. Debug mode ON, hot-reload, mock/seed data.

    -   **Staging:** Production mirror. Real-like data/services, used for QA, load testing, and verifying migrations.

    -   **Production:** Live users. Debug mode OFF, strict secrets, automated backups, monitoring active.

-   **Situations:**

    -   *You need to run a risky database schema migration:* Test it on **Staging** first to catch locks or data loss before touching **Production**.

### 7\. Docker Basics

-   **Where it is used:** Local development parity, CI test runners, and cloud server deployments.

-   **Types (Core Primitives):**

    -   **Dockerfile:** Build recipe.

    -   **Image:** Immutable snapshot.

    -   **Container:** Running instance.

    -   **Volume:** Persistent storage outside the container lifecycle.

    -   **Docker Compose:** Multi-container orchestrator (e.g., App + Postgres + Redis).

-   **Situations:**

    -   *Code works on your Ubuntu laptop but fails on a teammate's Windows machine:* Containerize the app so both run the exact same OS layer and runtime version.

    -   *Database container restarts and all data vanishes:* You forgot to attach a **Docker Volume** to persist the database directory.

In docker-compose.yml, 3 Top-Level Blocks: services | volumes | networks

Core Service Keys:

build / image — build local Dockerfile or pull from Docker Hub

ports — "HOST:CONTAINER" port mapping

env_file / environment — inject .env config & secrets

volumes — persist DB data or mount live code

depends_on + healthcheck — wait until DB is ready before starting API

command / restart — override startup command & auto-restart on crash

Golden Rule: Containers connect using their service name (@db:5432), never localhost.

### 8\. CI/CD Overview

-   **Where it is used:** Git repositories (GitHub Actions, GitLab CI) triggered on Pull Requests and merges to `main`.

-   **Types:**

    -   **CI (Continuous Integration):** Automated lint, build, and test on every push/PR.

    -   **Continuous Delivery:** Automated build/test + manual approval button to deploy to production.

    -   **Continuous Deployment:** Fully automated—passing tests deploy straight to production.

-   **Situations:**

    -   *A developer pushes code that breaks an existing API endpoint:* The **CI** pipeline runs the test suite on the PR, fails the check, and blocks the merge before broken code ever reaches `main`.

### 9\. Health Checks & Monitoring

-   **Where it is used:** Load balancers, container orchestrators (Docker/Kubernetes), and observability dashboards (Prometheus, Grafana, Datadog).

-   **Types:**

    -   **Liveness Probe (`/healthz`):** "Is the process alive?" If it fails, restart the container.

    -   **Readiness Probe (`/readyz`):** "Can the app accept traffic (e.g., is the DB connected)?" If it fails, stop routing traffic to this instance.

    -   **Monitoring Pillars:** Metrics (CPU, latency, error rate), Logs (events), Traces (request path across services).

-   **Situations:**

    -   *The server is running, but the database connection pool is exhausted:* `/healthz` still returns `200`, so the container isn't pointlessly rebooted, but `/readyz` returns `503`, telling the load balancer to route traffic to healthy instances while alerts fire.






    git stash oyyu