---
type: concept
aliases: ["przestrzeń nazw", "scope", "zasięg"]
domain: python
status: ok
title: "namespace"
tags: ["python"]
created: 2026-06-09
---

(przestrzeń nazw) jest strukturą (jak słownik), w której python mapuje nazwy (identyfikatory) do obiektów (referencji nazwanych).

[[class]] to specjalny namespace, w którym przechowywane są:
- atrybuty klasowe (zmienne na poziomie klasy)
- metody (fn przypisane do klas)


### **Przykłady namespace’ów**

- namespace modułu → globals()
- namespace funkcji → locals()
- namespace klasy → **dict klasy**
