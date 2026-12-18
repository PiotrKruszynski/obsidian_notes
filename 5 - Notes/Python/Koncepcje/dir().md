---
type: concept
aliases: ["dir"]
domain: python
status: ok
title: "dir()"
tags: ["python"]
created: 2026-06-09
---

zwraca wszystkie atrybuty i metody, dostępne dla danego obiektu

```python
x = 10
print([m for m in dir(x) if not m.startswith('__')])
# ['bit_length', 'conjugate', 'denominator', ..., 'to_bytes']
```

**Wskazówka**: do eksploracji warto łączyć dir() z help() albo getattr().

[[dir()]] i [[vars()]] to istotne w [[oop]]


porównanie `dir()`  vs  `vars()`:
 vars() = *STAN*
 dir() = **INTERFEJS**

| **Funkcja** | **Co pokazuje**         | **Typ**   | **Zastosowanie**    |
| ----------- | ----------------------- | --------- | ------------------- |
| dir(obj)    | nazwy atrybutów + metod | list[str] | eksploracja API     |
| vars(obj)   | **stan obiektu**        | dict      | debug, serializacja |
