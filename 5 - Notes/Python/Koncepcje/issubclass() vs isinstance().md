---
type: concept
aliases: ["isinstance", "issubclass"]
domain: python
status: ok
title: "issubclass() vs isinstance()"
tags: ["python"]
created: 2026-06-09
---

```python

issubclass(class, classinfo, /)

isinstance(object, classinfo, /)

```

`__mro__` - zwraca rzeczywiste dziedziczenie
`type.__mro__` - sprawdzi [[virtual inheritance]]] czy jak `issubclass()` -> `True` oraz `__mro__` puste 


## **Kiedy czego używać — ściąga**

| **Sytuacja**                | **Użyj**        |
| --------------------------- | --------------- |
| Masz obiekt                 | isinstance      |
| Masz klasę                  | issubclass      |
| Walidacja danych            | isinstance      |
| Sprawdzanie API / framework | issubclass      |
| ABC / duck typing           | oba             |
| Typowanie statyczne         | Protocol + mypy |
