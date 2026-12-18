---
type: concept
aliases: ["super"]
domain: python
status: seed
title: "super()"
tags: ["python"]
created: 2026-06-09
---

[[proxy]] do klasy bazowej, przekierowuje do nadklasy 
wyciąga drzewo dziedziczenia z MRO i przesuwa o 1

- Umożliwia wywołanie metody z nadklasy bez jawnego podawania jej nazwy.
    
- Zapewnia poprawną współpracę w dziedziczeniu wielokrotnym (MRO – Method Resolution Order).
