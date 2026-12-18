---
type: concept
aliases: ["bazy NoSQL", "nierelacyjne bazy danych", "Not only SQL", "CAP", "twierdzenie CAP", "BASE", "ACID vs BASE", "sharding", "replikacja", "SQL vs NoSQL bazy", "Cassandra vs MongoDB"]
domain: bazy-danych
tags: ["databases", "pw-bigdata", "rozmowa-de"]
status: ok
sources: ["[[PW Wprowadzenie do baz NoSQL]]", "[[PW HBD Apache Hadoop 2]]", "sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
created: 2026-06-09
---
# NoSQL

> [!summary] W jednym zdaniu
> Nierelacyjne, rozproszone bazy danych, które rezygnują z części gwarancji baz relacyjnych (sztywny schemat, złączenia, pełne ACID) w zamian za skalowanie poziome, wydajność i wysoką dostępność.

## Podstawy z wykładu
- NoSQL czytaj "Not only SQL". Termin z 1998, w powszechnym użyciu od 2009.
- **Założenia:** wydajność i elastyczność ważniejsze od normalizacji; prosta skalowalność pozioma niewidoczna dla aplikacji; brak pojedynczego punktu awarii; brak ścisłych schematów; architektura shared nothing.
- **Przyczyny powstania:** potrzeba lepszej skalowalności (miliard użytkowników zamiast kilku tysięcy), zmiana proporcji odczytów do zapisów, dane niepasujące do sztywnego modelu, chęć użycia chmury.

## Klasyfikacja
| Typ | Model | Przykład | Typowe użycie |
|---|---|---|---|
| Klucz-wartość | klucz i nieprzezroczysta wartość | Redis, [[Amazon DynamoDB]] | cache, sesje, bardzo szybkie odczyty i zapisy |
| Kolumnowe (wide-column) | wiersz z dowolnym zestawem kolumn, rodziny kolumn | [[Cassandra database\|Cassandra]], [[Apache HBase]] | bardzo dużo zapisów, szeregi czasowe, IoT |
| Dokumentowe | dokument (JSON) z zagnieżdżeniami | [[MongoDB]] | dane obiektowe, zmienna struktura |
| Grafowe | węzły i relacje z właściwościami | Neo4j | sieci powiązań, rekomendacje |

## CAP i BASE
- **Twierdzenie CAP (Brewera):** system rozproszony nie zapewni jednocześnie spójności (każdy odczyt dostaje najnowsze dane albo błąd), dostępności (każde żądanie dostaje odpowiedź) i odporności na partycjonowanie. Optymalizuje się dwie cechy.
- **BASE:** Basically Available, Soft state, Eventually consistent. Słaba spójność, wysoka dostępność, optymistyczne podejście do wielodostępu. Przeciwieństwo ACID.
- **N, R, W:** N to liczba replik, R to liczba replik czytanych, W to liczba replik potwierdzających zapis. Spójność jest zachowana, gdy R + W > N. R=1 i W=N daje szybki odczyt, R=N i W=1 szybki zapis, R=1 i W=1 maksymalną wydajność kosztem spójności.

## Skalowanie
- **Pionowe:** mocniejsza maszyna. **Poziome:** więcej węzłów.
- **Replikacja:** kopie tych samych danych na wielu węzłach. Przyspiesza odczyt, ale odczyt z repliki może dać nieaktualne dane.
- **Partycjonowanie (sharding):** podział danych między węzły. Przyspiesza zapis, a odczyt wymaga czasem łączenia wyników.
- Zwykle łączy się oba: najpierw partycjonowanie, potem replikacja każdego fragmentu.
- **Master-slave:** zapisy przyjmuje tylko master, repliki służą do odczytu (MongoDB, HBase). **Peer-to-peer:** wszystkie węzły są równorzędne (Cassandra).

## SQL vs NoSQL
| | SQL (relacyjne) | NoSQL |
|---|---|---|
| Model | tabele, wiersze, relacje | dokumenty, klucz-wartość, szerokie kolumny, grafy |
| Schemat | sztywny, zdefiniowany z góry | elastyczny albo brak |
| Skalowanie | głównie pionowe | poziome |
| Spójność | ACID, silna | BASE, często spójność ostateczna (wybór wg CAP) |
| Zapytania | SQL, złożone złączenia | proste, po kluczu; złączenia ograniczone |
| Normalizacja | dane znormalizowane | denormalizacja, model pod zapytania |
| Awarie | często pojedynczy serwer główny | brak pojedynczego punktu awarii |
| Kiedy | transakcje, spójność, złożone raporty | ogromna skala, szybki zapis, zmienna struktura |

Wniosek z wykładu: żadne nie jest lepsze w ogóle, wszystko zależy od przypadku użycia. Zobacz [[Kiedy SQL, kiedy NoSQL]].

## Cassandra vs MongoDB
| | [[Cassandra database\|Cassandra]] | [[MongoDB]] |
|---|---|---|
| Typ | wide-column | dokumentowa |
| Architektura | peer-to-peer, pierścień, brak mastera | Replica Set z jednym Primary, sharding przez mongos |
| Zapis | do dowolnego węzła, bardzo szybki | tylko do Primary |
| CAP | AP z regulowaną spójnością | CP |
| Model danych | tabele projektowane pod konkretne zapytania, klucz partycjonujący i sortujący | elastyczne dokumenty z zagnieżdżeniami, bogate indeksy |
| Język | CQL, bez złączeń | zapytania w stylu JSON, Aggregation Framework |
| Awaria węzła | bez przerwy w pracy | elekcja nowego Primary |
| Kiedy | bardzo dużo zapisów, wiele centrów danych, IoT | zmienne dane obiektowe, szybki start, złożone odczyty |

Druga dobra para na egzamin: [[Apache HBase]] vs Cassandra (HBase ma mastera i stoi na HDFS, jest CP; Cassandra jest bez mastera i AP).

## Na egzaminie
- Omów główne różnice pomiędzy bazami SQL a NoSQL.
- Opisz i porównaj dwie dowolne bazy NoSQL.

## Źródła
- [[PW Wprowadzenie do baz NoSQL]], [[PW HBD Apache Hadoop 2]] (HBase: cechy NoSQL)
- klasyfikacja CAP dla Cassandry i MongoDB oraz wiersze tabeli SQL vs NoSQL o normalizacji i awariach: sesja LLM, Claude Fable 5.2

## Wcześniejsze notatki

> [!summary] Zakres tej notatki
> Teoria distributed systems: dlaczego NoSQL powstał, CAP, BASE, eventual consistency, replikacja, sharding, quorum R/W/N. Porównanie typów → [[types of databases|Typy baz danych]].

# Dlaczego NoSQL istnieje?

Relacyjne bazy danych były projektowane:
- dla struktury,
- spójności,
- transakcji,
- pojedynczych lub małych klastrów.


Nie były projektowane pod:

- Internet-scale,
- miliony requestów,
- globalne klastry,
- dynamiczne dane,
- ogromny write throughput.

# Problemy klasycznych RDBMS

## 1. Skalowanie poziome

SQL dobrze skaluje się pionowo:

- więcej RAM,
- szybszy CPU,
- większy storage.

Ale Internet wymusił:

  

- dziesiątki,
- setki,
- tysiące maszyn.

  

Problem:

- JOIN między serwerami jest bardzo kosztowny,
- distributed transactions są trudne,
- locki i synchronizacja spowalniają system.

## 2. Dynamiczne dane

W Web 2.0 dane stały się:

- heterogeniczne,
- szybko zmienne,
- częściowo nieustrukturyzowane.

  

Przykład:
- każdy użytkownik może mieć inne pola profilu,
- różne dokumenty mają różną strukturę.

W SQL prowadzi to do:
- ogromnej liczby NULL,
- szerokich tabel,
- kosztownych migracji schematu.

## 3. HDD vs SSD
Relacyjne DB były projektowane pod HDD.

HDD:
- mają talerze,
- wymagają seek operation,
- random access jest bardzo kosztowny.

JOINy generują:
- dużo seeków,
- dużo skakania po danych.

SSD usunęły ten problem:
- brak ruchomych części,
- szybki random access,
- dużo niższe latency.

To umożliwiło rozwój nowoczesnych systemów NoSQL.
# Big Data
## Charakterystyka Big Data
Big Data to dane:
- zbyt duże dla jednej maszyny,
- szybko rosnące,
- pochodzące z wielu źródeł,
- wymagające rozproszonego przetwarzania.
## Wymagania Big Data
- wysoka dostępność,
- szybki odczyt i zapis,
- regionalna replikacja,
- odporność na awarie,
- brak single point of failure,
- skalowanie horyzontalne.
# Shared Nothing Architecture
Większość NoSQL opiera się o:
- shared nothing.

Każdy node:
- jest niezależny,
- ma własny storage,
- własny RAM,
- własny CPU.

Nie istnieje centralny serwer zarządzający.

Zalety:
- łatwe skalowanie,
- brak bottlenecku,
- brak single point of failure.
# Fundamentalne techniki NoSQL
## 1. Replikacja
Te same dane są kopiowane na wiele node’ów.

Cel:
- odporność na awarie,
- większa dostępność,
- szybszy odczyt lokalny.
## 2. Partycjonowanie (Sharding)
Dane są dzielone na partycje między serwery.
Przykład:
```text

Node A -> users 1-1M
Node B -> users 1M-2M
Node C -> users 2M-3M
```

Pozwala:
- rozłożyć ruch,
- zwiększać throughput liniowo.
# CAP Theorem
W systemie rozproszonym nie można jednocześnie zapewnić:

| skrót | znaczenie           |
| ----- | ------------------- |
| C     | Consistency         |
| A     | Availability        |
| P     | Partition Tolerance |
## Definicje
### Consistency
Każdy odczyt widzi najnowszy zapis lub błąd.
### Availability
Każde żądanie dostaje odpowiedź.
Nie ma gwarancji:
- że dane są najnowsze.
### Partition Tolerance
System działa mimo:
- utraty połączeń,
- awarii części klastra,
- problemów sieciowych.
# Najważniejszy wniosek CAP
  W systemie rozproszonym:
- P jest obowiązkowe.
Sieć zawsze może się podzielić.

Więc realny wybór to:
- CP
- albo AP.
# CP vs AP

| Typ | Charakterystyka | Przykłady |
|---|---|---|
| CP | spójność ważniejsza niż dostępność | MongoDB, HBase, ZooKeeper |
| AP | dostępność ważniejsza niż ścisła spójność | Cassandra, DynamoDB, CouchDB |
# PACELC
CAP jest uproszczeniem.
PACELC mówi:
- jeśli jest partition → wybierasz A lub C,
- jeśli nie ma partition → wybierasz latency lub consistency.

Nowoczesne systemy często optymalizują:
- latency,
- throughput,
- availability.
# Yield i Harvest
Lepszy praktyczny model niż CAP.
## Yield
```text
yield = odpowiedziane requesty / wszystkie requesty
```
Mierzy:
- dostępność z perspektywy klienta.
## Harvest
```text
harvest = zwrócone dane / wszystkie dane
```

Mierzy:
- kompletność odpowiedzi.
## Przykład
Wyszukiwarka:
- jeden shard niedostępny.

Opcja 1:
- zwróć error,
- harvest = 100%,
- yield niski.

Opcja 2:
- zwróć częściowe wyniki,
- yield = 100%,
- harvest niższy.

Google zwykle wybiera:
- wysoki yield,
- częściowe odpowiedzi.
# ACID vs BASE

## ACID
Relacyjne podejście.

| Litera | Znaczenie |
|---|---|
| A | Atomicity |
| C | Consistency |
| I | Isolation |
| D | Durability |
## BASE
NoSQL podejście.

| Litera | Znaczenie |
|---|---|
| B | Basically Available |
| S | Soft State |
| E | Eventually Consistent |

# Różnice ACID vs BASE

| ACID           | BASE                   |
| -------------- | ---------------------- |
| silna spójność | eventual consistency   |
| izolacja       | optimistic concurrency |
| transakcje     | availability           |
| constraints    | elastyczność           |
| schema         | schemaless             |

---

# Eventual Consistency

Dane propagują się asynchronicznie.
Przez chwilę:
- różne node’y mogą mieć różne wersje danych.
System finalnie osiąga spójność.

# Rozwiązywanie konfliktów
## Last Write Wins (LWW)
Wygrywa rekord:
- z najwyższym timestamp.
Problem:
- zegary nie są idealnie zsynchronizowane.
Cassandra domyślnie używa LWW.

## Vector Clocks
Każdy node trzyma historię wersji.
Pozwala:
- wykryć konflikt,
- ale nie rozwiązuje go automatycznie.

## CRDT
Struktury matematyczne:
- zaprojektowane do bezkonfliktowego merge.

Merge zawsze daje:
- deterministyczny wynik.

---

## Paxos / Raft

Consensus algorithms.
Zapewniają:
- silną spójność,
- kosztem latency.
# Parametry R, W, N
## N
Liczba replik danych.
## R
Ile replik musi odpowiedzieć przy odczycie.
## W
Ile replik musi potwierdzić zapis.
# Reguła spójności
Spójność zachodzi gdy:
R \+ W \> N

---

# Charakterystyczne przypadki
## Bardzo szybki odczyt
$begin:math:display$

R \= 1\,\\ W \= N

$end:math:display$
- odczyt z jednej repliki,
- zapis musi trafić wszędzie.

---

## Bardzo szybki zapis


R \= N\,\\ W \= 1


- zapis szybki,
- odczyt kosztowny.

---

## Maksymalna wydajność

$R \= 1\,\\ W \= 1$

- bardzo szybki system,
- niska spójność.
# Indeksy w NoSQL

| Typ | Indeksy |
|---|---|
| Key-Value | tylko po kluczu |
| Document | secondary indexes |
| Wide-Column | głównie primary key |
| Graph | indeksy węzłów i relacji |
| Time-Series | tag-based indexes |
| Search | inverted indexes |
