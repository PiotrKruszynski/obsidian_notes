---
type: tool
aliases: ["Hadoop", "ekosystem Hadoop", "Hadoop vs RDBMS"]
domain: data-engineering
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW HBD Apache Hadoop 1]]", "[[PW Wprowadzenie do technologii Big Data]]", "sesja LLM, Claude Fable 5.2"]
updated: 2026-12-18
created: 2026-06-09
---
# Apache Hadoop

> [!summary] W jednym zdaniu
> Otwarty framework do rozproszonego składowania ([[HDFS]]) i wsadowego przetwarzania ([[MapReduce]] na [[YARN]]) dużych zbiorów danych na klastrze zwykłych serwerów.

## Czym jest
- Projekt open source w Javie. Doug Cutting zaimplementował w nim idee z publikacji Google: Google File System (2003) i MapReduce (2004). Wyodrębniony z projektu Nutch w 2006, projekt najwyższego poziomu Apache od 2008.
- Cztery części: biblioteki bazowe, [[HDFS]], [[YARN]], [[MapReduce]].
- Nazwa bywa synonimem całej rodziny narzędzi: [[Apache Hive]], [[Apache HBase]], Pig, Oozie, Sqoop, Flume, [[Apache Spark]], [[Apache Kafka]], [[Apache NiFi]].
- Dystrybucje (Cloudera CDH, Hortonworks HDP, MapR) pilnują zgodności wersji i dają narzędzia do zarządzania klastrem. Ceną jest uzależnienie od dostawcy.

## Do czego służy
- Składowanie i wsadowe przetwarzanie bardzo dużych, głównie nieustrukturyzowanych danych (mało dużych plików).
- Podstawa data lake drugiej generacji ([[Data Lake]]).
- Skaluje się liniowo na zwykłych serwerach, a awarie obsługuje oprogramowanie, nie sprzęt.

## Jak działa
- **Składowanie:** [[HDFS]] dzieli plik na bloki 128 MB i replikuje je na węzłach DataNode. Metadane trzyma NameNode.
- **Zasoby:** [[YARN]] przydziela aplikacjom kontenery (CPU, RAM) na węzłach klastra.
- **Obliczenia:** [[MapReduce]] wysyła kod do danych (data locality): map, potem shuffle i sort, potem reduce. Każdy krok zapisuje wynik na dysk.
- **Awaria:** zadanie z utraconego węzła jest wznawiane na innym, a brakujące repliki bloków są odtwarzane.

## Kiedy nie
- Przetwarzanie w czasie rzeczywistym (Hadoop jest wsadowy).
- Zamiennik relacyjnej bazy albo hurtowni.
- Małe dane: 40-80% jobów MapReduce u klientów Cloudery miało wejście do 1 GB, a wtedy jeden węzeł bywa szybszy.
- Dużo małych plików.
- Brak wbudowanych zabezpieczeń, trzeba integrować systemy zewnętrzne.

## Porównania
### Hadoop vs relacyjne bazy danych
| | Hadoop | Relacyjna baza danych |
|---|---|---|
| Dane | dowolne pliki, schemat przy odczycie | ustrukturyzowane, schemat przy zapisie |
| Skalowanie | horyzontalne, tani sprzęt | głównie wertykalne |
| Praca | wsadowa, na całych zbiorach | transakcje na pojedynczych rekordach, indeksy |
| Opóźnienie | minuty i godziny | milisekundy |
| Transakcje | brak ACID | ACID |
| Zapis | raz zapisz, wiele razy czytaj | odczyt i modyfikacja rekordów |
| Dostęp | Java i MapReduce, SQL przez [[Apache Hive]] | SQL |

Wniosek z wykładu: Hadoop nie zastępuje bazy relacyjnej ani hurtowni, choć bywa używany w BI. Zobacz też [[OLTP vs OLAP]].

### Hadoop vs Spark
Tabela w [[Apache Spark#Spark vs Hadoop MapReduce]].

## Na egzaminie
- Czym jest, do czego służy i jak działa Apache Hadoop?
- Porównaj Apache Hadoop i relacyjne bazy danych.
- Porównaj Apache Spark i Apache Hadoop.

## Źródła
- [[PW HBD Apache Hadoop 1]] (prezentacje 01-05), [[PW Wprowadzenie do technologii Big Data]]
- wiersze tabeli porównawczej o opóźnieniach i transakcjach: sesja LLM, Claude Fable 5.2

## Wcześniejsze notatki

>[! Definition ]
>**Hadoop** = **batch processing** + **distributed storage** [[HDFS]]
> - Skalowanie poziome → tanie maszyny zamiast jednego dużego serwera
> - Obliczenia blisko danych (data locality)
> - High latency, high throughput → NIE do real-time
> - Core: [[HDFS]] + [[YARN]] + [[MapReduce]]
> - Dziś często zastępowany przez [[Apache Spark|Spark]] / cloud-native (_S3 + EMR / Glue_)

![[Pasted image 20260612000446.png]]

![[Pasted image 20260612000503.png]]

![[Pasted image 20260612000609.png]]

![[Pasted image 20260612000645.png]]




# Mental model 
> ** przenosisz compute do danych** -> wysyłam kod (kilka KB) do node’a z dannymi
- dane są **rozbite na bloki i rozproszone po node’ach**
- job jest wysyłany do node’ów → każdy liczy lokalnie
- wynik składany na końcu
👉 efekt: skalowanie poziome + mniej network bottleneck

# Architektura (core komponenty)

### 1. HDFS (storage layer)
- **block storage** (po 128MB)**
- każdy blok ma **replikację** (domyślnie **x3**) → fault tolerance
- role:
    - **NameNode** → metadata (gdzie są dane)
    - **DataNodes** → trzymają dane

👉 właściwości:
- write-once, read-many
- zoptymalizowane pod **duże pliki (TB/PB)**
- HDFS trzyma wszystko -> schema-free
---

### 2. MapReduce (compute layer)
- model przetwarzania:
    - **Map → Shuffle → Reduce**
- działa równolegle na wielu node’ach
👉 problem:
- wolny (disk-based, batch)
- skomplikowany dla devów

---
### 3. YARN (resource manager)
- zarządza:
    - CPU
    - memory
    - scheduling jobów -> przypisuje task do node’a z danymi
kto, gdzie może liczyć
scheduler

---
# Jak to działa (flow)
1. wrzucasz dane do HDFS
2. Hadoop dzieli je na bloki
3. MapReduce uruchamia joby na node’ach
4. każdy node liczy lokalnie
5. wyniki są agregowane

---
# Core właściwości (egzaminowe)
- **horizontal scalability** (dodajesz node’y)
- **fault tolerance** (replication)
- **data locality**
- **batch processing**
- działa na **commodity hardware**

---
# Ekosystem Hadoop (ważne)
- **Hive** → SQL na Hadoop
- **HBase** → NoSQL (column store)
- **Pig** → data pipelines
- **Spark** → nowy engine (ważne!)

---
# Use cases
- [[ETL]] (duże batch joby)
- log processing
- data lake (historycznie)
- archiwizacja danych

---
# Dlaczego Hadoop powstał (principle)

Problem:
- dane rosną szybciej niż pojedyncze maszyny
Rozwiązanie:
- zamiast **scale up (większy serwer)** → **scale out (więcej serwerów)**

---
# Wady (bardzo ważne — real world)
- ❌ **wysoka latencja (batch)**
- ❌ **MapReduce trudny w użyciu**
- ❌ **duża złożoność operacyjna (cluster management)**
- ❌ **disk-based → wolny vs RAM**

👉 dlatego:
- Spark → in-memory
- Databricks → managed platform

---
# Hadoop vs Spark / Databricks (intuicja)

- Hadoop = **infrastructure + system**
- Spark = **engine (szybszy compute)**
- Databricks = **platform (managed Spark + ecosystem)**

👉 mental shortcut:
> Hadoop = “DIY big data cluster”  
> Databricks = “managed big data platform”

---
# Kiedy używasz Hadoop (dziś)
- legacy systemy
- bardzo tanie storage + batch
- on-prem big data

👉 w cloud:
- zamiast Hadoop → **EMR / Databricks / Spark**

---
# TL;DR
- Hadoop = **HDFS + MapReduce + YARN**
- działa na **klastrze**
- **przetwarzanie blisko danych**
- **fault tolerance przez replikację**
- **batch → wolny → wypierany przez Spark**

Hadoop zajecia 2

docs
[https://tinyurl.com/pw-hadoop-03](https://tinyurl.com/pw-hadoop-03 "https://tinyurl.com/pw-hadoop-03")
