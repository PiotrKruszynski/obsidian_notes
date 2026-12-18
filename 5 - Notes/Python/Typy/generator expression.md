---
type: concept
aliases: ["genexp", "wyrażenie generatorowe"]
domain: python
status: ok
title: "generator expression"
tags: ["python"]
created: 2026-06-09
---

(expression for item in iterable if condition)

lazy evaluation

save RAM (idealne do pracy na dużych zbiorach)

można używać w for, sum(), any(), all() itp.

```python
msg = ['hi', 'check this offer', 'spam', 'hello', 'spam again']
first_spam = next((m for m in msg if 'spam' in m), None)
print(first_spam)  # 'spam'
```
