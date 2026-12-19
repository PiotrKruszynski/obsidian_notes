---
noteId: 1797692515602
---

Po co job Glue zapisuje Parquet z partycjonowaniem po `review_date`?

---

Każda data trafia do osobnego katalogu `review_date=...`, więc zapytanie z filtrem po dacie czyta tylko pasujące katalogi (partition pruning). Athena skanuje mniej danych, więc zapytanie jest szybsze i tańsze.

[[Amazon Athena]]
