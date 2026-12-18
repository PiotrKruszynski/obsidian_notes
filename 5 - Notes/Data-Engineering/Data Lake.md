---
type: concept
aliases: ["jezioro danych", "data lake", "strefy jeziora danych", "landing zone", "Data Lake vs Data Warehouse"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["[[PW Projektowanie rozwiązań Big Data]]", "[[PW HBD Apache Hadoop 1]]", "sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
created: 2026-06-09
---
# Data Lake

> [!summary] W jednym zdaniu
> Centralne repozytorium, zwykle na tanim magazynie obiektowym, w którym trzyma się surowe dane w dowolnym formacie, a schemat nakłada dopiero przy odczycie.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Cechy architektury Data Lake
- **Jedno miejsce** na dane ustrukturyzowane, półustrukturyzowane i nieustrukturyzowane, w tym dane surowe.
- **Schema-on-read:** dane zapisuje się tak, jak przyszły ([[Schema-on-write vs Schema-on-read]]).
- **Magazyn:** dawniej [[HDFS]] (druga generacja systemów Big Data), dziś magazyn obiektowy ([[Amazon S3]]): płaska struktura, automatyczna replikacja, brak ograniczeń co do typu danych.
- **Katalog metadanych** ([[Data catalog]]) razem z jeziorem jest wspólnym punktem odniesienia dla organizacji.
- **Wiele silników na tych samych danych:** Spark, Athena i Trino, hurtownie, uczenie maszynowe, analityka logów.
- **Otwarte formaty:** Parquet i ORC do analityki, Avro i JSON do zdarzeń i metadanych ([[Data file formats]]).
- **Niska cena** składowania w porównaniu z hurtownią.

## Strefy
| Strefa | Zawartość |
|---|---|
| landing-zone | punkt wejścia, surowe pliki przed wstępnym czyszczeniem |
| raw | dane oczyszczone i ustrukturyzowane bez utraty szczegółów |
| trusted | dane zwalidowane, wzbogacone, gotowe do współdzielenia |
| curated | warstwa analityczna i raportowa dla użytkowników biznesowych |

Ten sam pomysł pod inną nazwą: [[Medallion architecture]] (bronze, silver, gold).

## Klasy dostępu w S3
S3 Standard (dane aktywne), Intelligent-Tiering (zmienny dostęp), Standard-IA (rzadko używane), Glacier (archiwum).

## Data Lake vs Data Warehouse
| | Data Lake | [[Data warehouse]] |
|---|---|---|
| Dane | surowe, każdy typ i format | przetworzone, ustrukturyzowane |
| Schemat | przy odczycie | przy zapisie |
| Magazyn | obiektowy, tani | własny silnik bazy, droższy |
| Przetwarzanie | ELT, wiele silników | ETL do ustalonego modelu |
| Użytkownicy | data engineers, data scientists, ML | analitycy, BI |
| Transakcje i jakość | brak ACID, ryzyko "bagna danych" bez katalogu | ACID, spójny model, zarządzana jakość |
| Elastyczność | wysoka | niska, zmiana modelu jest kosztowna |

Połączeniem obu jest [[Data lakehouse]].

## Na egzaminie
- Opisz i porównaj Data Lake i Data Warehouse.
- Omów podstawowe cechy architektury danych Data Lake.

## Źródła
- [[PW Projektowanie rozwiązań Big Data]], [[PW HBD Apache Hadoop 1]] (01 - Wprowadzenie do Big Data)
- wiersze tabeli o użytkownikach i transakcjach: sesja LLM, Claude Fable 5.2
