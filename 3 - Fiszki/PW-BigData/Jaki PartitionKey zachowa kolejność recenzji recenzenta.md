---
noteId: 1797692515400
---

Jaki `PartitionKey` ustawić w `reviewProducer`, żeby recenzje jednego recenzenta zachowały kolejność?

---

`reviewer` zamiast `review_id`: ten sam klucz zawsze trafia do tego samego shardu, a Kinesis gwarantuje kolejność tylko w obrębie shardu.

[[Kinesis Data Streams]]
