---
type: concept
aliases: ["DWH", "hurtownia danych", "EDW", "enterprise data warehouse", "data mart", "staging core data marts", "modelowanie wymiarowe", "Kimball"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Projektowanie rozwiązań Big Data]]", "[[2026-04-19 big data]]"]
moje_slowami: false
updated: 2026-12-18
---
# Data warehouse

> [!summary] W jednym zdaniu
> Centralna baza analityczna z danymi z wielu systemów, oczyszczonymi i ułożonymi w ustalony model przed zapisem, pod raporty i BI.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Jak jest zbudowana
Pierwsza generacja systemów analitycznych, trzy warstwy:
- **Staging:** pobieranie danych z różnych źródeł (bazy, pliki, IoT).
- **Core:** ustrukturyzowany, zintegrowany model danych hurtowni.
- **Data marts i BI:** tematyczne zbiory danych pod raporty i analitykę.

Dane ładuje proces [[ETL]]. Schemat jest ustalony przed zapisem ([[Schema-on-write vs Schema-on-read]]). Zapis jest zwykle kolumnowy ([[OLTP vs OLAP]]).

## Modelowanie
Technika Kimballa (modelowanie wymiarowe: fakty i wymiary), Data Vault, Anchor.

## Przykłady
[[Amazon Redshift]], [[Snowflake]], BigQuery; na Hadoopie [[Apache Hive]].

## Porównania
- Z jeziorem danych: [[Data Lake#Data Lake vs Data Warehouse]].
- Z bazą operacyjną: [[OLTP vs OLAP]].
- Następny krok ewolucji: [[Data lakehouse]].

## Na egzaminie
- Opisz i porównaj Data Lake i Data Warehouse.
- Opisz i porównaj bazy operacyjne i hurtownie danych.

## Źródła
- [[PW Projektowanie rozwiązań Big Data]], [[2026-04-19 big data]]
