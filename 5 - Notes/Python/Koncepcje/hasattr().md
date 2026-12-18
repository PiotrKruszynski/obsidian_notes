---
type: concept
aliases: ["hasattr", "getattr"]
domain: python
status: seed
title: "hasattr()"
tags: ["python"]
created: 2026-06-09
---

hasattr(_object_, _name_, _/_)[](https://docs.python.org/3/library/functions.html#hasattr "Link to this definition")

The arguments are an object and a string. 
The result is `True` if the string is the name of one of the object’s attributes, `False` if not. 
(This is implemented by calling `getattr(object, name)` and seeing whether it raises an [`AttributeError`](https://docs.python.org/3/library/exceptions.html#AttributeError "AttributeError") or not.)
