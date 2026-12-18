---
type: tool
aliases: ["EMR", "Elastic MapReduce", "AWS EMR"]
domain: aws
tags: ["aws", "pw-bigdata", "saa-c03"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Projektowanie rozwiązań Big Data]]"]
updated: 2026-12-18
created: 2026-06-09
---
# Amazon EMR

> [!summary] W jednym zdaniu
> Zarządzana platforma AWS do uruchamiania klastrów Big Data (Spark, Hadoop, Hive, HBase, Flink, Trino) bez ręcznej instalacji i konfiguracji.

## Na egzamin PW
**Czym jest.** Elastic MapReduce. Odmiany: EMR on EC2 (klaster maszyn), EMR on EKS, EMR Serverless.

**Do czego służy.** Duże joby [[Apache Spark]] i ETL, zapytania Hive i Trino, uczenie maszynowe na dużych danych, przeniesienie klastra Hadoop z własnej serwerowni do chmury.

**Jak działa.**
- **Węzły:** primary (zarządza klastrem, YARN ResourceManager), core (obliczenia i HDFS), task (same obliczenia, dobre do instancji spot).
- **Dane:** w HDFS klastra albo w [[Amazon S3]] przez EMRFS. Przy danych w S3 klaster może być tymczasowy: powstaje na czas joba i znika.
- **Praca:** jako **steps** (np. `spark-submit` na YARN) albo interaktywnie. Bootstrap actions instalują dodatki przy starcie.
- Skalowanie przez zmianę liczby węzłów, także automatyczne. Opłata za instancje EC2 i dopłata za EMR.

**Kiedy nie.** Prosty, rzadki ETL bez potrzeby strojenia: taniej i prościej w [[AWS Glue]].

**Z labu.** Klaster emr-6.15.0 i job przez `aws emr add-steps`: [[Uruchom job PySpark na EMR przez add-steps]].

Pytanie: czym jest, do czego służy i jak działa Amazon EMR.

## Szczegóły (notatki do SAA-C03)

>[!Definition]
>- EMR → **managed big data platform (Hadoop/Spark ecosystem)**
>- uruchamiasz frameworki: **Apache Spark, Hadoop, Hive, HBase, [[Trino|Presto]]**
>- przetwarzanie dużych datasetów ([[ETL]], batch analytics)
>- działa na **EC2 cluster** lub **serverless (EMR Serverless)**
>- integracja z **S3 (data lake)** zamiast HDFS
>- use case: **ETL, big data processing, ML pipelines**
>- serverless

# Mental model
`Data w S3 → EMR cluster (Spark/Hadoop) → distributed processing → wynik do S3`
- cluster = wiele EC2 (master + core + task nodes)  
- job dzielony na części → parallel processing  
- S3 jako storage → compute decoupled  

**Use case**: ETL pipelines, large-scale transformations, batch processing

# Core features
- frameworks:
  - **Spark (default)**, Hadoop, Hive
- deployment:
  - **EMR on EC2**
  - **EMR Serverless**
  - EMR on EKS
- storage:
  - **S3 (EMRFS)** zamiast HDFS
- scaling:
  - auto scaling nodes
- pricing:
  - EC2 + EMR fee / serverless per job
- Spot Instances:
  - tańsze przetwarzanie batch

# How it works
`S3 → EMR (Spark job) → distributed compute → output to S3`
- master node → zarządza job  
- workers → wykonują tasks  
- Spark → in-memory processing (fast)  

# Comparison

| Feature | EMR | Athena |
|--------|-----|--------|
| Model | processing engine | query engine |
| Use | ETL, transform | query |
| Control | high | low |
| Infra | cluster/serverless | none |

# Exam traps
- ❌ EMR = database → NIE (processing engine)
- ❌ zawsze serverless → NIE (EC2 default)
- ❌ dane w EMR → NIE (S3 preferred)
- ❌ lepsze do simple queries → NIE (Athena lepsza)
- ❌ brak Spark → NIE (core use case)

# TL;DR
- EMR = **big data processing (Spark/Hadoop)**
- S3 = storage, EMR = compute
- wybór: **ETL/transform → EMR, SQL query → Athena**
