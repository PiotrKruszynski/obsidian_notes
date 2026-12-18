---
type: recipe
aliases: ["mongo replica set", "rs.initiate", "sh.addShard", "mongodb sharding komendy"]
domain: recepty
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW Wprowadzenie do baz NoSQL]]"]
updated: 2026-12-18
narzedzie: MongoDB
przetestowane: 
---
# Skonfiguruj Replica Set i sharding w MongoDB

## Cel
Postawić Replica Set, a potem klaster z shardingiem.

## Kroki / komendy
Replica Set:
```shell
mongod --replSet "rs0" --oplogSize 1024     # na każdym węźle
```
```javascript
rs.initiate()                 // na pierwszym węźle
rs.add("host2:27017")
rs.addArb("host3:27017")      // arbiter: głosuje, nie trzyma danych
rs.status()                   // stan węzłów
rs.conf()                     // konfiguracja; zmiana przez rs.reconfig(conf)
rs.printReplicationInfo()     // zakres oplogu
```
Węzeł bez prawa do bycia Primary: `priority: 0`. Węzeł ukryty: `hidden: true`. Opóźniony: `secondaryDelaySecs`.

Sharding:
```shell
mongod --configsvr --replSet "cfgRS"                 # config servers jako Replica Set
mongos --configdb "cfgRS/cfg1:27019,cfg2:27019,cfg3:27019"   # query router
```
```javascript
sh.addShard("rs_name/host1,host2,host3")
sh.enableSharding("mojabaza")
sh.shardCollection("mojabaza.kolekcja", { userId: 1 })
sh.status()
sh.addShardToZone("rs1", "Zone1")
sh.updateZoneKeyRange("test.foo", { userId: "0" }, { userId: "100" }, "Zone1")
```

## Typowe błędy
- Klucz shardowania musi mieć indeks, a jego zmiana po podziale danych jest bardzo trudna.
- Od wersji 3.6 każdy shard musi być Replica Setem.

Pojęcia: [[MongoDB]]. Komendy `rs.initiate`, `sh.shardCollection`, `sh.status` i porty: sesja LLM, reszta ze slajdów.
