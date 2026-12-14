---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Can you review the code example in my tutorial for bugs?

```python
def read_config(path):
    f = open(path)
    data = f.read()
    return json.loads(data)
```
