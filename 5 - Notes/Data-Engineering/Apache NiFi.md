---
type: tool
aliases: ["NiFi", "FlowFile", "procesor NiFi", "backpressure", "Data Provenance", "NiagaraFiles"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["[[PW Pozyskiwanie danych i przetwarzanie strumieniowe]]", "[[PW HBD Apache Hadoop 2]]"]
updated: 2026-12-18
---
# Apache NiFi

> [!summary] W jednym zdaniu
> System do automatyzacji przepływu danych między systemami: flow składa się w przeglądarce z gotowych procesorów połączonych kolejkami, bez pisania kodu.

## Czym jest
- Powstał w NSA jako NiagaraFiles (od 2006), kod otwarto w 2014, projekt najwyższego poziomu Apache od 2015. Serwer w Javie.
- Realizuje procesy [[ETL]]: wyodrębnienie, transformacja, ładowanie, w czasie zbliżonym do rzeczywistego.

## Do czego służy
- Routing i przesyłanie danych między systemami (JSON do bazy, FTP do HDFS, Kafka do Elasticsearch).
- Prosty ETL: parsowanie, ekstrakcja, konwersja formatów, wzbogacanie.
- Integracja starych systemów, IoT, telemetria (agenci MiNiFi na urządzeniach).
- Nie służy do obliczeń rozproszonych (GROUP BY na miliardach rekordów to praca dla [[Apache Spark]]) ani do złożonych agregacji w oknach czasowych (Flink, Spark Structured Streaming).

## Jak działa
- **FlowFile:** paczka danych: content (bajty, trzymane na dysku w content repository) i attributes (metadane klucz-wartość). Metafora: koperta z naklejkami.
- **Procesor:** krok na canvasie: odczyt, transformacja, routing albo zapis. Są ich setki: GetFile, PutFile, InvokeHTTP, ConsumeKafka, PublishKafka, PutHDFS, PutS3Object, RouteOnAttribute, SplitJson, EvaluateJsonPath, ConvertRecord.
- **Relacja:** nazwane wyjście procesora (success, failure, original), które kieruje FlowFile dalej.
- **Connection:** kolejka między procesorami. **Backpressure:** po przekroczeniu progu (domyślnie 10 000 FlowFile lub 1 GB) NiFi wstrzymuje procesor nadający.
- **Flow Controller** zarządza zasobami i harmonogramem, **Process Group** grupuje procesory, **Controller Services** to współdzielone połączenia.
- **Expression Language** do reguł i atrybutów, np. `${temperature:toDecimal():gt(25)}`.
- **Data Provenance:** pełna historia każdego FlowFile (CREATE, RECEIVE, ROUTE, SEND, DROP), ważna dla audytu.
- **NiFi Registry** wersjonuje przepływy. NiFi 2.x pozwala pisać procesory w Pythonie.
- Instalacja: pojedyncza instancja, klaster, Docker, Kubernetes.

## Zalety i ograniczenia
- Operacyjność od razu (interfejs, monitoring, provenance), odporność (trwałe kolejki, ponawianie), setki integracji.
- Buforuje tylko lokalnie. Trwały, rozproszony log zdarzeń i miliony zdarzeń na sekundę to [[Apache Kafka]].

## Na egzaminie
- Czym jest, do czego służy i jak działa Apache NiFi?

## Recepty
- [[Uruchom NiFi w Dockerze]]

## Źródła
- [[PW Pozyskiwanie danych i przetwarzanie strumieniowe]] (NiFi - wprowadzenie, ćwiczenia CW1-CW6), [[PW HBD Apache Hadoop 2]] (08 - Apache NiFi)
