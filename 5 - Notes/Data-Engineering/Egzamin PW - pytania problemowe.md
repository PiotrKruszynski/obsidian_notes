---
type: concept
aliases: ["pytania problemowe", "projektowanie systemu Big Data", "system design Big Data", "prototyp systemu raportowania", "prototyp systemu transakcji giełdowych"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["[[PW Egzamin końcowy]]", "[[PW Projektowanie rozwiązań Big Data]]", "sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Egzamin PW - pytania problemowe

> [!summary] W jednym zdaniu
> Schemat odpowiedzi na pytania problemowe z projektowania: najpierw pytania o wymagania, potem pipeline od źródła do konsumpcji z nazwanymi narzędziami, na końcu plusy i minusy.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Szkielet każdej odpowiedzi
1. **Pytania przed projektem:** jak świeże mają być dane, jaki wolumen i tempo przyrostu, kto i jak je konsumuje, jakie są wymagania co do dokładności, historii, danych osobowych i kosztu.
2. **Założenia i atrybuty jakości:** wybierz 2-3 z [[Quality attributes of Big Data systems]].
3. **Pipeline:** źródło, pozyskiwanie, przechowywanie, przetwarzanie, serwowanie ([[Data platform]]).
4. **Plusy i minusy** oraz co byś zmienił przy innych założeniach.

## 1. System do raportowania okresowych danych finansowych
- Charakter: wsadowy, liczy się dokładność, kompletność i audytowalność, a nie sekundy.
- Pipeline: bazy operacyjne i pliki, ekstrakcja przyrostowa wg harmonogramu ([[Apache Airflow]]), surowe dane w [[Amazon S3]] (strefa landing, potem [[Parquet]] partycjonowany po dacie), transformacje w [[Apache Spark]] na [[Amazon EMR]] albo w [[AWS Glue]], wynik w hurtowni ([[Amazon Redshift]]) albo odpytywany przez [[Amazon Athena]], raporty w QuickSight.
- Atrybuty: tolerancja awarii (job idempotentny, można go powtórzyć), replikacja danych (S3), skalowanie horyzontalne przy zamknięciu okresu.
- Plusy: prosto, tanio, powtarzalnie. Minusy: dane z opóźnieniem do następnego przebiegu.

## 2. System do obsługi transakcji giełdowych w czasie rzeczywistym
- Charakter: strumieniowy, liczą się niskie opóźnienia, wysoka dostępność i brak utraty zdarzeń.
- Pipeline: źródła transakcji publikują do [[Apache Kafka]] albo [[Kinesis Data Streams]] (klucz partycji: instrument, żeby zachować kolejność), przetwarzanie w Flinku albo Spark Structured Streaming (okna czasowe, agregaty, reguły), wyniki do szybkiego magazynu ([[Amazon DynamoDB]]) i na dashboard, a pełny strumień do S3 na historię.
- Architektura: [[Lambda vs Kappa architecture|Kappa]], ewentualnie Lambda, jeśli raporty dzienne liczy osobny batch.
- Atrybuty: replikacja (RF=3, `acks=all`), tolerancja awarii (checkpointing, exactly-once), skalowanie przez partycje.
- Plusy: reakcja w sekundach. Minusy: koszt i złożoność utrzymania 24/7.

## 3. BI w hurtowni potrzebuje nowych danych z relacyjnej bazy
- Pytania: jak świeże dane, ile tabel i jaki przyrost, czy potrzebna historia zmian i usunięcia, czy wolno obciążać bazę źródłową, czy są dane osobowe.
- Wariant wsadowy: przyrostowy [[ETL]] wg harmonogramu (Airflow, Glue lub Spark), dane przez S3 do hurtowni, transformacje w hurtowni ([[dbt]]). Prosty i tani, ale świeżość ogranicza harmonogram i nie widać usunięć.
- Wariant [[Change Data Capture]]: Debezium lub DMS czyta log bazy, zdarzenia idą przez Kafkę do hurtowni. Świeże dane i małe obciążenie źródła, ale więcej elementów do utrzymania.

## 4. Detekcja anomalii potrzebuje ciągłego strumienia aktywności użytkowników
- Pytania: dopuszczalne opóźnienie, wolumen zdarzeń, czy ważna kolejność, czy można zgubić lub zdublować zdarzenie, jak długo trzymać historię.
- Pipeline z labu: generator ([[AWS Lambda]]) wysyła zdarzenia do strumienia Kinesis `reviews`, aplikacja Flink (Managed Service for Apache Flink) liczy w oknach przesuwnych i zapisuje podejrzane zdarzenia do strumienia `suspicious_activity`. Poza AWS: aplikacja, Kafka, Flink lub Spark Structured Streaming, system anomalii jako osobna grupa konsumentów, kopia w S3.
- Plusy: odbiorców można dokładać bez zmian u producenta. Minusy: stan i okna wymagają checkpointów, a system musi działać stale.

## Pytania problemowe z ML
Osobna notatka: [[Egzamin PW - pytania problemowe ML]].

## Źródła
- [[PW Egzamin końcowy]] (lista problemów), [[PW Projektowanie rozwiązań Big Data]] (laby: batch na Glue, Athenie i EMR; stream na Kinesis, Lambdzie i Flinku)
- propozycje pipeline'ów dla problemów 1-3: sesja LLM, Claude Fable 5.2 z narzędzi ze stosu technologicznego przedmiotu
