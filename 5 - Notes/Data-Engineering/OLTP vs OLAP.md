---
type: concept
aliases: ["OLTP", "OLAP", "Online Transaction Processing", "Online Analytical Processing", "przetwarzanie transakcyjne i analityczne", "bazy operacyjne vs hurtownie", "zapis wierszowy vs kolumnowy", "row vs columnar", "bazy kolumnowe i wierszowe"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[2026-04-19 big data]]", "[[PW HBD Apache Hadoop 2]]"]
moje_slowami: false
updated: 2026-12-18
---
# OLTP vs OLAP

> [!summary] W jednym zdaniu
> OLTP to bazy operacyjne obsługujące wiele krótkich transakcji na pojedynczych rekordach, a OLAP to hurtownie i silniki analityczne, które agregują dużą część danych; pierwsze zapisują dane wierszami, drugie kolumnami.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Bazy operacyjne vs hurtownie danych
| | Baza operacyjna (OLTP) | Hurtownia danych (OLAP) |
|---|---|---|
| Cel | obsługa bieżącej działalności aplikacji | analiza, raporty, decyzje |
| Operacje | krótkie transakcje: INSERT, UPDATE, odczyt po kluczu | długie zapytania z agregacjami i joinami |
| Zakres zapytania | pojedyncze rekordy | miliony wierszy, kilka kolumn |
| Dane | bieżący stan | historia, dane z wielu źródeł |
| Model | znormalizowany | zdenormalizowany, wymiarowy |
| Zapis | wierszowy | kolumnowy |
| Użytkownicy | aplikacje, tysiące jednoczesnych sesji | analitycy, narzędzia BI |
| Przykłady | PostgreSQL, MySQL, Oracle, Aurora, DynamoDB | Redshift, Snowflake, BigQuery, Hive |

Dane z OLTP do OLAP przenosi [[ETL]] albo [[Change Data Capture]].

## Zapis wierszowy vs kolumnowy
| | Wierszowy | Kolumnowy |
|---|---|---|
| Układ na dysku | cały rekord obok siebie | wartości jednej kolumny obok siebie |
| Mocna strona | zapis i odczyt całego rekordu | odczyt wybranych kolumn, agregacje, kompresja |
| Słaba strona | skan kolumny czyta wszystko | zapis pojedynczego rekordu, częste UPDATE |
| Formaty | CSV, JSON, XML, Avro | Parquet, ORC |
| Bazy | PostgreSQL, MySQL, Oracle | Redshift, Snowflake, BigQuery, ClickHouse, Apache Kudu |

> [!warning] Wide-column to nie baza kolumnowa
> HBase i Cassandra bywają nazywane "kolumnowymi", bo grupują dane w rodziny kolumn. Dostęp do nich jest jednak po kluczu wiersza, a nie przez skany kolumn jak w Parquet czy Redshift. Na egzaminie warto to rozróżnić.

## Na egzaminie
- Opisz i porównaj bazy operacyjne i hurtownie danych.
- Opisz, porównaj i podaj przykłady formatów i baz kolumnowych oraz wierszowych ([[Data file formats]], [[Parquet]]).

## Źródła
- [[2026-04-19 big data]] (Postgres a hurtownia, przejście na formaty kolumnowe), [[PW HBD Apache Hadoop 2]] (HBase: SQL vs NoSQL)
- DDIA, dzień 5 (`2 - Source Materials/DDIA - Poranna lektura`)
- tabele: sesja LLM, Claude Fable 5.2
