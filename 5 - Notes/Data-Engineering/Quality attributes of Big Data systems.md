---
type: concept
aliases: ["atrybuty jakości", "atrybuty jakości systemów Big Data", "skalowanie horyzontalne", "wysoka dostępność", "tolerancja awarii", "replikacja danych", "niskie opóźnienia", "wymagania niefunkcjonalne"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["[[PW Projektowanie rozwiązań Big Data]]", "sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Quality attributes of Big Data systems

> [!summary] W jednym zdaniu
> Sześć cech, którymi opisuje się wymagania niefunkcjonalne platformy danych: skalowanie horyzontalne, wysoka dostępność, niskie opóźnienia, przepustowość, tolerancja awarii i replikacja danych.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Atrybuty
| Atrybut | Co znaczy | Jak się to osiąga | Przykład |
|---|---|---|---|
| Skalowanie horyzontalne | wydajność rośnie przez dokładanie maszyn, nie przez mocniejszą maszynę | partycjonowanie danych, architektura shared-nothing | partycje Kafki, DataNode w HDFS, executory Sparka |
| Wysoka dostępność | system odpowiada mimo awarii części węzłów | nadmiarowe instancje, automatyczne przełączenie, kilka stref | NameNode HA, wybór lidera partycji, multi-AZ |
| Niskie opóźnienia | krótki czas od zdarzenia do wyniku | przetwarzanie w pamięci i strumieniowe, indeksy, cache | Flink, Spark Structured Streaming, HBase |
| Przepustowość | ile danych system przetworzy w jednostce czasu | równoległość, batchowanie, zapis sekwencyjny | log Kafki, joby wsadowe Sparka |
| Tolerancja awarii | awaria nie powoduje utraty danych ani wyniku | ponowienie zadań, checkpointing, lineage, replay z logu | restart taska w YARN, checkpoint w Structured Streaming |
| Replikacja danych | każda porcja danych ma kopie na innych maszynach | replication factor, kworum zapisu | HDFS x3, RF=3 i ISR w Kafce, S3 |

## Zależności
- Replikacja jest środkiem do tolerancji awarii i wysokiej dostępności, ale kosztuje miejsce i opóźnienie zapisu (np. `acks=all` w Kafce).
- Niskie opóźnienia i wysoka przepustowość ciągną w przeciwne strony: większe paczki to większa przepustowość i większe opóźnienie.
- W systemie rozproszonym przy podziale sieci trzeba wybrać między spójnością a dostępnością (twierdzenie CAP).

## Na egzaminie
- Omów trzy atrybuty jakości systemów Big Data: wybierz trzy wiersze tabeli i dla każdego podaj definicję, mechanizm i przykład narzędzia.
- Wersje dla batch i streaming: [[Batch vs stream processing]].
- Pełne wymagania platformy: [[Data platform]].

## Źródła
- [[PW Projektowanie rozwiązań Big Data]] (slajd "Atrybuty jakości platformy danych" wymienia nazwy)
- definicje, mechanizmy i przykłady: sesja LLM, Claude Fable 5.2 na podstawie narzędzi z zajęć
