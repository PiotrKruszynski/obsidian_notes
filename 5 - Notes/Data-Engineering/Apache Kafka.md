---
type: tool
aliases: ["Kafka", "broker komunikatów", "topic", "consumer group", "log zdarzeń", "partycja", "offset", "broker", "KRaft", "Kafka vs Kinesis"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Pozyskiwanie danych i przetwarzanie strumieniowe]]"]
updated: 2026-12-18
---
# Apache Kafka

> [!summary] W jednym zdaniu
> Rozproszony, trwały log zdarzeń: producenci dopisują wiadomości do topiców podzielonych na partycje, a wielu niezależnych odbiorców czyta je we własnym tempie, pamiętając swój offset.

## Czym jest
- Platforma open source do strumieni zdarzeń, powstała w LinkedIn (open source od 2011).
- Log, nie kolejka: wiadomość nie znika po odczytaniu, zostaje do końca retencji (domyślnie 7 dni, można ustawić bez limitu).

## Do czego służy
- Wymiana komunikatów między mikrousługami, śledzenie aktywności, agregacja logów i metryk.
- Wejście dla przetwarzania strumieniowego (Spark Structured Streaming, Flink, Kafka Streams).
- Event sourcing i [[Change Data Capture]] (np. Debezium), pipeline'y danych czasu rzeczywistego.
- Rozdziela systemy (decoupling) i buforuje: gdy odbiorca nie działa, nadrabia zaległości po powrocie.

## Jak działa
- **Topic:** nazwany strumień, podzielony na **partycje**. Każda wiadomość w partycji ma kolejny **offset**.
- **Kolejność** jest gwarantowana tylko w ramach jednej partycji.
- **Broker:** serwer Kafki. Klaster to zwykle co najmniej 3 brokery. Klient łączy się z dowolnym (bootstrap server) i dostaje mapę klastra.
- **Replikacja:** replication factor zwykle 3. Każda partycja ma lidera i repliki. Repliki nadążające tworzą ISR (in-sync replicas). Po awarii lidera nowy jest wybierany z ISR.
- **Producent:** wybiera partycję. Bez klucza rozkłada wiadomości równomiernie (sticky partitioner), z kluczem liczy hash klucza modulo liczba partycji, więc ten sam klucz zawsze trafia do tej samej partycji.
- **acks:** 0 (bez potwierdzenia, najszybciej, możliwa utrata), 1 (potwierdza lider), all (potwierdzają wszystkie ISR, najmocniejsza gwarancja).
- **Konsument i consumer group:** każda partycja jest przypisana do jednego konsumenta w grupie, więc grupa dzieli pracę. Offset jest zapisywany per grupa i partycja. Różne grupy czytają ten sam topic niezależnie.
- **Gwarancje dostarczenia:** at-most-once (commit przed przetworzeniem), at-least-once (commit po przetworzeniu, możliwe duplikaty), exactly-once.
- **Metadane klastra:** dawniej ZooKeeper, dziś KRaft (od Kafki 4.0 jedyny tryb).
- **API:** Producer, Consumer, Streams (przetwarzanie w aplikacji), Connect (konektory do baz i S3), Admin.
- **Format:** Kafka przesyła bajty. Typowo JSON albo Avro ze Schema Registry i ewolucją schematu ([[Data file formats]]).

## Atrybuty jakości
- Skalowanie horyzontalne: więcej partycji i brokerów.
- Wysoka dostępność i tolerancja awarii: replikacja partycji, wybór nowego lidera w sekundach.
- Niskie opóźnienia i wysoka przepustowość: zapis sekwencyjny do logu, batchowanie.
- Koszt: dodatkowy klaster do utrzymania i narzut dla małych projektów.

## Porównania
### Kafka vs AWS Kinesis
| | Kafka | [[Kinesis Data Streams]] |
|---|---|---|
| Model | open source, własny klaster (albo usługa zarządzana, np. MSK) | usługa zarządzana AWS |
| Jednostka skali | partycja topicu | shard strumienia |
| Retencja | konfigurowalna, domyślnie 7 dni, może być bez limitu | domyślnie 24 h, maksymalnie 365 dni |
| Odbiorcy | consumer groups, offsety w Kafce | aplikacje KCL, Lambda, Firehose, Managed Flink |
| Ekosystem | Connect, Streams, Schema Registry | integracje z usługami AWS |
| Operacje | utrzymanie klastra po twojej stronie | brak administracji, opłata za shardy lub ruch |
| Wspólne | trwały log, klucz partycjonowania, kolejność w partycji lub shardzie, wielu odbiorców | |

### Kafka vs Spark Structured Streaming
| | Kafka | Spark Structured Streaming |
|---|---|---|
| Rola | transport i trwały magazyn zdarzeń (broker) | silnik obliczeń na strumieniu |
| Co robi | przyjmuje, przechowuje i udostępnia wiadomości | agregacje, joiny, okna czasowe, stan |
| Stan | log z retencją i offsety grup | checkpointing stanu i postępu |
| Model | zdarzenie po zdarzeniu | micro-batch, strumień jako tabela |
| Relacja | źródło i ujście danych dla Sparka | konsument Kafki |

To nie konkurenci: Kafka dostarcza zdarzenia, Spark je przetwarza. Odpowiednikiem Sparka po stronie Kafki jest biblioteka Kafka Streams.

## Na egzaminie
- Czym jest, do czego służy i jak działa Apache Kafka?
- Omów architekturę i podstawowe cechy platformy Apache Kafka.
- Porównaj Kafka z AWS Kinesis oraz ze Spark Streaming i Structured Streaming.

## Recepty
- [[Uruchom Kafkę w Dockerze i wyślij pierwsze wiadomości]]

## Źródła
- [[PW Pozyskiwanie danych i przetwarzanie strumieniowe]] (prezentacja Kafka - wprowadzenie)
- kolumna Kinesis w tabeli: sesja LLM, Claude Fable 5.2
