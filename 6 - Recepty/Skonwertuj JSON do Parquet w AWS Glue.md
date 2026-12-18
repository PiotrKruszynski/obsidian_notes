---
type: recipe
aliases: ["glue json parquet", "glue etl job", "konwersja do parquet"]
domain: recepty
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW Projektowanie rozwiązań Big Data]]"]
updated: 2026-12-18
narzedzie: AWS Glue
przetestowane: 
---
# Skonwertuj JSON do Parquet w AWS Glue

## Cel
Surowy plik JSON w S3 zamienić na Parquet partycjonowany po kolumnie, gotowy do zapytań w Athenie.

## Kroki / komendy
```shell
aws s3api create-bucket --bucket ${ACCOUNT_ID}-landing-zone --region us-east-1
aws s3api create-bucket --bucket ${ACCOUNT_ID}-formatted-data --region us-east-1
```
Wgraj `sample.json` do bucketu landing-zone. W AWS Glue: `ETL Jobs`, nowy skrypt, Engine: Spark, Start fresh.
```python
import sys
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.dynamicframe import DynamicFrame
from awsglue.job import Job

args = getResolvedOptions(sys.argv, ["JOB_NAME"])
glueContext = GlueContext(SparkContext())
spark = glueContext.spark_session
job = Job(glueContext); job.init(args["JOB_NAME"], args)

df = spark.read.json("s3://<ACCOUNT_ID>-landing-zone/sample.json")
glueContext.write_dynamic_frame.from_options(
    frame=DynamicFrame.fromDF(df, glueContext, ""),
    connection_type="s3",
    connection_options={"path": "s3://<ACCOUNT_ID>-formatted-data", "partitionKeys": ["review_date"]},
    format="parquet",
)
job.commit()
```

## Weryfikacja
- Zakładka `Runs`: status przechodzi z `Running` na `Succeeded` po kilku minutach.
- W buckecie formatted-data pojawiają się katalogi `review_date=...`.

## Typowe błędy
- Sesja AWS Academy Learner Lab trwa 3 h. Kliknij `Start Lab` ponownie, zanim wygaśnie.

Dalej: [[Utwórz tabelę w Athenie na danych Parquet]]. Pojęcia: [[AWS Glue]], [[Parquet]], [[ETL]].
