---
type: recipe
aliases: ["hive cli", "beeline", "hiveql ddl", "hive komendy"]
domain: recepty
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW HBD Apache Hadoop 2]]"]
updated: 2026-12-18
narzedzie: Apache Hive
przetestowane: 
---
# Podstawowe komendy Hive i Beeline

## Cel
Połączyć się z Hive, uruchomić zapytanie i skrypt, utworzyć bazę i tabelę.

## Kroki / komendy
```shell
hive                                   # tryb interaktywny
hive -e "show databases;"              # jedno zapytanie
hive -S -e "show databases;" > /tmp/query.txt
hive -f /tmp/query.hql                 # skrypt
beeline -u jdbc:hive2://host:10000/baza -n user    # klient JDBC przez HiveServer2
```
```sql
set hive.cli.print.header=true;
CREATE DATABASE IF NOT EXISTS mydatabase COMMENT 'My company data';
SHOW DATABASES LIKE 'r.*';
DESCRIBE DATABASE mydatabase;
CREATE EXTERNAL TABLE t (a INT);
DESCRIBE FORMATTED t;
SHOW TABLES;
DROP TABLE t;
DROP DATABASE IF EXISTS mydatabase CASCADE;
set hive.vectorized.execution.enabled = true;   -- wektoryzacja
```
W powłoce Hive: `! pwd;` (polecenie systemowe), `dfs -ls / ;` (HDFS), `source /tmp/query.hql;`.

Pojęcia: [[Apache Hive]].
