---
type: tool
aliases: ["Presto", "PrestoDB", "PrestoSQL", "Presto i Trino"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Chmury obliczeniowe CBD]]", "[[PW Projektowanie rozwiązań Big Data]]"]
updated: 2026-12-18
---
# Trino

> [!summary] W jednym zdaniu
> Rozproszony silnik zapytań SQL bez własnego storage: odpytuje dane tam, gdzie leżą (S3, HDFS, bazy). Trino to otwarty fork Presto.

## Z zajęć
- Presto, Trino i Athena należą do warstwy compute nad jeziorem danych. [[Amazon Athena]] jest opisana jako połączenie Presto i Trino w formie usługi.
- W przykładzie [[Data Mesh]] domena Sales liczy dzienną agregację transakcji w SQL na Trino.
- W lakehouse Trino jest jednym z silników obok Sparka, Flinka i DuckDB ([[Data lakehouse]]).

## Jak działa
Koordynator planuje zapytanie i rozdziela je na workery, które równolegle czytają dane przez konektory do źródeł. Schematy tabel bierze z katalogu ([[Data catalog]]).

## Źródła
- [[PW Chmury obliczeniowe CBD]] ([[2026-04-19 big data]]), [[PW Projektowanie rozwiązań Big Data]]
- akapit "Jak działa": sesja LLM, Claude Fable 5.2
