---
type: recipe
aliases: ["kinesis lambda flink", "wykrywanie anomalii w strumieniu", "sliding windows flink"]
domain: recepty
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW Projektowanie rozwiązań Big Data]]"]
updated: 2026-12-19
narzedzie: Kinesis Data Streams
przetestowane: 
---
# Zbuduj strumień Kinesis, Lambda i Managed Flink

## Cel
Zasymulować strumień zdarzeń i wykrywać w nim anomalie w oknach przesuwnych: Lambda produkuje, Kinesis transportuje, Flink liczy.

## Kroki / komendy
1. Kinesis, `Data streams`: utwórz strumienie `reviews` i `suspicious_activity`.
2. Lambda `reviewProducer` (Python 3.12, pamięć 512 MB, timeout 5 min): czyta `sample.json` z S3 i wysyła każdy rekord:
```python
kinesis_client.put_record(StreamName="reviews", Data=json.dumps(payload), PartitionKey=review_id)
```
   Do rekordu dodawane jest pole `event_time`.
3. Aplikacja Flink: repozytorium `dwarszawski/amazon-managed-service-for-apache-flink-examples`, katalog `python/SlidingWindows`:
```shell
aws s3api create-bucket --bucket ${ACCOUNT_ID}-flink --region us-east-1
zip -r SlidingWindows.zip SlidingWindows   # wgraj zip do bucketu
```
4. Managed Apache Flink: `Create streaming application`, Flink 1.15, szablon Development. W `Configure`: bucket i ścieżka do zip, rola `LabRole`, właściwości:

| Group ID | Key | Value |
|---|---|---|
| kinesis.analytics.flink.run.options | jarfile | SlidingWindows/lib/flink-sql-connector-kinesis-1.15.2.jar |
| kinesis.analytics.flink.run.options | python | SlidingWindows/sliding-windows.py |
| consumer.config.0 | input.stream.name | reviews |
| consumer.config.0 | scan.stream.initpos | LATEST |
| producer.config.0 | output.stream.name | suspicious_activity |
| producer.config.0 | shard.count | 1 |

   W obu grupach config dodaj też `aws.region = us-east-1`.
5. Uruchom aplikację, potem wywołaj Lambdę przyciskiem `Test`.

## Weryfikacja
- Kinesis, `Data viewer` strumienia `reviews`: widać rekordy z Lambdy.
- Flink Dashboard: job w statusie `Running`.
- `Data viewer` strumienia `suspicious_activity`: pojawiają się wykryte zdarzenia.

Pojęcia: [[Stream windowing]], [[Kinesis Data Streams]], [[AWS Lambda]], [[Batch vs stream processing]], [[Egzamin PW - pytania problemowe]].
