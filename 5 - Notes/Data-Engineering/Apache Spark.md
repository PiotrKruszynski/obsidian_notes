---
type: tool
aliases: ["Spark", "PySpark", "RDD", "Spark DataFrame", "Structured Streaming", "Spark Structured Streaming", "Spark SQL", "DataFrame", "Dataset", "DStream", "Spark vs Pandas", "Spark vs Hadoop", "SparkSession"]
domain: data-engineering
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW HBD Apache Spark]]", "[[PW Wprowadzenie do technologii Big Data]]", "[[PW HBD Apache Hadoop 1]]", "sesja LLM, Claude Fable 5.2", "sesja LLM, Claude Opus 5.5"]
updated: 2026-12-19
---
# Apache Spark

> [!summary] W jednym zdaniu
> Zunifikowany silnik analityczny do przetwarzania dużych danych na klastrze: liczy głównie w pamięci, obsługuje batch i streaming, ma API w Scali, Javie, Pythonie, R i SQL.

## Czym jest
- Projekt open source (Apache), napisany w Scali. Powstał w 2009 na UC Berkeley (Matei Zaharia), w Apache od 2013, Spark 1.0 w 2014.
- Moduły: Spark Core (RDD), Spark SQL (DataFrame, Dataset), Structured Streaming, MLlib, GraphX.

## Do czego służy
- ETL i analityka wsadowa na dużych zbiorach ([[ETL]]), zapytania SQL, przetwarzanie strumieni, uczenie maszynowe (Spark ML).
- Najlepszy tam, gdzie MapReduce był najsłabszy: algorytmy iteracyjne, które wielokrotnie czytają te same dane.

## Jak działa
- **Driver:** proces JVM ze SparkContext (od 2.0 opakowany w SparkSession). Trzyma stan aplikacji, planuje pracę i rozdziela ją na executory.
- **Executory:** procesy JVM na węzłach, wykonują taski i odsyłają wyniki.
- **Cluster manager:** przydziela zasoby. Opcje: [[YARN]], Kubernetes, Mesos, standalone.
- **Leniwe wykonanie:** transformacje (map, filter, join) tylko budują graf DAG (lineage). Dopiero akcja (count, collect, save) uruchamia obliczenia.
- **Job, stage, task:** akcja tworzy job, granice stage wyznacza shuffle, a każdy stage to taski, po jednym na partycję.
- **Shuffle:** redystrybucja danych między partycjami, najdroższa operacja. Wywołują ją repartition, agregacje i join (zależności szerokie). coalesce tylko zmniejsza liczbę partycji, sklejając istniejące, więc domyślnie shuffle'a nie robi (zależność wąska).
- **Pamięć:** cache i persist trzymają wynik w pamięci lub na dysku (MEMORY_ONLY, MEMORY_AND_DISK, DISK_ONLY).
- **Odporność:** utraconą partycję Spark odtwarza z lineage.
- **PySpark:** kod Pythona steruje JVM przez Py4J, a na executorach działają procesy Pythona.
- **Strojenie:** partycje około 128 MB, `spark.sql.shuffle.partitions`, `spark.default.parallelism`. Executor z około 5 rdzeniami i do 64 GB pamięci. Lekko za dużo partycji jest lepsze niż za mało.

## Abstrakcje danych
| | RDD | DataFrame | Dataset |
|---|---|---|---|
| Od wersji | 1.0 | 1.3 | 1.6 |
| Co to | niemutowalna rozproszona kolekcja rekordów | tabela: wiersze z nazwanymi kolumnami i schematem | silnie typowany zbiór obiektów |
| Schemat | brak | tak | tak, sprawdzany przy kompilacji |
| Optymalizacja | brak, robisz ją sam | Catalyst Optimizer | Catalyst Optimizer |
| Języki | Scala, Java, Python, R | Scala, Java, Python, R | tylko Scala i Java |
| Operacje | funkcyjne (map, reduceByKey) | relacyjne (select, where, groupBy), SQL | funkcyjne i relacyjne |
| Wydajność w Pythonie | słaba (serializacja) | taka sama jak w Scali | nie dotyczy |

RDD: Resilient (odtwarzany z lineage), Distributed, Dataset; leniwy, niemutowalny, cache'owalny. DataFrame i Dataset są zbudowane na RDD. W starym Spark Streaming strumień to DStream, czyli sekwencja RDD.

## Structured Streaming
- Zbudowany na Spark SQL: napływający strumień jest traktowany jak tabela, do której dopisywane są wiersze. To samo API DataFrame co w batchu.
- Tryby wyjścia: complete (cała tabela wyniku), append (tylko nowe wiersze), update (tylko zmienione).
- Checkpointing zapisuje metadane i stan agregatów na dysk, co daje odporność na awarie.
- Operacje oknowe: długość okna i krok.
- Wykonanie w micro-batchach. Starszy Spark Streaming (DStream) dzielił strumień na kilkusekundowe batche RDD.

## Porównania
### Spark vs Hadoop MapReduce
| | Hadoop MapReduce | Spark |
|---|---|---|
| Zakres | szeroki projekt (HDFS, YARN, MR) | tylko przetwarzanie danych |
| Model | tylko map i reduce | RDD, DataFrame, wiele transformacji |
| Dane pośrednie | każdy krok zapisywany na dysk | głównie w pamięci |
| API | głównie Java | Java, Python, Scala, R, SQL |
| Tryb | tylko wsadowy | wsadowy i strumieniowy |
| Iteracje | wolne (ciągłe czytanie z dysku) | szybkie po pierwszym wczytaniu do RAM |

Spark nie zastępuje Hadoopa: często działa na [[YARN]] i czyta z [[HDFS]].

### Spark vs Pandas
| | Pandas | Spark |
|---|---|---|
| Gdzie liczy | jedna maszyna, jeden proces | klaster, wiele executorów |
| Limit danych | RAM jednej maszyny | dane większe niż RAM, partycje |
| Wykonanie | natychmiastowe (eager) | leniwe, z optymalizatorem |
| Odporność na awarie | brak | lineage, ponowienie tasków |
| Narzut | minimalny, szybki start | start sesji, shuffle; dla małych danych wolniejszy |
| API | bogate, wygodne do eksploracji | DataFrame, SQL; jest też pandas API on Spark |

Reguła: dane mieszczą się w RAM, bierz Pandas. Nie mieszczą się albo job ma działać na klastrze cyklicznie, bierz Spark.

### Spark vs Hive
| | [[Apache Hive]] | Spark |
|---|---|---|
| Czym jest | hurtownia SQL na Hadoopie | ogólny silnik obliczeń |
| Interfejs | HiveQL | API w 4 językach i SQL |
| Silnik | MapReduce, Tez (albo Spark) | własny, w pamięci |
| Zastosowanie | raporty i analityka wsadowa dla osób znających SQL | ETL, streaming, ML, SQL |
| Metadane | Hive Metastore | korzysta z Hive Metastore lub własnego katalogu |

### Spark vs AWS Glue
| | Spark | [[AWS Glue]] |
|---|---|---|
| Czym jest | silnik, który uruchamiasz sam (EMR, Kubernetes, Databricks) | serverless usługa AWS, która uruchamia joby Sparka |
| Infrastruktura | zarządzasz klastrem | brak klastra, płacisz za czas joba (DPU) |
| Kontrola | pełna: wersja, konfiguracja, biblioteki | ograniczona |
| Dodatki | cały ekosystem Sparka | Data Catalog, crawlery, bookmarki, DynamicFrame |
| Kiedy | duże, strojone lub długie obliczenia, streaming | typowy batch ETL na S3 bez utrzymywania klastra |

## Na egzaminie
- Czym jest, do czego służy i jak działa Apache Spark?
- Opisz i porównaj abstrakcje danych w Apache Spark.
- Porównaj Spark z: Hadoop, Hive, Pandas, AWS Glue.
- Porównaj Apache Kafka i Spark Structured Streaming ([[Apache Kafka#Kafka vs Spark Structured Streaming]]).

## Recepty
- [[Uruchom aplikację PySpark przez spark-submit]]
- [[Uruchom job PySpark na EMR przez add-steps]]

## Źródła
- [[PW HBD Apache Spark]] (day1-day3), [[PW Wprowadzenie do technologii Big Data]], [[PW HBD Apache Hadoop 1]] (05 - MapReduce)
- tabele Spark vs Pandas, vs Hive i vs Glue: sesja LLM, Claude Fable 5.2 na podstawie pojęć z zajęć

## Wcześniejsze notatki (zrzuty z zajęć)

![[Pasted image 20260612000751.png]]

Hadoop

● szeroki projekt z

wieloma elementami

● tylko map i reduce

● każdy krok zapisywany

na dysku

● główne API tylko w Javie

● tylko przetwarzanie

wsadowe

Spark

● tylko przetwarzanie

danych

● RDD i wiele transformat

● przetwarzanie głównie w

pamięci

● Java, Python, Scala, R

● przetwarzanie wsadowe

i strumieniowe

![[Pasted image 20260612001127.png]]

![[Pasted image 20260612144444.png]]

![[Pasted image 20260612152457.png]]
