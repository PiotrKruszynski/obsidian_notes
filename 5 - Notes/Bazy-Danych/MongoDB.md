---
type: tool
aliases: ["Mongo", "Replica Set", "mongos", "oplog", "baza dokumentowa", "Aggregation Framework"]
domain: bazy-danych
tags: ["databases", "nosql", "pw-bigdata", "rozmowa-de"]
status: ok
sources: ["[[PW Wprowadzenie do baz NoSQL]]"]
updated: 2026-12-18
created: 2026-06-09
---
# MongoDB

> [!summary] W jednym zdaniu
> Dokumentowa baza NoSQL: dane to dokumenty w stylu JSON o dynamicznym schemacie, zgrupowane w kolekcje, z replikacją przez Replica Set i skalowaniem poziomym przez sharding.

## Czym jest
- Podstawową jednostką jest dokument: pary klucz-wartość, zagnieżdżone dokumenty i tablice. Dokumenty leżą w kolekcjach (odpowiednik tabel), kolekcje w bazach.
- Schemat jest dynamiczny: w jednej kolekcji mogą być dokumenty o różnej strukturze. Dokument łatwo mapuje się na obiekt w języku programowania.
- Każdy dokument ma unikalne pole `_id` (domyślnie ObjectId). Maksymalny rozmiar dokumentu to 16 MB.

## Do czego służy
- Dane obiektowe o zmiennej strukturze, katalogi, profile, IoT, historia transakcji do analizy.
- Zalety: elastyczność, bogate indeksy (także na polach zagnieżdżonych i tablicach), prostota, dojrzałość.
- Wady: ograniczone transakcje (szczególnie z shardingiem), ograniczone złączenia, redundancja danych, duże zapotrzebowanie na RAM, częsty wybór między wydajnością a spójnością.

## Jak działa
- **Modelowanie:** relację 1:1 i 1:n zapisuje się przez zagnieżdżenie (jedno zapytanie, dane w jednym dokumencie) albo przez referencję po id (dwa zapytania, jak w bazie relacyjnej).
- **Replica Set:** jeden węzeł **Primary** przyjmuje wszystkie zapisy, węzły **Secondary** replikują dane na podstawie **oplogu** i mogą obsługiwać odczyty (dane bywają nieaktualne). Węzły wymieniają heartbeat.
- **Failover:** gdy Primary pada, pozostałe węzły wybierają nowego w elekcji. **Arbiter** głosuje, ale nie trzyma danych. Priorytety sterują tym, kto zostaje Primary. Są też węzły ukryte i opóźnione (kopia bezpieczeństwa). Limit: 50 węzłów, 7 głosujących.
- **Sharding:** kolekcja jest dzielona wg **klucza shardowania** na zakresy rozłożone między shardy (każdy shard to Replica Set). **Query Router (mongos)** kieruje zapytania, **Config Servers** trzymają mapę podziału, balancer przenosi fragmenty. Klucz shardowania musi mieć indeks i trudno go zmienić.
- **Zapytania:** `find` z filtrami w stylu JSON, a do analiz **Aggregation Framework**: pipeline etapów `$match`, `$group`, `$sort`, `$project`, `$lookup`, `$unwind`.
- W twierdzeniu CAP MongoDB jest zwykle klasyfikowane jako CP.

## Na egzaminie
- Czym jest, do czego służy i jak działa MongoDB?
- Porównanie z Cassandrą: [[NoSQL#Cassandra vs MongoDB]].

## Recepty
- [[Skonfiguruj Replica Set i sharding w MongoDB]]

## Źródła
- [[PW Wprowadzenie do baz NoSQL]] (MongoDB: 01 - Wstęp, 02 - Struktura i model danych, 06 - Agregacja, 07 - Replikacja, 08 - Sharding)

## Wcześniejsze notatki

> [!summary] W jednym zdaniu
> MongoDB to document database — przechowuje dane jako dokumenty BSON (JSON-like), bez sztywnego schematu. Dobra gdy dane są hierarchiczne i rzadko potrzebują JOIN-ów.

Open-source, napisana w C++. Najpopularniejsza baza dokumentowa.

---

## Kluczowe pojęcia

| SQL | MongoDB |
|-----|---------|
| database | database |
| table | collection |
| row | document |
| column | field |
| JOIN | `$lookup` (lub embed) |

Dokument to JSON/BSON — może mieć zagnieżdżone obiekty i tablice:

```json
{
  "_id": "abc123",
  "name": "Jan Kowalski",
  "address": {
    "city": "Warszawa",
    "zip": "00-001"
  },
  "orders": [1, 2, 3]
}
```

---

## Kiedy używać

MongoDB dobrze pasuje gdy:
- dane są hierarchiczne (naturalnie pasują do jednego dokumentu)
- schemat często się zmienia
- brak skomplikowanych relacji między encjami
- potrzebujesz szybkiego odczytu całego dokumentu (locality)

## Kiedy NIE używać

- dużo relacji many-to-many (JOIN w kodzie jest drogi)
- potrzebujesz silnych gwarancji ACID między wieloma kolekcjami
- dane tabelaryczne z ustaloną strukturą → PostgreSQL

---

## CAP: CP

MongoDB domyślnie jest CP — przy partycji sieciowej wybiera spójność nad dostępność.

---
![[Pasted image 20261017101502.png]]

etapy
- pobrać binaria serwera mongod
- utworzyć folder na dane
- odpalić serwer mongod z flagą --dbpath <folder_na_dane>
- pobrać binaria konsoli klienta
- odpalic konsole klienta
- wykonać testowe zapytanie
----
1. wlasny sprzet (.zip, .tar) - Win, Linux, Mac`
2. AWS
3. alteratywnie Docker / k8s
---
Zapytania:
db. <- operacja bazodanowa
rs. <- konfiguracja replikacji
sh. <- konfiguracja shardingu

struktura wiekszosci operacji
db.<nazwa_kolekcji>.<funkcja>(......)

np.
db.users.find() <- znajdz wszystkich w kolekcji users. >

```bash
db.me.insertOne({name : "Pio",age : "39", address: {street : "Bluszczanska", city : "Warsaw" }})
{
  acknowledged: true,
  insertedId: ObjectId('6ad33f4969f7ff1c26bd7959')
}
test> db.me.find()
[
  {
    _id: ObjectId('6ad33f4969f7ff1c26bd7959'),
    name: 'Pio',
    age: '39',
    address: { street: 'Bluszczanska', city: 'Warsaw' }
  }
]
test> 
```

## Powiązane notatki
- [[types of databases|Typy baz danych]] — porównanie z innymi NoSQL
- [[Kiedy SQL, kiedy NoSQL]] — kiedy document DB to dobry wybór
- [[JOIN — siła relacyjnego modelu]] — czego MongoDB nie ma natywnie
