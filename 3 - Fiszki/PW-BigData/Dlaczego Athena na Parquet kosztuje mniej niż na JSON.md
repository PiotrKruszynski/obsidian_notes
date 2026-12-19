---
noteId: 1797692515049
---

Dlaczego to samo zapytanie w Athenie kosztuje mniej na Parquet niż na JSON?

---

Athena liczy opłatę od przeskanowanych danych (5 USD za TB). Z kolumnowego Parquet czyta tylko kolumny użyte w zapytaniu, a z JSON musi przeczytać całe rekordy.

[[Amazon Athena]]
