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

## [2026-12-18] ingest | materiały PW Big Data (~/projects/big-data-pw) i zrzuty z zajęć
- Źródła: 50 prezentacji PDF, skrypty labów, archiwa z ćwiczeniami i lista pytań egzaminu końcowego. Pliki zostają w `~/projects/big-data-pw`, w vaulcie są ich streszczenia: 12 stron `type: source` w `5 - Notes/Źródła-streszczenia/`.
- Nowe notatki (55): narzędzia (Hive, HBase, NiFi, Airflow, Kubernetes, SageMaker, TensorFlow), pojęcia architektury (Batch vs stream processing, Lambda vs Kappa, Data Mesh, Data platform, Quality attributes, Data file formats, Block vs file vs object storage, Cloud service models, Change Data Capture, Infrastructure as Code), 12 notatek ML, 2 notatki z pytaniami problemowymi, 11 recept, mapa egzaminu.
- Przebudowane (32): Hadoop, HDFS, YARN, MapReduce, Spark, Kafka, Big Data, Data Lake, Data warehouse, OLTP vs OLAP, lakehouse, formaty tabel, Parquet, Data catalog, schema-on-read, docker, NoSQL, Cassandra, MongoDB, dbt, Snowflake, Medallion, lineage, Trino oraz 8 usług AWS. Wcześniejsza treść istniejących notatek została pod nagłówkiem "Wcześniejsze notatki" albo "Szczegóły (notatki do SAA-C03)".
- `00 Egzamin końcowy PW - mapa pytań`: 76 pytań technicznych i pytania problemowe, każde z linkiem do notatki. Notatki bez materiału z zajęć są oznaczone (LLM).
- Nieprzeczytane: 8 prezentacji Studium przypadku, część prezentacji Cassandry i MongoDB, treść notatników ML i Spark, zrzuty ekranu w notatkach z CBD, `AWS Academy.pdf`. Szczegóły w sekcjach "Do zrobienia" stron źródeł.
- Fiszek nie utworzono: powstają dopiero z pojęć z wypełnioną sekcją "Moimi słowami".
- `tools/build_index.py`: pole `raw` strony źródła może być listą.

## [2026-12-19] schemat | AGENTS.md
- Dopisane trzy ustalenia z ingest PW Big Data: z maszyny linuksowej agent nie commituje (commit robi wtyczka Obsidian Git na Macu); duże zbiory binarne zostają poza vaultem, strona źródła na przedmiot podaje ścieżkę w `raw`; notatki narzędzi z tagiem `pw-bigdata` mają układ pod pytanie egzaminacyjne.
- Skill `second-brain-notes` zaktualizowany do tego schematu.

## [2026-12-19] fiszki | PW Projektowanie rozwiązań Big Data, projekt grupowy
- 20 kart w `3 - Fiszki/PW-BigData/` pod omówienie projektu na zjeździe 19-20.12 (recenzje IMDb: Glue, Athena, EMR, Kinesis, Flink). Na prośbę Piotra, bez wcześniejszego `feynman`.
- Źródła kart: skrypty labów z repozytorium prowadzącego i diagramy `dokumentacja/architektura.png` oraz `okno-przesuwne.png` z `~/projects/big-data-pw`.
- Nowa notatka [[Stream windowing]]: okna tumbling, sliding, session, event time, watermark.
- Poprawki: [[Apache Spark]] (coalesce domyślnie nie robi shuffle'a), [[Kinesis Data Streams]] (pozycja startowa odbiorcy), [[Parquet]] (problem małych plików).
