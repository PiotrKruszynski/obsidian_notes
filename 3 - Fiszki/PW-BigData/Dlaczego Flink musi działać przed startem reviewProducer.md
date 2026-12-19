---
noteId: 1797692515098
---

Dlaczego aplikacja Flink musi działać, zanim Lambda `reviewProducer` zacznie wysyłać recenzje?

---

Flink czyta strumień `reviews` od pozycji `LATEST`, czyli tylko rekordy zapisane po swoim starcie, więc wcześniejsze recenzje by pominął. Od najstarszego rekordu w retencji czyta pozycja `TRIM_HORIZON`.

[[Kinesis Data Streams]]
