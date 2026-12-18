# Log

Dziennik operacji agenta. Tylko dopisywanie, najnowsze wpisy na dole. Nagłówek wpisu: `## [RRRR-MM-DD] operacja | obiekt`.

## [2026-12-18] migracja | etap 0: sprzątanie
- Stan sprzed zmian: tag gita `przed-migracja` (commit 0b5f6a5).
- Usunięte: `sr.py`, `.sr_log.csv`, pola `sr_*` we wszystkich notatkach, pusty `Untitled.md`, pusty folder `3 - Indexes`, 6 starych szablonów.
- Surowe zrzuty z zajęć przeniesione do `2 - Source Materials/PW Big Data/` (6 plików: hadoop 2, spark3, chmury obliczeniowe, big data 2026-04-19, dwie notatki z `8 - Daily`). Czekają na ingest.
- Zmiany nazw: `Big-Data` -> `Data-Engineering`, `6 - Commands` -> `6 - Recepty`, `9 - Prompt template` -> `4 - Templates/Prompty`, `Amazon Glue` -> `AWS Glue`. Plik `new note` trafił do inboxu.

## [2026-12-18] migracja | etap 1: nawigacja
- Frontmatter 429 notatek: `type` (concept 300, tool 92, project 17, map 13, recipe 7), `domain` z folderu, `status` (ok 331, seed 98), `źródło` -> `sources`. Aliasy PL, EN i skróty w 405 notatkach.
- Nowe notatki w `Data-Engineering`: ETL oraz 13 stron seed (OLTP vs OLAP, Data warehouse, Data lakehouse, Parquet, Schema-on-write vs Schema-on-read, Apache Kafka, Medallion architecture, dbt, Open table formats, Snowflake, Data lineage, Trino, Data catalog). Źródło treści: sesja LLM, Claude Fable 5.2, do sprawdzenia przy ingest zajęć.
- Mapa `00 Mapa Data Engineering` i jej wiersz w MASTER MOC. Pierwsze wzmianki nowych pojęć podlinkowane w 15 notatkach, 4 martwe linki przepięte na istniejące notatki.
- Nowe pliki: `AGENTS.md` (nowy schemat), `CLAUDE.md`, `JAK-UZYWAC.md`, szablony Concept, Tool, Recipe, Source, Map, Card, `tools/build_index.py`, `tools/lint.py`, `index.md`, foldery talii w `3 - Fiszki`.
- Lint po migracji: 33 martwe linki (luki w starych notatkach), 89 sierot, 111 notatek seed, 24 notatki bez aliasów, 0 braków we frontmatter.
