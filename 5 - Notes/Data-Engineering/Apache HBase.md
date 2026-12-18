---
type: tool
aliases: ["HBase", "Hadoop database", "RegionServer", "HMaster", "column family", "wide-column store"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["[[PW HBD Apache Hadoop 2]]"]
updated: 2026-12-18
---
# Apache HBase

> [!summary] W jednym zdaniu
> Rozproszona baza NoSQL typu wide-column zbudowana na HDFS i wzorowana na Google Bigtable: daje szybki losowy odczyt i zapis po kluczu wiersza na petabajtach danych.

## Czym jest
- "The Hadoop database": open source, Java, skalowanie horyzontalne, spójna, niskie opóźnienia. Dziedziczy zalety HDFS (replikacja, odporność na awarie).
- Brak typów danych (wszystko to `byte[]`), brak SQL (dodaje go Apache Phoenix), elastyczny schemat.
- W twierdzeniu CAP wybiera spójność i odporność na podział (CP).

## Do czego służy
- Bardzo dużo danych z losowym dostępem po kluczu, dane rzadkie i "kolumnowe", wersjonowanie wartości, współpraca z MapReduce i Sparkiem.
- Przykład z wykładu: komunikator Facebooka.
- Nie używaj, gdy danych jest mało, potrzebujesz SQL albo klaster ma mało maszyn (minimum około 5 węzłów).

## Model danych
- **Namespace** grupuje tabele (jak schemat w bazie relacyjnej).
- **Wiersz** ma unikalny klucz (row key). Wiersze są posortowane po kluczu.
- **Rodzina kolumn (column family)** to fizyczna grupa kolumn, definiowana przy tworzeniu tabeli. Zalecane najwyżej 3.
- **Kolumna** nie wymaga definicji i nie musi istnieć w każdym wierszu.
- **Komórka** przechowuje wartość w wielu **wersjach** (timestamp), z opcjonalnym TTL.
- Wartość jednoznacznie wskazuje trójka {wiersz, kolumna, wersja}. Tabela to posortowana mapa map.

## Jak działa
- **HMaster:** przypisuje regiony, równoważy obciążenie (balancer co 5 minut). Baza chwilę działa bez niego.
- **RegionServer:** obsługuje odczyty i zapisy dla swoich regionów, dzieli regiony i kompaktuje pliki.
- **Region:** ciągły zakres kluczy tabeli. Po przekroczeniu progu (10 GB) region dzieli się na dwa (split).
- **Zapis:** dane trafiają do MemStore w RAM (osobny dla każdej rodziny kolumn w regionie). Pełny MemStore jest zrzucany do pliku HFile w HDFS.
- **Kompaktowanie:** minor łączy kilka małych HFile, major scala wszystkie pliki rodziny i fizycznie usuwa skasowane komórki (ciężki proces).
- **Odczyt:** klient pyta ZooKeepera o tabelę `hbase:meta`, znajduje w niej region dla klucza i pyta właściwy RegionServer.
- **ACID** tylko na poziomie wiersza. Scan nie jest snapshotem.

> [!warning] Hot spotting
> Klucz rosnący monotonicznie (np. timestamp) kieruje wszystkie zapisy do jednego regionu i jednej maszyny. Klucz trzeba rozproszyć, np. prefiksem z hasha.

## Operacje
- Snapshoty (bez kopiowania danych), replikacja między klastrami, CopyTable, Export i Import.
- Dostęp: HBase shell, Java API, REST, Thrift, MapReduce, Hive.

## Porównania
- Hive vs HBase: [[Apache Hive#Hive vs HBase]].
- Podobne bazy: Google Bigtable (pierwowzór), [[Cassandra database|Cassandra]] (bez mastera, bez pojedynczego punktu awarii), Apache Kudu (kolumnowa, do szybkiej analityki), Accumulo, [[MongoDB]] (dokumentowa).

## Na egzaminie
- Czym jest, do czego służy i jak działa Apache HBase?
- Porównaj Apache Hive i Apache HBase.
- Kandydat do pytania "porównaj dwie dowolne bazy NoSQL" (HBase vs Cassandra albo MongoDB).

## Recepty
- [[Podstawowe komendy HBase shell]]

## Źródła
- [[PW HBD Apache Hadoop 2]] (06 - Apache HBase)
