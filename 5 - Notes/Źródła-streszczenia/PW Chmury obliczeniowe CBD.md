---
type: source
aliases: ["Przetwarzanie Big Data z wykorzystaniem chmur obliczeniowych", "CBD", "chmury obliczeniowe"]
domain: zrodla
raw: ["[[2026-04-19 big data]]", "[[2026-06-26 chmury obliczeniowe]]"]
przedmiot: Przetwarzanie Big Data z wykorzystaniem chmur obliczeniowych
tags: ["pw-bigdata"]
status: ok
sources: []
updated: 2026-12-18
---
# PW Chmury obliczeniowe CBD

Folder przedmiotu w `~/projects/big-data-pw` jest pusty. Jedynym źródłem są własne notatki z zajęć: [[2026-04-19 big data]] i [[2026-06-26 chmury obliczeniowe]]. Agent przeczytał ich tekst, bez zrzutów ekranu slajdów.

## O czym były zajęcia
- 19.04.2026: od jednej bazy do hurtowni danych, formaty kolumnowe, historia Google (GFS, MapReduce, Colossus), warstwa compute (Presto, Trino, Athena), koszt zapytań w Athenie i jak go obniżyć, hurtownia a jezioro danych a lakehouse, formaty tabel (Delta Lake, Hudi, Iceberg).
- 26-27.06.2026: Snowflake (warehouse jako compute, role, katalog), dbt (modele, seeds, sources, materializacja, komendy, dbt hub), Medallion Architecture, data lineage i data quality.

## Nowe pojęcia
[[Data warehouse]], [[Data lakehouse]], [[Open table formats]], [[Parquet]], [[Trino]], [[Amazon Athena]], [[Snowflake]], [[dbt]], [[Medallion architecture]], [[Data lineage]], [[Data catalog]]

## Co mówi prowadzący inaczej niż wiki
- Athena opisana jako "hybryda połączenia Presto z Trino". W [[Amazon Athena]] jest: silnik oparty na Trino i Presto.
- W notatce o koszcie Atheny pada "BigQuery scans the entire table". To przejęzyczenie w notatce: mowa o Athenie.

## Do zrobienia
- Przejrzeć zrzuty ekranu w obu notatkach (około 20 obrazów) i uzupełnić [[Snowflake]] oraz [[dbt]].
- Pozycje "doczytać" z notatki z 19.04 (trzy zrzuty na końcu).
