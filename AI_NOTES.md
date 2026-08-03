# AI Usage Notes

### 1. Code Generation Breakdown
* **AI-Generated**: Initial API routing boilerplate for FastAPI, Pydantic request/response model schemas, and baseline pytest fixture structure.
* **Written / Modified by Me**: Route handlers for expense filtering by category, summary statistics calculations with float rounding (`GET /expenses/totals`), and server-side UUID generation.

### 2. Validation & Modifications
* **Validation**: Executed the `pytest` suite across all routes to test standard operations and edge cases (e.g., deleting non-existent IDs, requesting category totals with no expenses).
* **Changes Made**: Updated the ID model field to generate a unique `uuid.uuid4()` automatically on creation rather than trusting client-supplied IDs.

### 3. AI Suggestions Rejected
* **Rejected Suggestion**: Setting up SQLAlchemy with a local SQLite database file.
* **Reason**: Storing data in an in-memory dictionary satisfies all criteria cleanly without adding unnecessary file I/O or extra setup steps for automated grading.