---
noteId: 1797692515702
---

Jakie ryzyko niesie partycjonowanie po dziennej dacie przy małym zbiorze danych?

---

Problem małych plików: tysiące katalogów z drobnymi plikami Parquet, a każdy plik to osobne otwarcie i odczyt metadanych. Wtedy lepiej partycjonować po roku albo miesiącu.

[[Parquet]]
