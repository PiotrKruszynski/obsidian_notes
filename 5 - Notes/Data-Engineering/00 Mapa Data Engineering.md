---
type: map
aliases: ["Mapa Data Engineering", "MOC Data Engineering", "MOC Big Data", "mapa Big Data"]
domain: data-engineering
status: ok
updated: 2026-12-18
---
# Mapa Data Engineering

Pojęcia i narzędzia w kolejności nauki. Notatki ze statusem seed mają na razie jedno zdanie i czekają na ingest zajęć.

## 1. Podstawy
- [[Big Data]] - 3V, batch i streaming, architektura Lambda i Kappa
- [[OLTP vs OLAP]] - dwa rodzaje obciążenia, od których zależy reszta wyborów
- [[Database]], [[types of databases]], [[NoSQL]], [[Kiedy SQL, kiedy NoSQL]]

## 2. Przechowywanie
- [[Data warehouse]] - schemat przed zapisem
- [[Data Lake]] - surowe dane, schemat przy odczycie
- [[Data lakehouse]] - połączenie obu
- [[Schema-on-write vs Schema-on-read]]
- [[Parquet]] - zapis kolumnowy
- [[Open table formats]] - Delta Lake, Iceberg, Hudi
- [[Data catalog]] - metadane tabel

## 3. Przetwarzanie
- [[ETL]] - w tym ELT
- [[Apache Hadoop]], [[HDFS]], [[MapReduce]], [[YARN]]
- [[Apache Spark]]
- [[Apache Kafka]]
- [[Trino]] - w tym Presto

## 4. Modelowanie i jakość
- [[dbt]]
- [[Medallion architecture]]
- [[Data lineage]]
- [[Normalizacja vs Denormalizacja]], [[Transakcje i ACID]], [[indepotensy|idempotencja]]

## 5. Platformy
- [[Snowflake]]
- AWS: [[AWS Glue]], [[Amazon EMR]], [[Amazon Athena]], [[Amazon Redshift]], [[AWS Lake Formation]], [[Kinesis Data Streams]], [[Amazon Data Firehose]], [[Amazon S3]]

## Źródła z zajęć (czekają na ingest)
- [[2026-03-08 BigData]]
- [[2026-03-14 BigData Programowanie zorientowane na dane]]
- [[2026-04-19 big data]]
- [[2026-06-13 hadoop 2]]
- [[2026-06-14 spark3]]
- [[2026-06-26 chmury obliczeniowe]]

## Braki
Pojęcia, które padają w notatkach albo na zajęciach i nie mają jeszcze własnej notatki: architektura Lambda i Kappa (dziś w [[Big Data]]), partycjonowanie, CDC, orkiestracja (Airflow), Spark Structured Streaming, HBase, Hive, data quality.
