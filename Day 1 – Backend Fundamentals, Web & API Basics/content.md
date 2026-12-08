# Backend Fundamentals, Web & API Basics

**Author:** Kamakhya Singh  

---

## Frontend vs. Backend Responsibilities

### Frontend Responsibilities
- **User Interface & Layout:** Building screens, buttons, navigation, and visual flows using HTML, CSS, and JavaScript/TypeScript.
- **Responsiveness & Accessibility:** Adapting layouts across mobile, tablet, and desktop screens while supporting screen readers and keyboard navigation.
- **Interactivity & State:** Managing client-side state, transitions, animations, and immediate form validation for fast user feedback.
- **Client Performance & Compatibility:** Keeping bundle sizes lean, optimizing rendering speed, and ensuring consistent behavior across major browsers.

### Backend Responsibilities
- **Business Logic & Workflows:** Processing core operations (such as orders or tasks), enforcing domain rules, running background jobs, and handling client requests on the server.
- **Databases & Storage:** Designing schemas, optimizing queries, and persisting user accounts, application data, and transactions reliably.
- **APIs & Integrations:** Exposing versioned REST endpoints and integrating with external services like payment gateways, email providers, or webhooks.
- **Security, Scaling & Reliability:** Managing authentication, authorization, strict server-side input validation, rate limiting, logging, and uptime under load.

---

## How the Web Works: DNS → HTTP → Response
Every API call crosses network hops before a single line of your route handler runs.

1. **DNS:** Translates a domain name (such as `api.example.com`) into an IP address via cache, recursive resolver, and authoritative DNS records. Stale TTLs, wrong `A`/`CNAME` records, or slow resolvers cause connection failures or cold latency.
2. **HTTP Request:** After TCP (and TLS for HTTPS) connects, the client sends a request line, path, query string, headers (`Authorization`, `Content-Type`, `Accept`), and optional body.
3. **Response:** The server authenticates, validates, reads/writes data, and returns a status code, response headers, and body (usually JSON). High latency can live in DNS, TLS, network transit, slow SQL queries, or external APIs—not just your handler code.

---

## HTTP Methods & Status Codes

### HTTP Methods

- `GET`: Read data
- `POST`: Create a resource or submit an action/event.
- `PUT`: Replace a full resource at a known URI.
- `PATCH`: Update specific fields partially.
- `DELETE`: Remove a resource.


### Status Code Families & Practical Meanings
- **2xx (Success):**
  - `200 OK`: Request succeeded and returned a body.
  - `201 Created`: New resource persisted; include the created resource (and `Location` header when helpful).
  - `202 Accepted`: Request accepted for asynchronous/background processing.
  - `204 No Content`: Request succeeded with no response body (common on `DELETE` or `PUT`).
- **4xx (Client Error — fix the request, credentials, or state):**
  - `400 Bad Request`: Malformed JSON/syntax or invalid query/path format.
  - `401 Unauthorized`: Missing, expired, or invalid authentication credentials.
  - `403 Forbidden`: Authenticated identity is not allowed to perform this action or access this resource.
  - `404 Not Found`: Target resource or endpoint does not exist.
  - `409 Conflict`: Uniqueness collision, invalid state transition, or conflicting operation.
  - `422 Unprocessable Entity`: Valid JSON syntax, but field types, constraints, or business rules fail validation.
  - `429 Too Many Requests`: Caller exceeded the rate limit (include `Retry-After` when applicable).
- **5xx (Server Error — backend or upstream failure):**
  - `500 Internal Server Error`: Unhandled exception or bug on the server; log details internally and return a safe generic message.
  - `502 Bad Gateway` / `503 Service Unavailable` / `504 Gateway Timeout`: Upstream dependency failure, overload, or timeout.

---

##  REST API Fundamentals & Versioning
REST (`Representational State Transfer`) models backend data as **resources** manipulated through standard HTTP methods and stateless requests.

- **Resource-oriented URLs:** Use plural nouns for collections (`/v1/tasks`, `/v1/orders`) and IDs for specific items (`/v1/tasks/{id}`) instead of verb-heavy paths like `/createTask`.
- **Statelessness:** Every request must carry all context needed to process it (e.g., auth token, parameters) so any server instance behind a load balancer can handle it without relying on in-memory session state.
- **Querying & Errors:** Use query parameters for filtering, sorting, and pagination (`?status=open&limit=20&cursor=...`), and return a consistent JSON error shape across every endpoint.
----

## API Versioning Basics

- **Why Version:** Once clients depend on your API, changing it without warning breaks live apps.
- **Additive Changes First:** Adding optional fields is backward-compatible and does not require a new version.
- **Breaking Changes Require a New Version:** Removing fields, renaming keys, changing data types, or altering status/auth behavior requires `/v2/...` plus a clear deprecation notice for `/v1/...`.
- **Path Versioning (`/v1/...`):** Explicit in URLs, logs, and API gateways, though maintaining multiple versions increases testing and upkeep.
----
### HTTPS Importance & Backend Trust Boundaries

### HTTPS Importance
- **Encryption:** Protects tokens, cookies, passwords, and payloads from being read on public or shared networks.
- **Integrity:** Prevents data from being silently modified in transit.
- **Server Identity:** Uses TLS certificates to confirm the client is talking to the legitimate server.

### Backend Trust Boundaries
- **Untrusted Inputs:** Treat all external data—request bodies, headers, query params, webhooks, and third-party APIs—as untrusted until validated.
- **Auth & Ownership:** Derive user identity from verified tokens (never request bodies) and check resource ownership on every protected endpoint.
- **Webhooks & Retries:** Verify incoming webhook signatures (e.g., HMAC) and use `Idempotency-Key` headers on retried writes to prevent duplicate records.

---

### POSTMAN 
## API Documentation

- **Postman Documentation:** [View Live API Docs](https://kamakhya-singh-s-team.docs.buildwithfern.com/)