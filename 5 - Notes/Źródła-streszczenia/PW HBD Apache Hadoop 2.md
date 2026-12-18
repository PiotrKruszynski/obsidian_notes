---
type: source
aliases: ["HBD Hadoop 2", "Hadoop 2 prezentacje"]
domain: zrodla
raw: ["~/projects/big-data-pw/Przetwarzanie Big Data za pomocą Apache Hadoop i Spark (HBD)/Apache Hadoop 2/", "[[2026-06-13 hadoop 2]]"]
przedmiot: Przetwarzanie Big Data za pomocą Apache Hadoop i Spark
tags: ["pw-bigdata"]
status: ok
sources: []
updated: 2026-12-18
---
# PW HBD Apache Hadoop 2

Pliki: `06 - Apache HBase.pdf` (73 slajdy), `07 - Apache Hive.pdf` (27), `08-Apache NiFi.pdf` (57). Własne notatki z tych zajęć: [[2026-06-13 hadoop 2]].

## O czym były zajęcia
- HBase: historia (Bigtable), cechy NoSQL, SQL a NoSQL, ACID i CAP, model danych, regiony, MemStore i HFile, kompaktowanie, splitting, snapshoty, hot spotting, HMaster i RegionServer, podobne bazy.
- Hive: czym jest i czym nie jest, model danych, typy tabel, Metastore, HiveServer2 i Beeline, HiveQL, typy danych, optymalizacja, Hive a Pig.
- NiFi: pojęcia, instalacja na EC2 w Dockerze, ćwiczenia NiFi z HBase oraz pobieranie z HTTP i zapis do HDFS (InvokeHTTP, RouteOnContent, PutHDFS, LogMessage).

## Nowe pojęcia
[[Apache HBase]], [[Apache Hive]], [[Apache NiFi]], [[Schema-on-write vs Schema-on-read]]

## Recepty
[[Podstawowe komendy HBase shell]], [[Podstawowe komendy Hive i Beeline]]

## Co mówi prowadzący inaczej niż wiki
- W tabeli "SQL vs NoSQL" NoSQL jest opisany jako "column oriented". Dotyczy to baz wide-column jak HBase; różnicę wobec formatów kolumnowych opisuje [[OLTP vs OLAP]].

## Do zrobienia
- Brak.
