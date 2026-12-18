---
type: tool
aliases: ["Kafka", "broker komunikatów", "topic", "consumer group", "log zdarzeń"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: seed
sources: ["sesja LLM, Claude Fable 5.2"]
updated: 2026-12-18
---
# Apache Kafka

> [!summary] W jednym zdaniu
> Rozproszony log zdarzeń: producenci dopisują komunikaty do topiców podzielonych na partycje, a konsumenci czytają je we własnym tempie i zapamiętują offset.

## Powiązane
- [[Big Data]] - architektura Kappa opiera się na strumieniu z Kafki
- [[Apache Spark]] - Spark Structured Streaming czyta z Kafki
- [[Kinesis Data Streams]] - odpowiednik w AWS
- [[Amazon SQS]] - kolejka, nie log: komunikat znika po odebraniu

## Do uzupełnienia przy ingest
- [[2026-06-14 spark3]] - lab z Kafką i streamingiem w Sparku
- DDIA, dzień 20 (`2 - Source Materials/DDIA - Poranna lektura`)
