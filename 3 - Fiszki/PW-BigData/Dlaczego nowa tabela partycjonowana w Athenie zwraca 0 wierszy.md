---
noteId: 1797692515149
---

Dlaczego świeżo utworzona tabela `reviews` w Athenie zwraca 0 wierszy, choć pliki są w S3?

---

Katalog nie zna jeszcze partycji. `MSCK REPAIR TABLE` przegląda katalogi `review_date=...` w S3 i dopisuje partycje do Glue Data Catalog.

[[Data catalog]]
