---
type: concept
aliases: ["Map Reduce", "map reduce", "Hadoop MapReduce", "map shuffle reduce", "Hadoop Streaming", "wordcount"]
domain: data-engineering
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW HBD Apache Hadoop 1]]", "[[PW Wprowadzenie do technologii Big Data]]"]
moje_slowami: false
updated: 2026-12-18
created: 2026-06-09
---
# MapReduce

> [!summary] W jednym zdaniu
> Model programowania rozproszonego: funkcja map zamienia rekordy na pary klucz-wartość, system grupuje je po kluczu (shuffle), a funkcja reduce agreguje każdą grupę.

## Czym jest
- Paradygmat rozpowszechniony przez Google (publikacja z 2004), wzorowany na funkcjach map i reduce z programowania funkcyjnego. Hadoop MapReduce to jego najpopularniejsza implementacja i domyślny sposób przetwarzania w Hadoopie.

## Jak działa
- **Wejście** jest dzielone na splity, każdy trafia do osobnego mappera.
- **Map:** record reader, map, combiner (lokalna wstępna agregacja), partitioner (który reducer dostanie klucz).
- **Shuffle i sort:** pary są przesyłane po sieci do reducerów i sortowane po kluczu.
- **Reduce:** reducer dostaje klucz z listą wartości i zapisuje wynik (output format).
- Mappery nie komunikują się z mapperami ani reducery z reducerami.
- Kod jedzie do danych, po sieci idą tylko wyniki do redukcji. Job dzieli się na niezależne taski, a nieudany task jest wznawiany na innej maszynie.
- Przykład wordcount: map emituje (słowo, 1), reduce sumuje jedynki dla słowa.
- **Hadoop Streaming** pozwala pisać mapper i reducer w dowolnym języku (Python, Ruby) przez stdin i stdout.

## Do czego służy
- Przetwarzanie wsadowe bardzo dużych danych przy małej ilości RAM, dla algorytmów o małej liczbie iteracji.
- Do pracy w pamięci lepszy jest [[Apache Spark]], do strumieni [[Apache Kafka]], Spark Structured Streaming albo Flink.

## Optymalizacja
- Lokalność danych, faza combiner, kompresja danych, konfiguracja JVM i klastra.

## Na egzaminie
- Część odpowiedzi na: jak działa Apache Hadoop; porównaj Spark i Hadoop ([[Apache Spark#Spark vs Hadoop MapReduce]]).

## Źródła
- [[PW HBD Apache Hadoop 1]] (05 - MapReduce), [[PW Wprowadzenie do technologii Big Data]]
