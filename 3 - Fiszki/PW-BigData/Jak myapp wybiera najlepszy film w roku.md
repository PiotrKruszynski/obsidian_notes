---
noteId: 1797692515301
---

Jak `myapp.py` wybiera najlepszy film w każdym roku?

---

Okno `partitionBy(movie_year)` posortowane malejąco po `avg_rating`: `row_number()` numeruje filmy w obrębie roku, a filtr `row == 1` zostawia pierwszy.

[[Window functions]]
