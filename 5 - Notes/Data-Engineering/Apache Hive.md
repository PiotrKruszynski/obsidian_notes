---
type: tool
aliases: ["Hive", "HiveQL", "Hive Metastore", "Beeline", "HiveServer2", "Hive vs Athena", "Hive vs HBase"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["[[PW HBD Apache Hadoop 2]]", "[[PW Projektowanie rozwiązań Big Data]]", "sesja LLM, Claude Fable 5.2"]
updated: 2026-12-18
---
# Apache Hive

> [!summary] W jednym zdaniu
> Hurtownia danych na Hadoopie: zapytania HiveQL (prawie SQL) na plikach w HDFS lub S3 są tłumaczone na joby MapReduce, Tez albo Spark, a opisy tabel leżą w Hive Metastore.

## Czym jest
- Narzędzie analityczne zbudowane w Facebooku, żeby osoby znające SQL mogły pracować na danych w Hadoopie bez pisania MapReduce w Javie.
- Nie jest bazą danych i nie wspiera relacji między tabelami.

## Do czego służy
- Raporty i analizy OLAP na dużych zbiorach, hurtownia danych na Hadoopie, prosty silnik ETL.
- Naturalny wybór, gdy dane leżą w Hadoopie, a zespół zna SQL.

## Jak działa
- **Metastore:** relacyjna baza z metadanymi tabel (lokalizacja, format, schemat, partycje). HCatalog udostępnia je innym narzędziom.
- **Wykonanie:** zapytanie HiveQL jest kompilowane i optymalizowane (Cost Based Optimizer), a potem wykonywane przez MapReduce, Tez lub Sparka z użyciem [[YARN]].
- **Dane:** pliki w [[HDFS]] (albo S3). Schema on read: schemat jest nakładany przy odczycie ([[Schema-on-write vs Schema-on-read]]).
- **Model danych:** baza, tabela, partycje (podkatalogi po wartości kolumny, szybsze zapytania), buckets (podział na próbki).
- **Typy tabel:** managed (Hive zarządza danymi i ich cyklem życia) i external (Hive tylko wskazuje istniejące pliki; DROP nie usuwa danych).
- **Dostęp:** CLI `hive`, Beeline przez HiveServer2 (JDBC, ODBC), Hue, Zeppelin, Spark.
- **Optymalizacja:** Tez zamiast MapReduce, format ORC, wektoryzacja, CBO, partycjonowanie i bucketing, filtrowanie jak najwcześniej, MAPJOIN.

## Kiedy nie
- Odpowiedź w milisekundach i operacje na pojedynczych rekordach: to praca dla [[Apache HBase]] albo bazy relacyjnej.

## Porównania
### Hive vs AWS Athena
| | Hive | [[Amazon Athena]] |
|---|---|---|
| Model | oprogramowanie na własnym klastrze Hadoop lub EMR | serverless usługa AWS |
| Silnik | MapReduce, Tez, Spark | Trino i Presto ([[Trino]]) |
| Dane | HDFS lub S3 | S3 |
| Metadane | Hive Metastore | Glue Data Catalog, zgodny z Hive Metastore |
| Koszt | działający klaster | opłata za przeskanowane dane |
| Charakter | wsadowy, ciężkie transformacje i ETL | interaktywne zapytania ad hoc |
| Wspólne | SQL na plikach, schema on read, tabele zewnętrzne, partycje, DDL w stylu Hive (`CREATE EXTERNAL TABLE`, `MSCK REPAIR TABLE`) | |

### Hive vs HBase
| | Hive | [[Apache HBase]] |
|---|---|---|
| Czym jest | silnik SQL do analityki | baza NoSQL typu wide-column |
| Dostęp | skany całych zbiorów, wsadowo | losowy odczyt i zapis po kluczu wiersza, niskie opóźnienia |
| Język | HiveQL | API, shell; SQL dopiero przez Phoenix |
| Obciążenie | OLAP | operacyjne, duży ruch zapisów |
| Aktualizacje | ograniczone | naturalne, z wersjonowaniem komórek |

Narzędzia się uzupełniają: Hive potrafi odpytywać tabele HBase.

### Hive vs Pig
Pig (Yahoo) ma własny proceduralny język Pig Latin i jest dla programistów. Hive jest deklaratywny i dla analityków.

## Na egzaminie
- Czym jest, do czego służy i jak działa Apache Hive?
- Porównaj Hive z: AWS Athena, HBase, Spark ([[Apache Spark#Spark vs Hive]]).

## Źródła
- [[PW HBD Apache Hadoop 2]] (07 - Apache Hive), lab z Atheny w [[PW Projektowanie rozwiązań Big Data]]
- kolumna Athena w tabeli: sesja LLM, Claude Fable 5.2
