---
noteId: 1797692515752
---

Skąd pochodzi `event_time`, po którym liczone są okna w strumieniu `reviews`?

---

Dopisuje go Lambda `reviewProducer` w chwili wysyłki rekordu (`datetime.now()`), więc okna mierzą czas wysłania, a nie `review_date` recenzji.

[[Stream windowing]]
