---
type: tool
aliases: ["Hadoop Distributed File System", "NameNode", "DataNode", "HDFS vs S3"]
domain: data-engineering
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW HBD Apache Hadoop 1]]", "[[PW Wprowadzenie do technologii Big Data]]", "[[PW Projektowanie rozwiązań Big Data]]", "sesja LLM, Claude Fable 5.2"]
updated: 2026-12-18
created: 2026-06-09
---
# HDFS

> [!summary] W jednym zdaniu
> Rozproszony system plików Hadoopa: plik jest dzielony na duże bloki, replikowane na wielu maszynach, a jeden węzeł (NameNode) pamięta, gdzie leży który blok.

## Czym jest
- Hadoop Distributed File System, wzorowany na Google File System. Domyślny system plików Hadoopa, pisany pod zwykły sprzęt.
- Magazyn blokowy ([[Block vs file vs object storage]]).

## Do czego służy
- Trwałe składowanie petabajtów danych dla silników wsadowych ([[MapReduce]], [[Apache Spark]], [[Apache Hive]]) i dla [[Apache HBase]].
- Model "raz zapisz, wiele razy czytaj": pliki można tworzyć, usuwać, przenosić, kopiować i dopisywać na końcu, ale nie edytować w środku.

## Jak działa
- **Architektura master-slave:** NameNode trzyma metadane (drzewo plików, mapę bloków), DataNode trzymają bloki na lokalnych dyskach. Secondary NameNode albo konfiguracja HA zabezpiecza NameNode.
- **Bloki:** 128 MB (dawniej 64 MB). Duży blok to szybszy dostęp sekwencyjny i mniej metadanych.
- **Replikacja:** przy zapisie NameNode wskazuje kolejne DataNode na repliki (domyślnie 3). DataNode cyklicznie raportują stan (heartbeat). Po awarii NameNode zleca odtworzenie brakujących replik. Repliki przyspieszają też odczyt.
- **Data locality:** taniej przenieść obliczenia niż dane, więc kod uruchamia się tam, gdzie leżą bloki. Sieć jest wąskim gardłem (zalecane łącza od 10 Gb/s, świadomość szaf rack).
- **Dodatki:** storage policies HOT-WARM-COLD, federacja (kilka NameNode), uprawnienia w stylu POSIX, interfejsy Java, WebHDFS (HTTP), C i FUSE.

> [!warning] Małe pliki
> Slajd mówi, że mały plik "zajmie i tak 128 MB". Na dysku zajmuje tyle, ile ma, ale każdy plik to osobny blok i osobny wpis w pamięci NameNode, więc miliony małych plików zapychają NameNode i spowalniają joby.

## Porównania
### HDFS vs AWS S3
| | HDFS | [[Amazon S3]] |
|---|---|---|
| Typ magazynu | blokowy, system plików z katalogami | obiektowy, płaska przestrzeń kluczy |
| Compute i storage | razem na węzłach klastra (data locality) | rozdzielone, klaster można wyłączyć |
| Skalowanie | dokładasz węzły; limitem jest pamięć NameNode | praktycznie bez limitu, bez zarządzania |
| Trwałość | replikacja x3 w klastrze | 11 dziewiątek, replikacja między strefami |
| Koszt | płacisz za działający klaster i 3 kopie | płacisz za zajęte GB, klasy dostępu (Standard, IA, Glacier) |
| Operacje | append, szybki rename katalogu | obiekt niepodzielny, rename to kopia i usunięcie |
| Dostęp | API Hadoop, WebHDFS | HTTP API, SDK, konektor s3a dla Sparka i Hive |
| Typowe użycie | klaster on-premise | data lake w chmurze |

## Na egzaminie
- Porównaj HDFS i AWS S3.
- Część odpowiedzi na: jak działa Apache Hadoop; różnice między magazynem blokowym, plikowym i obiektowym.

## Źródła
- [[PW HBD Apache Hadoop 1]] (04 - HDFS), [[PW Wprowadzenie do technologii Big Data]], [[PW Projektowanie rozwiązań Big Data]]
- kolumna S3 w tabeli i domyślna liczba replik: sesja LLM, Claude Fable 5.2
