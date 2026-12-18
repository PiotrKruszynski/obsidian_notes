---
type: recipe
aliases: ["emr add-steps", "spark na emr", "emr step"]
domain: recepty
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW Projektowanie rozwiązań Big Data]]"]
updated: 2026-12-18
narzedzie: Amazon EMR
przetestowane: 
---
# Uruchom job PySpark na EMR przez add-steps

## Cel
Wykonać aplikację PySpark z S3 jako krok (step) na klastrze EMR.

## Kroki / komendy
1. EMR, `EMR on EC2/Clusters`: nowy klaster, release emr-6.15.0, bundle "Spark interactive", logi do S3 wyłączone, reszta wg zaleceń Learner Lab. Poczekaj, aż instancje wystartują (`Instances`).
2. Aplikacja `myapp.py` (ranking najlepiej ocenianych filmów na rok):
```python
from pyspark.sql import SparkSession
from pyspark.sql.functions import regexp_extract, desc, avg, row_number, col, count
from pyspark.sql.window import Window

with SparkSession.builder.appName("MyApp").getOrCreate() as spark:
    df = spark.read.parquet("s3://<ACCOUNT_ID>-formatted-data").filter(col("rating").isNotNull())
    m = (df.groupBy("movie").agg(avg("rating").alias("avg_rating"), count("movie").alias("num_of_reviews"))
           .filter(col("num_of_reviews") > 5)
           .withColumn("movie_year", regexp_extract(col("movie"), r"\(\d+\)", 0)))
    w = Window.partitionBy("movie_year").orderBy(col("avg_rating").desc())
    top = m.withColumn("row", row_number().over(w)).filter(col("row") == 1).drop("row").orderBy(col("movie_year").desc())
    top.limit(150).coalesce(1).write.json("s3://<ACCOUNT_ID>-result/results.json", mode="overwrite")
```
3. Buckety i wysyłka joba z CloudShell:
```shell
aws s3api create-bucket --bucket ${ACCOUNT_ID}-result --region us-east-1
aws s3api create-bucket --bucket ${ACCOUNT_ID}-spark --region us-east-1
# wgraj myapp.py do s3://${ACCOUNT_ID}-spark/
aws emr add-steps --cluster-id ${CLUSTER_ID} --steps Type=Spark,Name="Spark job",ActionOnFailure=CONTINUE,Args=[--deploy-mode,cluster,--master,yarn,s3://${ACCOUNT_ID}-spark/myapp.py]
```

## Weryfikacja
- EMR, `Clusters/Steps`: krok w statusie `Completed`.
- Wynik w `s3://${ACCOUNT_ID}-result/results.json`.

## Typowe błędy
- Dodatkowe biblioteki instaluje się przez bootstrap actions przy tworzeniu klastra, nie po fakcie.

Pojęcia: [[Amazon EMR]], [[Apache Spark]], [[YARN]].
