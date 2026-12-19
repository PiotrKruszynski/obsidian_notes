---
type: tool
aliases: ["Kinesis", "KDS", "Amazon Kinesis", "AWS Kinesis", "shard", "Kinesis Data Analytics", "Managed Service for Apache Flink"]
domain: aws
tags: ["aws", "pw-bigdata", "saa-c03"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Projektowanie rozwiązań Big Data]]", "sesja LLM, Claude Opus 5.5"]
updated: 2026-12-19
created: 2026-06-09
---
# Kinesis Data Streams

> [!summary] W jednym zdaniu
> Zarządzana usługa AWS do zbierania i trwałego przechowywania strumieni zdarzeń w czasie rzeczywistym: strumień dzieli się na shardy, a wielu odbiorców czyta z niego niezależnie.

## Na egzamin PW
**Czym jest.** Amazon Kinesis to rodzina usług strumieniowych: Kinesis Data Streams (transport i przechowywanie), Amazon Data Firehose (dostarczanie do S3, Redshift i innych celów), Managed Service for Apache Flink (przetwarzanie, dawniej Kinesis Data Analytics) i Kinesis Video Streams.

**Do czego służy.** Zbieranie logów, zdarzeń z aplikacji, danych IoT i kliknięć; wejście dla analityki i detekcji anomalii w czasie rzeczywistym; rozdzielenie producentów od odbiorców.

**Jak działa (architektura).**
- **Strumień** składa się z **shardów**. Rekord ma klucz partycjonowania, numer sekwencyjny i dane. Hash klucza wybiera shard, więc rekordy z tym samym kluczem zachowują kolejność.
- **Przepustowość sharda:** zapis 1 MB/s lub 1000 rekordów/s, odczyt 2 MB/s. Skaluje się liczbą shardów (tryb provisioned) albo automatycznie (on-demand).
- **Retencja:** domyślnie 24 h, maksymalnie 365 dni. Dane są replikowane w trzech strefach dostępności.
- **Pozycja startowa odbiorcy:** `LATEST` czyta tylko rekordy zapisane po starcie odbiorcy, `TRIM_HORIZON` od najstarszego rekordu w retencji, `AT_TIMESTAMP` od wskazanej chwili. W labie Flink czyta od `LATEST`, więc musi wystartować przed producentem.
- **Producenci:** SDK (`put_record`), biblioteka KPL, agent. **Odbiorcy:** aplikacje KCL (postęp zapisują w DynamoDB), [[AWS Lambda]], Firehose, Flink.

**Atrybuty jakości.** Skalowanie horyzontalne przez shardy, wysoka dostępność i replikacja w trzech strefach, niskie opóźnienia (poniżej sekundy), możliwość ponownego odczytu w granicach retencji.

**Z labu.** Strumienie `reviews` i `suspicious_activity`, producent w Lambdzie, okna przesuwne we Flinku: [[Zbuduj strumień Kinesis, Lambda i Managed Flink]].

**Porównanie z Kafką:** [[Apache Kafka#Kafka vs AWS Kinesis]].

Pytania: czym jest, do czego służy i jak działa AWS Kinesis; omów architekturę i podstawowe cechy platformy Amazon Kinesis; porównaj Apache Kafka i AWS Kinesis.

## Szczegóły (notatki do SAA-C03)

>[!Definition]
>- KDS → **real-time streaming platform (ordered, replay able event log)**
>- dane napływają jako **continuous stream (append-only log)** podzielony na _shards_
>- wielu konsumentów czyta **te same dane niezależnie (fan-out)**
>- dane **nie znikają po odczycie** (retention + replay)
>- używa wyłącznie HTTPS(TLS)
>- integracje:
  >	- Kinesis Data Analytics (SQL / Apache Flink)
  >	- Lambda, Firehose, custom consumers

**Use case**: logi, clickstream, IoT, monitoring, real-time analytics

---

## Mental model
`Producer → Kinesis Stream (shards) → Consumer(s)`

- dane są zapisywane jako **append-only log**
- każdy consumer ma swój **offset (sequence number)**
- możliwy **replay danych w oknie retencji**
- wielu consumerów może czytać równolegle (nie blokują się)

---

## Core features

- retention:
  - default: 24h
  - max: 365 dni

- replay / reprocessing
  - consumer może czytać od dowolnego miejsca (offset)

- ordering:
  - gwarantowane **per shard (czyli per partition key mapping)**

- max record size:
  - **1 MB**

- encryption:
  - KMS (at rest)
  - HTTPS (in transit)

---

## Shards

Shard = **unit of throughput + ordering**

- 1 shard:
  - write: **1 MB/s lub 1000 records/s**
  - read:
    - standard: **2 MB/s shared**
    - EFO: **2 MB/s per consumer**

- partition key:
  - decyduje do którego shardu trafia rekord (hash)
  - ⇒ ordering tylko w obrębie shardu

👉 więcej shardów:
- + większy throughput
- + większy parallelism
- - słabszy global ordering

> [!exam]
> throughput problem → increase shards  
> hot partition → zmień partition key

---

## Capacity modes

### Provisioned
- ręcznie ustawiasz liczbę shardów
- pełna kontrola + niższy koszt przy stabilnym ruchu

### On-Demand
- auto scaling shardów
- lepsze dla nieprzewidywalnego trafficu

> [!exam]
> unknown / spiky traffic → on-demand

---
## Consumers

### Standard consumer
- pull model
- współdzielony throughput (2 MB/s per shard)

---
### Enhanced Fan-Out (EFO)
- dedykowany throughput per consumer
- ~2 MB/s per shard **per consumer**
- niższy latency (~70 ms)

👉 gdy masz wielu niezależnych consumerów

---
## Offset / Checkpointing

- consumer zarządza offsetem (sequence number)
- checkpoint zwykle w:
  - DynamoDB
  - KCL (Kinesis Client Library)

👉 pozwala na:
- resume
- replay
- fault recovery

---
## Scaling

- manual:
  - split / merge shards

- on-demand:
  - AWS skaluje automatycznie

---
## KDS vs SQS

SQS → queue (task processing)  
KDS → stream (event pipeline)

| Cecha | SQS | KDS |
|------|-----|-----|
| model | queue | append-only log |
| retention | do 14 dni | do 365 dni |
| replay | ❌ | ✅ |
| wielu konsumentów | ❌ (1 msg → 1 consumer) | ✅ |
| ordering | FIFO tylko | per shard |

---

## Jak działa (dokładniej)



![[Pasted image 20260223185925.png]]

```
SQS  →  task queue, każda wiadomość przetwarza jeden konsument
KDS  →  analityka real-time, logi, wiele konsumentów czyta to samo
```

---

**Przykład:**

```
kliknięcia użytkowników → KDS → Lambda (real-time analityka)
                               → KDF (zapis do S3)
                               → ElasticSearch (wyszukiwanie)
```
