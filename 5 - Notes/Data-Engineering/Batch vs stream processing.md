---
type: concept
aliases: ["przetwarzanie wsadowe i strumieniowe", "batch processing", "stream processing", "przetwarzanie wsadowe", "przetwarzanie strumieniowe", "micro-batch", "batch vs streaming"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["[[PW Wprowadzenie do technologii Big Data]]", "[[PW Projektowanie rozwiązań Big Data]]", "[[PW HBD Apache Spark]]", "sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-19
---
# Batch vs stream processing

> [!summary] W jednym zdaniu
> Przetwarzanie wsadowe liczy na danych zebranych z jakiegoś okresu (data at rest), a strumieniowe na danych w ruchu, rekord po rekordzie albo w micro-batchach, w sekundach od pojawienia się zdarzenia.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Porównanie
| | Wsadowe (batch) | Strumieniowe (streaming) |
|---|---|---|
| Dane | statyczne, skończony zbiór z okresu (np. sprzedaż z tygodnia) | ciągły, nieskończony strumień zdarzeń |
| Uruchomienie | okresowo lub na żądanie | działa cały czas |
| Opóźnienie | minuty, godziny | milisekundy, sekundy |
| Priorytet | przepustowość i kompletność wyniku | niskie opóźnienie |
| Stan | brak między uruchomieniami | okna czasowe, stan, checkpointing |
| Błędy | job można puścić od nowa | trzeba wznowić od offsetu bez utraty i bez duplikatów |
| Narzędzia | [[MapReduce]], [[Apache Spark]], [[Apache Hive]], [[AWS Glue]], [[Amazon EMR]] | [[Apache Kafka]], Spark Structured Streaming, Flink, [[Kinesis Data Streams]] |
| Przykłady | raport finansowy, ETL nocny, trening modelu | wykrywanie anomalii, monitoring IoT, notowania |

## Atrybuty jakości procesowania wsadowego
- **Skalowanie horyzontalne:** więcej węzłów i partycji; job dzieli się na niezależne taski.
- **Wysoka dostępność:** mniej krytyczna, bo wynik nie jest potrzebny natychmiast; ważna dla magazynu danych i schedulera.
- **Opóźnienia:** akceptowalne są minuty i godziny, optymalizuje się przepustowość.
- **Tolerancja awarii:** ponowienie taska na innym węźle, odtworzenie z lineage (Spark), ponowne uruchomienie idempotentnego joba.
- **Replikacja danych:** po stronie magazynu (HDFS x3, S3 między strefami).

## Atrybuty jakości procesowania strumieniowego
- **Skalowanie horyzontalne:** partycje lub shardy plus grupy konsumentów; równoległość operatorów.
- **Wysoka dostępność:** system działa 24/7; repliki brokerów, wybór nowego lidera, zapasowe instancje joba.
- **Opóźnienia:** sekundy lub mniej; kompromis między opóźnieniem a przepustowością (wielkość micro-batcha).
- **Tolerancja awarii:** checkpointing stanu, offsety, ponowne odczytanie z logu; gwarancje at-least-once albo exactly-once.
- **Replikacja danych:** replication factor 3 i ISR w Kafce, kopie shardów w kilku strefach w Kinesis.

## Na egzaminie
- Opisz i porównaj przetwarzanie wsadowe i strumieniowe.
- Atrybuty jakości procesowania wsadowego. Atrybuty jakości procesowania strumieniowego.
- Zobacz też [[Quality attributes of Big Data systems]] i [[Lambda vs Kappa architecture]]. Okna w strumieniach: [[Stream windowing]].

## Źródła
- [[PW Wprowadzenie do technologii Big Data]], [[PW Projektowanie rozwiązań Big Data]], [[PW HBD Apache Spark]]
- rozpisanie atrybutów na batch i streaming: sesja LLM, Claude Fable 5.2 (slajd wymienia tylko nazwy atrybutów)
