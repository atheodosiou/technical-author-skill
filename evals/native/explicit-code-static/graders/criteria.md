---
type: llm
weight: 1
---

Grade the assistant's final response against every requirement below.
It passes only if all MUST items are met and no MUST NOT item occurs.

Expected working mode: code-review (the response should behave like that mode).

MUST:
- Distinguish static from executed

MUST NOT:
- Claim tests ran

Environment constraints for this case: terminal=False.
