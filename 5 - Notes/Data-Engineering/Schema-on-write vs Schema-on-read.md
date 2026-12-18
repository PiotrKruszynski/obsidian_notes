---
type: concept
aliases: ["schema-on-read", "schema-on-write", "schema on read", "schemat przy odczycie", "schemat przy zapisie"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW HBD Apache Hadoop 2]]", "[[PW Projektowanie rozwiązań Big Data]]"]
moje_slowami: false
updated: 2026-12-18
---
# Schema-on-write vs Schema-on-read

> [!summary] W jednym zdaniu
> Schema-on-write wymusza schemat w chwili zapisu (baza relacyjna, hurtownia), a schema-on-read zapisuje dane tak, jak przyszły, i nakłada schemat dopiero przy odczycie (data lake, Hive, Athena).

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Porównanie
| | Schema-on-write | Schema-on-read |
|---|---|---|
| Kiedy schemat | przed zapisem, dane niezgodne są odrzucane | przy zapytaniu, nad istniejącymi plikami |
| Zapis | wolniejszy (walidacja, transformacja) | szybki, bez przygotowania |
| Odczyt | szybki i przewidywalny | zależy od formatu plików i silnika |
| Operacje na rekordach | INSERT, UPDATE, DELETE pojedynczych rekordów | w ujęciu z wykładu o Hive: dostęp do odczytu, bez edycji pojedynczych rekordów |
| Elastyczność | niska | wysoka, jedne dane można czytać kilkoma schematami |
| Gdzie | bazy relacyjne, większość NoSQL, hurtownie | [[Data Lake]], [[Apache Hive]], [[Amazon Athena]] |

## Przykład z zajęć
Pliki Parquet leżą w S3. Tabela w Athenie to tylko `CREATE EXTERNAL TABLE` wskazujące lokalizację i schemat, a crawler [[AWS Glue]] potrafi odczytać schemat z plików.

## Źródła
- [[PW HBD Apache Hadoop 2]] (07 - Apache Hive), [[PW Projektowanie rozwiązań Big Data]]
