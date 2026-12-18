---
type: concept
aliases: ["lakehouse", "jezioro-hurtownia", "trzecia generacja platform danych"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Projektowanie rozwiązań Big Data]]", "[[2026-04-19 big data]]"]
moje_slowami: false
updated: 2026-12-18
---
# Data lakehouse

> [!summary] W jednym zdaniu
> Trzecia generacja platform danych: jezioro danych na magazynie obiektowym, któremu warstwa formatu tabel dodaje cechy hurtowni (transakcje ACID, schemat, historia zmian).

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Z czego się składa
| Warstwa | Przykłady |
|---|---|
| Przetwarzanie | Apache Flink, [[Apache Spark]], [[Trino]], DuckDB |
| Otwarte formaty tabel | Apache Iceberg, Apache Hudi, Delta Lake ([[Open table formats]]) |
| Formaty plików | [[Parquet]], ORC, Avro |
| Zarządzanie i katalogi | Unity Catalog, Lakekeeper, Apache Gravitino ([[Data catalog]]) |

## Ewolucja
Bazy relacyjne (dane transakcyjne), potem hurtownie danych (analityka BI), Hadoop (przetwarzanie rozproszone), [[Data Lake]] (surowe dane w skali), NoSQL (skala i elastyczność), na końcu lakehouse (ACID plus elastyczność).

## Po co
- Hurtowni brakuje wsparcia dla danych nieustrukturyzowanych i jest droga.
- Jezioru brakuje transakcji, pilnowania schematu i zarządzania.
- Lakehouse daje jedno miejsce dla BI i ML, z jednolitym przetwarzaniem wsadowym i strumieniowym.

## Źródła
- [[PW Projektowanie rozwiązań Big Data]], [[2026-04-19 big data]]
