---
noteId: 1797692515501
---

Po co `coalesce(1)` przed zapisem `results.json` i jaki ma koszt?

---

Spark zapisuje jeden plik na partycję, więc po `coalesce(1)` w katalogu `results.json` powstaje jeden plik `part-*`. Koszt: zapis idzie przez jeden task, co przy dużych danych jest wąskim gardłem.

[[Apache Spark]]
