---
type: source
aliases: ["Wprowadzenie do baz NoSQL", "NoSQL prezentacje"]
domain: zrodla
raw: ~/projects/big-data-pw/Wprowadzenie do baz NoSQL/
przedmiot: Wprowadzenie do baz NoSQL
tags: ["pw-bigdata"]
status: ok
sources: []
updated: 2026-12-18
---
# PW Wprowadzenie do baz NoSQL

Prowadzący: Rafał Kaszczuk. Pliki: `Wprowadzenie do technologii Big Data/Wprowadzenie do baz NoSQL.pdf` (46 slajdów, wstęp), `Cassandra/01-11` (11 prezentacji, około 480 slajdów, plus konspekt HTML), `MongoDB/01-08` (8 prezentacji, około 175 slajdów).

## O czym były zajęcia
- Wstęp: czym jest NoSQL, założenia, twierdzenie CAP, przyczyny powstania, klasyfikacja (klucz-wartość, kolumnowe, dokumentowe, grafowe), skalowanie pionowe i poziome, replikacja, sharding, modele master-slave i peer-to-peer.
- Cassandra: Big Data i NoSQL, ACID a BASE, parametry N, R, W, instalacja i narzędzia, natywny model danych i model CQL, język CQL, architektura (pierścień, gossip, snitch, ścieżka zapisu i odczytu, kompaktowanie, naprawa), administracja, modelowanie danych, bezpieczeństwo.
- MongoDB: cechy, struktura i model danych, uruchamianie, zapytania proste i zaawansowane, Aggregation Framework, replikacja, sharding.

## Nowe pojęcia
[[NoSQL]] (klasyfikacja, CAP, BASE, SQL vs NoSQL, porównanie dwóch baz), [[Cassandra database]], [[MongoDB]], [[Kiedy SQL, kiedy NoSQL]]

## Recepty
[[Skonfiguruj Replica Set i sharding w MongoDB]]

## Co mówi prowadzący inaczej niż wiki
- Cassandrę nazywa "bazą kolumnową" i ilustruje układem kolumnowym na dysku. W [[OLTP vs OLAP]] jest rozróżnienie: Cassandra to wide-column z dostępem po kluczu, a nie format kolumnowy do skanów analitycznych.

## Do zrobienia
- Z prezentacji Cassandry przeczytane w całości są 02 i 10, a 05, 06 i 08 w zarysie. Nie są rozłożone: 03 Instalacja, 04 Narzędzia, 07 Język CQL (133 slajdy), 09 Administracja, 11 Bezpieczeństwo. Z MongoDB nie są rozłożone: 03 Uruchamianie, 04 i 05 Zapytania.
