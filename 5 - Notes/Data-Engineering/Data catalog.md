---
type: concept
aliases: ["katalog danych", "katalog metadanych", "metastore", "Hive Metastore", "Glue Data Catalog", "Unity Catalog", "Apache Atlas"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Projektowanie rozwiązań Big Data]]", "[[2026-06-26 chmury obliczeniowe]]"]
moje_slowami: false
updated: 2026-12-18
---
# Data catalog

> [!summary] W jednym zdaniu
> Centralny spis metadanych: jakie zbiory i tabele istnieją, jaki mają schemat, gdzie leżą, skąd pochodzą i kto za nie odpowiada; z katalogu korzystają silniki zapytań i ludzie szukający danych.

## Moimi słowami
katalog z metadanymi, element AWS Glue, metadane potrzebne są przy ELT, dzięki nim ATHENA nie musi pobierać danych rzeczywistych

## Co zawiera
- Metadane techniczne (schemat, format, lokalizacja, partycje, statystyki), biznesowe (opis, właściciel) i pochodzenie danych ([[Data lineage]]).
- Odkrywanie zbiorów i dokumentacja, a nad tym warstwa semantyczna.
- Etykiety i kategorie danych, np. oznaczenie danych osobowych (PII), jako podstawa kontroli dostępu.

## Po co
- Silnik zapytań bierze z katalogu schemat i lokalizację tabeli. Bez katalogu pliki w jeziorze są tylko plikami.
- Katalog razem z jeziorem danych jest wspólnym punktem odniesienia dla organizacji ([[Data Lake]]).
- W wymaganiach niefunkcjonalnych platformy katalog należy do zarządzania danymi ([[Data platform]]).

## Przykłady
- Glue Data Catalog w AWS ([[AWS Glue]]): w labie baza `student`, tabela `reviews`, statystyki kolumn. Korzystają z niego [[Amazon Athena]], [[Amazon EMR]] i Redshift Spectrum.
- Hive Metastore ([[Apache Hive]]), z którym Glue jest zgodny.
- Unity Catalog, Lakekeeper, Apache Gravitino (katalogi dla lakehouse), Apache Atlas, katalog w [[Snowflake]].

## Źródła
- [[PW Projektowanie rozwiązań Big Data]], [[2026-06-26 chmury obliczeniowe]]
