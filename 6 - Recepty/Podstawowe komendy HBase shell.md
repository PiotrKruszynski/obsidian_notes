---
type: recipe
aliases: ["hbase shell", "hbase create scan put get", "hbase snapshot"]
domain: recepty
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW HBD Apache Hadoop 2]]"]
updated: 2026-12-18
narzedzie: Apache HBase
przetestowane: 
---
# Podstawowe komendy HBase shell

## Cel
Utworzyć tabelę, zapisać i odczytać dane, zrobić snapshot.

## Kroki / komendy
```
hbase shell
create 'test_table', 'f1'                                # tabela z rodziną kolumn f1
create 'test_table', 'f1', SPLITS => ['a', 'b', 'c']     # od razu podzielona na regiony
put 'test_table', 'row1', 'f1:imie', 'Ala'
get 'test_table', 'row1'
scan 'test_table'
split 'radek:ratings'                                    # ręczny podział regionu
scan 'hbase:meta', {FILTER => "PrefixFilter('radek:ratings')"}
snapshot 'myTable', 'myTableSnapshot-122112'
list_snapshots
clone_snapshot 'myTableSnapshot-122112', 'myNewTestTable'
restore_snapshot 'myTableSnapshot-122112'                # na wyłączonej tabeli
disable 'test_table'
drop 'test_table'
```
Zmiana nazwy tabeli: `disable`, `snapshot`, `clone_snapshot` pod nową nazwą, `delete_snapshot`, `drop` starej.

Z Pythona (biblioteka happybase, przez Thrift): `happybase.Connection('localhost')`, `connection.create_table(...)`, `table.put(row_key, {b'cf1:imiona': b'Ala'})`, `table.row(key)`, `table.scan()`. Pełny przykład w [[2026-06-13 hadoop 2]].

Pojęcia: [[Apache HBase]]. Komendy `put`, `get`, `scan`, `disable`, `drop`: sesja LLM, reszta ze slajdów.
