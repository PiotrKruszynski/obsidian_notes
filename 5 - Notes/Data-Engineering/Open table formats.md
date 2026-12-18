---
type: concept
aliases: ["Delta Lake", "Apache Iceberg", "Iceberg", "Apache Hudi", "Hudi", "table format", "format tabel"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Projektowanie rozwiązań Big Data]]", "[[2026-04-19 big data]]"]
moje_slowami: false
updated: 2026-12-18
---
# Open table formats

> [!summary] W jednym zdaniu
> Warstwa metadanych nad plikami danych (Parquet, ORC) w magazynie obiektowym, która zarządza nimi jak tabelą i nadaje jezioru danych cechy hurtowni; główne formaty to Apache Iceberg, Delta Lake i Apache Hudi.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Co dają
- Transakcje ACID (atomowość, spójność, izolacja, trwałość).
- Zarządzanie schematem i jego ewolucja.
- Historia zmian (time travel) i cofanie zmian.
- Operacje INSERT, UPDATE, DELETE i MERGE na plikach w jeziorze.
- Optymalizacja zapytań (statystyki, pomijanie plików).
- Ujednolicone przetwarzanie strumieniowe i wsadowe.

## Formaty
- **Apache Iceberg:** na zajęciach wskazany jako rekomendowany przez AWS.
- **Delta Lake:** rozwijany przez Databricks.
- **Apache Hudi:** nastawiony na częste aktualizacje.

Format tabel to nie format plików: dane nadal leżą w [[Parquet]] albo ORC. To podstawa [[Data lakehouse]].

## Źródła
- [[PW Projektowanie rozwiązań Big Data]], [[2026-04-19 big data]]
