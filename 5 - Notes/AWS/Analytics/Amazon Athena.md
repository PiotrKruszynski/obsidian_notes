---
type: tool
aliases: ["Athena", "AWS Athena"]
domain: aws
tags: ["aws", "big-data", "pw-bigdata", "saa-c03"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Projektowanie rozwiązań Big Data]]"]
updated: 2026-12-18
created: 2026-06-09
---
# Amazon Athena

> [!summary] W jednym zdaniu
> Serverless usługa AWS do interaktywnych zapytań SQL bezpośrednio na plikach w S3: nie ma klastra, płaci się za przeskanowane dane.

## Na egzamin PW
**Czym jest.** Silnik zapytań oparty na Trino i Presto ([[Trino]]), udostępniony jako usługa. Dane zostają w [[Amazon S3]], a opisy tabel w Glue Data Catalog ([[Data catalog]]).

**Do czego służy.** Analiza ad hoc danych w jeziorze danych, analiza logów, sprawdzanie jakości danych, źródło dla BI (QuickSight).

**Jak działa.**
- Definiujesz tabelę zewnętrzną (DDL w stylu Hive) wskazującą lokalizację w S3 i format plików: schemat jest nakładany przy odczycie ([[Schema-on-write vs Schema-on-read]]).
- Zapytanie SQL jest rozdzielane na wiele węzłów, które równolegle czytają pliki z S3. Wynik trafia do wskazanego bucketu.
- Opłata zależy od ilości przeskanowanych danych (na zajęciach: 5 USD za TB). Koszt i czas obniżają [[Parquet]] lub ORC, kompresja i partycjonowanie z filtrem po kolumnie partycji.

**Kiedy nie.** Transakcje i częste aktualizacje pojedynczych rekordów; ciężkie, długie transformacje (lepszy Spark na EMR albo Glue).

**Z labu.** [[Utwórz tabelę w Athenie na danych Parquet]].

**Porównanie z Hive:** [[Apache Hive#Hive vs AWS Athena]].

Pytania: czym jest, do czego służy i jak działa AWS Athena; porównaj Apache Hive i AWS Athena.

## Szczegóły (notatki do SAA-C03)

>[!Definition]
>- Athena → **serverless query engine (SQL on S3)**
>- zapytania SQL bez infrastruktury (no clusters)
>- działa bezpośrednio na danych w **S3 (data lake)**
>- billing: **per TB scanned**
>- wspiera formaty: CSV, JSON, **[[Parquet]], ORC (columnar)**
>- integracja z Glue [[Data catalog|Data Catalog]] (metadata)
>- use column data for cost-savings (less scan)
>- prefere bigger files (>128 MB) to minimize _overhead_
>- commonly use with [[Amazon Quicksight]] for reporting

**Use case:** Business Inteligence / analitics / reporting
when you want to analyze data in S3 using serverless SQL -> Athena

# Mental model
`Dane leżą w S3 → Athena czyta pliki → wykonuje SQL → zwraca wynik`
- brak [[ETL]] / load → query-in-place  
- koszt zależy od **ilości zeskanowanych danych**  
- [[Schema-on-write vs Schema-on-read|schema-on-read]] (definiujesz przy query)  
**Use case**: log analysis, ad-hoc queries, data lake analytics
# How it works
`S3 data → Athena query → scan files → return result → save output to S3`
- brak indeksów → full scan (chyba że partitioned)  
- schema definiowana w Glue  
- optymalizacja = format + partitioning  

# Comparison

| Feature | Athena | Redshift |
|--------|--------|----------|
| Model | query on S3 | data warehouse |
| Infra | none | cluster |
| Performance | lower | higher |
| Use case | ad-hoc | heavy analytics |
# Exam traps
- ❌ Athena = database → NIE (query engine)
- ❌ dane muszą być załadowane → NIE (query in place)
- ❌ koszt zależy od czasu → NIE (data scanned)
- ❌ CSV = optymalny format → NIE (Parquet lepszy)
- ❌ brak optymalizacji → NIE (partitioning kluczowe)

# TL;DR
- Athena = **SQL na S3 bez infra**
- koszt = **data scanned**
- optymalizacja: **Parquet + partitioning**


każde zapytanie w Athena to osobny request

#### **4. Convert to columnar (ETL step)** -> techniki na tańsze query
- compressing → Apache Parquet
- partitioning
- converting your data into columnar formats → Apache Parquet

👉 pełny pattern:
- raw data (JSON/CSV) → S3
- Glue / EMR → **transform → Parquet + partitioning**
- Athena → query

### **Anti-patterns**

❌ query na:
- CSV / JSON bez partitioning
    → full scan → $$$

❌ brak WHERE po partition key
→ Athena czyta wszystko

❌ małe pliki (small files problem)
→ overhead + wolniej
