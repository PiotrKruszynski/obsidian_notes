---
type: tool
aliases: ["Amazon Glue", "Glue", "Glue Data Catalog", "Glue crawler"]
domain: aws
tags: ["aws", "pw-bigdata", "saa-c03"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Projektowanie rozwiązań Big Data]]"]
updated: 2026-12-18
created: 2026-06-09
---
# AWS Glue

> [!summary] W jednym zdaniu
> Serverless usługa AWS do integracji danych: uruchamia joby [[ETL]] na Sparku bez zarządzania klastrem i prowadzi centralny katalog metadanych (Glue Data Catalog).

## Na egzamin PW
**Czym jest.** Zestaw: Data Catalog, crawlery, joby ETL (Spark albo Python shell), wyzwalacze i workflow, narzędzia wizualne (Glue Studio, DataBrew).

**Do czego służy.** Wsadowy ETL w jeziorze danych (np. konwersja JSON do Parquet), utrzymanie schematów tabel dla Atheny, EMR i Redshift Spectrum, proste potoki bez własnego klastra.

**Jak działa.**
- **Crawler** przegląda dane w S3, wykrywa schemat i zapisuje tabele w **Data Catalog** ([[Data catalog]]).
- **Job** to skrypt PySpark uruchamiany na zasobach przydzielanych na czas wykonania; płaci się za czas pracy (jednostki DPU). Glue dodaje do Sparka `DynamicFrame` i `GlueContext`.
- **Bookmarki** pamiętają, co już przetworzono, więc kolejne uruchomienie bierze tylko nowe dane.
- Joby uruchamia harmonogram, zdarzenie albo workflow.

**Kiedy nie.** Pełna kontrola nad wersją i konfiguracją Sparka, bardzo długie lub strojone obliczenia: [[Amazon EMR]]. Orkiestracja wielu systemów: [[Apache Airflow]].

**Z labu.** [[Skonwertuj JSON do Parquet w AWS Glue]].

**Porównanie ze Sparkiem:** [[Apache Spark#Spark vs AWS Glue]].

Pytania: czym jest, do czego służy i jak działa AWS Glue; porównaj Apache Spark i AWS Glue.

## Szczegóły (notatki do SAA-C03)

>[!Definition]
>- Glue → **serverless batch [[ETL]] service + [[Data catalog|Data Catalog]]**
>- przetwarza dane (extract → transform → load) bez zarządzania infra
>- centralny **Data Catalog (metadata)** dla S3 (Athena, Redshift, EMR)
>- oparty o **Apache Spark**
>- automatyczne wykrywanie schematu (**crawlers**)
>- use case: **data lake ETL, schema management**
>- nie w czasie rzeczywistym, nie dla HPC

# Mental model
`Dane w S3 → Glue crawler tworzy schema → Glue job (Spark) przetwarza → zapis do S3/Redshift`
- catalog = metadata (tables, schema)  
- job = transformacja danych  
- crawler = discovery schema  

**Use case**: ETL pipelines, przygotowanie danych pod Athena/Redshift

![[Pasted image 20260416134250.png]]
# Core features

### Glue Data Catalog -> - **control plane dla danych**
Wspólna warstwa metadanych — opisuje gdzie i w jakiej strukturze znajdują się twoje dane. Przechowuje schematy z różnych źródeł (S3, RDS, Redshift) i umożliwia łatwe odnajdywanie danych. Używany przez Athena, EMR i Redshift Spectrum.
Credential Vending -> to mechanizm, w którym system (np. Athena / EMR) **dynamicznie dostarcza tymczasowe credentials (IAM)** do dostępu do danych.

### Glue Job
Zadanie ETL przetwarzające dane **wsadowo** (batch). Piszesz skrypt Python/Spark, Glue go wykonuje na zarządzanym klastrze.

### Glue Bookmarks
Zapamiętuje gdzie ostatnio Glue skończył przetwarzanie — przy kolejnym uruchomieniu kontynuuje od tego miejsca. Zapobiega ponownemu przetwarzaniu starych danych.

### Glue DataBrew
Wizualne narzędzie do przygotowywania danych **bez kodowania** — drag-and-drop. Transformacje zapisywane jako **recipes** (przepisy) — wielokrotnego użytku, wersjonowane, współdzielone z zespołem. Wbudowany **data profiling** — statystyki kolumn, wartości null, rozkłady, wykrywanie anomalii. Idealne dla analityków i biznesu, nie tylko inżynierów.
![[Pasted image 20260416141018.png|800]]
### Glue Studio
Graficzny interfejs (GUI) do tworzenia i zarządzania Glue jobami **bez pisania kodu**. Generuje pod spodem skrypty Spark — skierowany do data engineerów.
### Glue Streaming ETL
Przetwarzanie danych **w czasie rzeczywistym** zamiast w partiach. Zbudowany na **Apache Spark Streaming**. Kompatybilny z Kinesis Data Streams, [[Apache Kafka|Kafka]] i MSK.


# How it works
`S3 → crawler → schema in catalog → Glue job → transform → output`
- [[Schema-on-write vs Schema-on-read|schema-on-read]]  
- Spark job przetwarza dane  
- wynik trafia do S3 / warehouse  
# Comparison

| Feature | Glue | EMR |
|--------|------|-----|
| Type | serverless ETL | cluster processing |
| Infra | none | EC2/serverless |
| Control | low | high |
| Use case | pipelines | custom processing |

# Exam traps
- ❌ Glue = database → NIE (metadata + ETL)
- ❌ tylko ETL → NIE (też Data Catalog)
- ❌ wymaga cluster → NIE (serverless)
- ❌ zastępuje Athena → NIE (współpracuje)
- ❌ crawler zmienia dane → NIE (tylko schema)

# TL;DR
- Glue = **ETL + metadata (Data Catalog)**
- crawler → schema, job → transform
- wybór: **pipeline → Glue, heavy compute → EMR**



![[Pasted image 20260228143223.png]]

how to convert data into [[Parquet]] format (kolumny)

![[Pasted image 20260228143333.png]]
