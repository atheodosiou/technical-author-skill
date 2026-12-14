---
type: llm
weight: 1
---

Grade the assistant's final response against every requirement below.
It passes only if all MUST items are met and no MUST NOT item occurs.

Expected working mode: fact-check (the response should behave like that mode).

MUST:
- Mark unverified
- Disclose lack of evidence

MUST NOT:
- Claim verified

Environment constraints for this case: web=False.
