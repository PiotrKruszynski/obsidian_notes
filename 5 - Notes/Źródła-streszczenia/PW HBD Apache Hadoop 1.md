---
type: source
aliases: ["HBD Hadoop 1", "Hadoop 1 prezentacje"]
domain: zrodla
raw: ~/projects/big-data-pw/Przetwarzanie Big Data za pomocą Apache Hadoop i Spark (HBD)/Apache Hadoop 1/
przedmiot: Przetwarzanie Big Data za pomocą Apache Hadoop i Spark
tags: ["pw-bigdata"]
status: ok
sources: []
updated: 2026-12-18
---
# PW HBD Apache Hadoop 1

Pliki: `01 - Wprowadzenie do Big Data.pdf`, `02 - Apache Hadoop - wprowadzenie.pdf`, `03 - Apache Hadoop Yarn.pdf`, `04 - Hadoop - HDFS.pdf`, `05 - MapReduce.pdf`.

## O czym były zajęcia
- Big Data: definicja, 4V, tempo wzrostu danych, zalety i wady, architektury (batch, Kappa, Lambda), Data Lake, dystrybucje (CDH, HDP, MapR).
- Hadoop: historia od Nutcha i publikacji Google, moduły, cechy, jakie problemy rozwiązuje, ekosystem.
- YARN: ResourceManager, NodeManager, Container, ApplicationMaster, schedulery FIFO, Capacity i Fair.
- HDFS: środowisko rozproszone, sieć jako wąskie gardło, replikacja, bloki 128 MB, cechy.
- MapReduce: fazy, komponenty, obsługa błędów, optymalizacja, Hadoop Streaming, MapReduce a Spark.

## Nowe pojęcia
[[Big Data]], [[Apache Hadoop]], [[YARN]], [[HDFS]], [[MapReduce]], [[Data Lake]], [[Lambda vs Kappa architecture]]

## Co mówi prowadzący inaczej niż wiki
- Slajd o blokach HDFS: mały plik "zajmie i tak 128 MB". W [[HDFS]] jest to opisane jako problem metadanych w NameNode, nie miejsca na dysku.
- Spark "nie jest następcą ani konkurencją" MapReduce, tylko rozwiązaniem tam, gdzie Hadoop sprawdzał się najgorzej (algorytmy iteracyjne).

## Do zrobienia
- Brak.
