---
type: tool
aliases: ["Redshift", "AWS Redshift", "Redshift Spectrum", "hurtownia Redshift"]
domain: aws
tags: ["aws", "pw-bigdata", "saa-c03"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Projektowanie rozwiązań Big Data]]"]
updated: 2026-12-18
created: 2026-06-09
---
# Amazon Redshift

> [!summary] W jednym zdaniu
> Zarządzana hurtownia danych AWS: kolumnowa baza MPP z interfejsem SQL, która rozdziela zapytanie analityczne na wiele węzłów.

## Na egzamin PW
**Czym jest.** [[Data warehouse]] w chmurze, zgodna składniowo z PostgreSQL. Wersje: klaster z węzłami albo Redshift Serverless.

**Do czego służy.** Raporty i BI na dużych, ustrukturyzowanych danych, złożone agregacje i złączenia ([[OLTP vs OLAP]]). Nie do obsługi transakcji aplikacji.

**Jak działa.**
- **Leader node** przyjmuje zapytanie, buduje plan i rozsyła go do **compute nodes**, które liczą równolegle i odsyłają wyniki częściowe (architektura MPP).
- **Zapis kolumnowy** z kompresją: zapytanie czyta tylko potrzebne kolumny.
- **Klucz dystrybucji** decyduje, na którym węźle leży wiersz, a **klucz sortowania** pozwala pomijać bloki danych.
- Dane ładuje się wsadowo poleceniem `COPY` z S3. **Redshift Spectrum** odpytuje pliki w S3 bez ładowania, korzystając z Glue Data Catalog.

**Miejsce w pipeline.** Cel procesu [[ETL]] albo ELT (transformacje w hurtowni, np. [[dbt]]); źródło dla QuickSight.

Pytanie: czym jest, do czego służy i jak działa Amazon Redshift. Przydatny też w: porównaj bazy operacyjne i hurtownie danych; porównaj Data Lake i Data Warehouse.

## Szczegóły (notatki do SAA-C03)

>[!Definition]
>- Redshift → **managed [[Data warehouse|data warehouse]] ([[OLTP vs OLAP|OLAP]])** online _analytical processing_
>- kolumnowa baza danych (**columnar storage**) → szybkie analizy
>- zapytania SQL na dużych datasetach (PB scale)
>- **MPP (Massively Parallel Processing)**
>- integracja z S3 (COPY / UNLOAD, Redshift Spectrum) ale można z DynamoDB,Kinesis, DataLake i innymi bazami
>- use case: **BI, analytics, reporting**
>- _Redshift Serverless_ -> bez klastra → płacisz za użycie, nie za infrastrukturę
>- _Redshift ML_ to build and train ML models

**Use case**: dashboards, reporting, complex aggregations
# Mental model
`Dane ładowane do Redshift → rozproszone na nodes → query wykonywane równolegle → szybki wynik`
- columnar → czyta tylko potrzebne kolumny  
- MPP → wiele nodes liczy jednocześnie  
- zoptymalizowany pod **read-heavy workloads**  
# Core features
- node types:
  - **RA3 (managed storage)** → compute + storage separated
- scaling:
  - resize cluster / concurrency scaling
- loading:
  - **COPY from S3 (fast, parallel)**
- query:
  - standard SQL (PostgreSQL-like)
- Spectrum:
  - query S3 without loading
- compression + encoding (auto)
# How it works
`S3 → COPY → Redshift tables → distributed across nodes → query (MPP)`

- data shardowane między nodes  
- leader node planuje query  
- compute nodes wykonują  
# Loading data into Redshift

_Amazon Kinesis Data Firehose_ - w przypadku strumieniowania Firehose dostarcza bezpośrednio poleceniem COPY 
COPY z S3 - najczęściej, wydajna
_Spectrum_ - można analizować bezpośrednio w S3 , a następnie zapisać wyniki do tabel Redshift - to tzw. external tables
_Federated Query / Data API_ - pozwala na ładowanie danych z zewnętrznych baz (np. RDS poprzez zapytania SQL)
_INSERT z innego źródła_ - klasyczne zapytania INSERT

# Enhanced VPC Routing
umożliwia niewchodzenie w internet, wszystko po VPC miedzy S3 a Redshift (COPY / UNLOAD itd.)

# Comparison

| Feature | Redshift | Athena |
|--------|----------|--------|
| Model | warehouse | query engine |
| Storage | internal | S3 |
| Performance | high | medium |
| Cost | cluster-based | per query |
| Use case | постоян analytics | ad-hoc |
# Exam traps
- ❌ Redshift = OLTP → NIE (OLAP only)
- ❌ dane w S3 zawsze trzeba ładować → NIE (Spectrum)
- ❌ scaling = instant → NIE (resize time)
- ❌ dobre dla małych zapytań → NIE (overkill)
- ❌ brak parallelism → NIE (MPP core feature)

# TL;DR
- Redshift = **fast OLAP warehouse**
- columnar + MPP = high performance
- S3 integration → COPY / Spectrum
- wybór: **heavy analytics → Redshift, ad-hoc → Athena**
