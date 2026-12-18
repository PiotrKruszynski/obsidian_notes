---
type: map
aliases: ["Mapa Data Engineering", "MOC Data Engineering", "MOC Big Data", "mapa Big Data"]
domain: data-engineering
tags: ["pw-bigdata"]
status: ok
sources: []
updated: 2026-12-18
---
# 00 Mapa Data Engineering

Pojęcia i narzędzia w kolejności nauki. Lista pytań egzaminu z odpowiedziami: [[00 Egzamin końcowy PW - mapa pytań]].

## 1. Podstawy
- [[Big Data]] - definicja, 3V i 6V, Big Data a HPC
- [[Batch vs stream processing]] - dwa tryby przetwarzania i ich atrybuty jakości
- [[Quality attributes of Big Data systems]] - skalowanie, dostępność, opóźnienia, awarie, replikacja
- [[OLTP vs OLAP]] - bazy operacyjne a hurtownie, zapis wierszowy a kolumnowy
- [[Cloud service models]] - IaaS, PaaS, FaaS, SaaS

## 2. Architektury danych
- [[Data warehouse]], [[Data Lake]], [[Data lakehouse]] - trzy generacje
- [[Lambda vs Kappa architecture]]
- [[Data Mesh]]
- [[Data platform]] - przepływ i wymagania
- [[Medallion architecture]], [[Schema-on-write vs Schema-on-read]]

## 3. Przechowywanie
- [[Block vs file vs object storage]], [[HDFS]], [[Amazon S3]]
- [[Data file formats]], [[Parquet]], [[Open table formats]]
- [[Data catalog]], [[Data lineage]]

## 4. Przetwarzanie wsadowe
- [[ETL]], [[Change Data Capture]]
- [[Apache Hadoop]], [[YARN]], [[MapReduce]]
- [[Apache Spark]]
- [[Apache Hive]], [[Trino]], [[Amazon Athena]]
- [[AWS Glue]], [[Amazon EMR]], [[dbt]]
- [[Apache Airflow]] - orkiestracja

## 5. Strumienie i integracja
- [[Apache Kafka]], [[Kinesis Data Streams]]
- [[Apache NiFi]]
- [[AWS Lambda]]

## 6. Bazy danych
- [[NoSQL]] - klasyfikacja, CAP, SQL vs NoSQL
- [[Cassandra database]], [[MongoDB]], [[Apache HBase]], [[Amazon DynamoDB]]
- [[Amazon Redshift]], [[Snowflake]]
- Fundamenty: [[Transakcje i ACID]], [[Normalizacja vs Denormalizacja]], [[Kiedy SQL, kiedy NoSQL]], [[indepotensy|idempotencja]]

## 7. Infrastruktura
- [[docker]], [[Kubernetes]], [[Infrastructure as Code]]

## 8. Uczenie maszynowe
- [[Machine learning]], [[Regression metrics]], [[Classification metrics]], [[k-means]]
- [[Multilayer perceptron]], [[Neural network training]], [[Convolutional neural network]], [[Recurrent neural network and LSTM]], [[Transfer learning]], [[Text vectorization]], [[Deep learning vs classical machine learning]]
- [[TensorFlow]], [[Amazon SageMaker]], [[Python w pracy z danymi]]

## 9. Egzamin
- [[00 Egzamin końcowy PW - mapa pytań]], [[Egzamin PW - pytania problemowe]], [[Egzamin PW - pytania problemowe ML]]

## Źródła
[[PW Wprowadzenie do technologii Big Data]], [[PW Programowanie zorientowane na dane]], [[PW Chmury obliczeniowe CBD]], [[PW HBD Apache Hadoop 1]], [[PW HBD Apache Hadoop 2]], [[PW HBD Apache Spark]], [[PW Wprowadzenie do baz NoSQL]], [[PW Pozyskiwanie danych i przetwarzanie strumieniowe]], [[PW Projektowanie rozwiązań Big Data]], [[PW Uczenie maszynowe w rozwiązaniach Big Data]], [[PW Studium przypadku]], [[PW Egzamin końcowy]]

## Braki
Pojęcia, które padają w materiałach i nie mają jeszcze własnej notatki: partycjonowanie i shuffle (dziś w [[Apache Spark]]), Apache Flink, Apache Pig, ZooKeeper, bazy wektorowe i RAG (dziś w [[Data platform]]), kNN, SVM, drzewa decyzyjne, las losowy, boosting, model aktora, anonimizacja danych.
