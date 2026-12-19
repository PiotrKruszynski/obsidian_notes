---
noteId: 1797692515199
---

Dlaczego okna liczy Managed Flink, a nie druga Lambda czytająca strumień `reviews`?

---

Flink ma wbudowane okna przesuwne, stan dla każdego klucza i checkpointy. W Lambdzie trzeba by to zbudować samemu, a jej okna dla Kinesis są tylko stałe (tumbling).

[[Stream windowing]]
