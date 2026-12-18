---
type: recipe
aliases: ["spark-submit", "SparkSession builder", "executor memory", "zasoby executorów"]
domain: recepty
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW HBD Apache Spark]]"]
updated: 2026-12-18
narzedzie: Apache Spark
przetestowane: 
---
# Uruchom aplikację PySpark przez spark-submit

## Cel
Wysłać aplikację PySpark na klaster i dobrać zasoby executorów.

## Kroki / komendy
```python
from pyspark.sql import SparkSession
spark = SparkSession.builder.master("local[*]").appName("app").getOrCreate()
```
```shell
spark-submit --name app --master yarn --deploy-mode cluster \
  --num-executors 17 --executor-cores 5 --executor-memory 19G \
  /path/to/app.py arg1
```
- `--master`: `yarn`, `local[*]`, `spark://host:port`, `k8s://https://host:port`.
- `--deploy-mode`: `client` (driver u ciebie) albo `cluster` (driver na klastrze).
- Domyślnie driver ma 1024 MB, executor 1 GB.

## Dobór zasobów (przykład z zajęć: 6 węzłów po 16 rdzeni i 64 GB)
- Zostaw 1 rdzeń i 1 GB na węzeł dla systemu: YARN dostaje 15 rdzeni i 63 GB.
- Około 5 rdzeni na executor (więcej spowalnia zapis do HDFS): 3 executory na węzeł, razem 18, minus 1 na driver = 17.
- Pamięć: 63 GB / 3 = 21 GB, minus około 10% narzutu = 19 GB.
- Liczba partycji: rozmiar danych / 128 MB. Ustawienia `spark.default.parallelism` i `spark.sql.shuffle.partitions`.

## Weryfikacja
- Spark UI: liczba executorów i tasków, czas shuffle.

Pojęcia: [[Apache Spark]], [[YARN]]. Wynik 17 executorów po 19 GB to dokończenie przykładu ze slajdu (sesja LLM).
