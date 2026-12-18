---
type: tool
aliases: ["data build tool", "dbt Core", "dbt-core", "modele dbt"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: seed
sources: ["sesja LLM, Claude Fable 5.2"]
updated: 2026-12-18
---
# dbt

> [!summary] W jednym zdaniu
> Narzędzie do transformacji danych w SQL wewnątrz hurtowni (krok T w ELT): modele to zapytania SELECT, które dbt materializuje jako tabele lub widoki, z testami, dokumentacją i grafem zależności.

## Powiązane
- [[ETL]] - dbt realizuje transformację w ELT
- [[Snowflake]] - hurtownia, na której dbt był uruchamiany na zajęciach
- [[Medallion architecture]] - układ katalogów modeli
- [[Data lineage]] - dbt generuje graf zależności między modelami

## Do uzupełnienia przy ingest
- [[2026-06-26 chmury obliczeniowe]] - modele, seeds, sources, materializacja, `dbt seed`, `dbt run`, `dbt docs generate`, pakiety z dbt hub
