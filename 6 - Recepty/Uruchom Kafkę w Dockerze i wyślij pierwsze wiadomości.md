---
type: recipe
aliases: ["kafka docker", "kafka console producer", "kafka console consumer", "kafka-topics"]
domain: recepty
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW Pozyskiwanie danych i przetwarzanie strumieniowe]]"]
updated: 2026-12-18
narzedzie: Apache Kafka
przetestowane: 
---
# Uruchom Kafkę w Dockerze i wyślij pierwsze wiadomości

## Cel
Lokalny broker Kafki (tryb KRaft) w kontenerze, jeden topic, producent i konsument z linii komend.

## Kroki / komendy
```shell
# w katalogu kafka_wstep z materiałów zajęć
docker compose up -d            # kafka (apache/kafka:3.8.0), kafka-ui na http://localhost:8080

# topic z 3 partycjami
docker exec kafka-wstep /opt/kafka/bin/kafka-topics.sh --create \
  --topic aircheck.weather.raw --bootstrap-server kafka-wstep:9092 \
  --partitions 3 --replication-factor 1

# producent interaktywny (Ctrl+D kończy)
docker exec -it kafka-wstep /opt/kafka/bin/kafka-console-producer.sh \
  --topic aircheck.weather.raw --bootstrap-server kafka-wstep:9092
> {"city":"Warszawa","temp":22}

# konsument w drugim terminalu, od początku logu
docker exec kafka-wstep /opt/kafka/bin/kafka-console-consumer.sh \
  --topic aircheck.weather.raw --bootstrap-server kafka-wstep:9092 --from-beginning
```

## Weryfikacja
- Konsument wypisuje wiadomości producenta. Drugi konsument bez grupy dostaje te same wiadomości, bo log ich nie usuwa.

## Typowe błędy
- Konsument bez `--from-beginning` widzi tylko nowe wiadomości.
- Kolejność jest zachowana w partycji, nie w całym topicu.

Pojęcia: [[Apache Kafka]]. Flaga `--from-beginning` w ostatniej komendzie: sesja LLM, reszta ze slajdów.
