---
type: source
aliases: ["Pozyskiwanie danych i przetwarzanie strumieniowe", "AirCheck Kraków"]
domain: zrodla
raw: ~/projects/big-data-pw/Pozyskiwanie danych i przetwarzanie strumieniowe/materialy/zajecia_materialy.zip
przedmiot: Pozyskiwanie danych i przetwarzanie strumieniowe
tags: ["pw-bigdata"]
status: ok
sources: []
updated: 2026-12-18
---
# PW Pozyskiwanie danych i przetwarzanie strumieniowe

Archiwum `zajecia_materialy.zip`: prezentacje `Docker-wprowadzenie.pdf` (31 slajdów), `NiFi-wprowadzenie.pdf` (25), `Kafka-wprowadzenie.pdf` (27) oraz ćwiczenia z README: Docker CW0-CW5, NiFi CW1-CW6, wstęp do Kafki.

## O czym były zajęcia
- Jeden scenariusz przez cały kurs: AirCheck Kraków, mini-system monitoringu pogody.
- Docker: kontenery a maszyny wirtualne, obraz, kontener, wolumen, Dockerfile, porty, Compose.
- NiFi: FlowFile, procesor, relacja, kolejki i backpressure, Expression Language, routing, własny procesor w Pythonie, Data Provenance.
- Kafka: log zamiast kolejki, topic, partycja, offset, broker, replikacja i ISR, producent i acks, grupy konsumentów, Avro i ewolucja schematu, KRaft.
- Pełny blok Kafki i Spark Structured Streaming jako konsument są zapowiedziane w kolejnym kursie.

## Nowe pojęcia
[[docker]], [[Apache NiFi]], [[Apache Kafka]], [[Data file formats]] (Avro)

## Recepty
[[Podstawowe komendy Dockera]], [[Uruchom NiFi w Dockerze]], [[Uruchom Kafkę w Dockerze i wyślij pierwsze wiadomości]]

## Co mówi prowadzący inaczej niż wiki
- Brak rozbieżności. Materiał jest aktualny: Kafka 4.0 bez ZooKeepera, NiFi 2.x z procesorami w Pythonie.

## Do zrobienia
- Ćwiczenia NiFi CW1-CW6 i Docker CW1-CW5 nie są rozłożone na osobne recepty.
