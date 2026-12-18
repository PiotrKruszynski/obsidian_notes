---
type: recipe
aliases: ["athena create external table", "msck repair table", "athena tabela zewnętrzna"]
domain: recepty
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW Projektowanie rozwiązań Big Data]]"]
updated: 2026-12-18
narzedzie: Amazon Athena
przetestowane: 
---
# Utwórz tabelę w Athenie na danych Parquet

## Cel
Odpytywać SQL-em pliki Parquet z S3 przez tabelę zewnętrzną w Glue Data Catalog.

## Kroki / komendy
1. AWS Glue, `Data Catalog/Databases`: utwórz bazę `student`.
2. Bucket na wyniki zapytań i wskazanie go w Athenie (`Query editor/Settings/Manage`):
```shell
aws s3api create-bucket --bucket ${ACCOUNT_ID}-query-result --region us-east-1
```
3. Athena, `Query editor`, Data source: AwsDataCatalog, Database: student:
```sql
CREATE EXTERNAL TABLE `reviews`(
  `helpful` array<string>, `movie` string, `rating` string, `review_detail` string,
  `review_id` string, `review_summary` string, `reviewer` string, `spoiler_tag` bigint)
PARTITIONED BY (review_date string)
ROW FORMAT SERDE 'org.apache.hadoop.hive.ql.io.parquet.serde.ParquetHiveSerDe'
STORED AS INPUTFORMAT 'org.apache.hadoop.hive.ql.io.parquet.MapredParquetInputFormat'
OUTPUTFORMAT 'org.apache.hadoop.hive.ql.io.parquet.MapredParquetOutputFormat'
LOCATION 's3://${ACCOUNT_ID}-formatted-data/';

MSCK REPAIR TABLE `reviews`;   -- wczytuje partycje z katalogów

SELECT * FROM "student"."reviews" LIMIT 10;

SELECT movie, avg(cast(rating AS double)) AS avg_rating,
       regexp_extract(movie, '\(\d+\)') AS movie_year
FROM "student"."reviews"
GROUP BY regexp_extract(movie, '\(\d+\)'), movie
ORDER BY movie_year DESC, avg_rating DESC;
```

## Weryfikacja
- `SELECT` zwraca wiersze. Bez `MSCK REPAIR TABLE` tabela partycjonowana jest pusta.
- Statystyki kolumn: w Athenie `Generate statistics`, podgląd w Glue `Data Catalog/Tables`.

## Typowe błędy
- Brak ustawionej lokalizacji wyników zapytań: Athena nie wykona zapytania.

Pojęcia: [[Amazon Athena]], [[Data catalog]], [[Schema-on-write vs Schema-on-read]], [[Apache Hive#Hive vs AWS Athena]].
