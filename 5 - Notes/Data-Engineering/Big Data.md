---
type: concept
aliases: ["3V", "Volume Velocity Variety", "Lambda architecture", "Kappa architecture", "batch vs streaming", "6V", "Veracity Value Variability", "Big Data vs HPC"]
domain: data-engineering
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW Wprowadzenie do technologii Big Data]]", "[[PW HBD Apache Hadoop 1]]"]
moje_slowami: false
updated: 2026-12-18
created: 2026-06-09
---
# Big Data

> [!summary] W jednym zdaniu
> Zbiory danych o tak dużym wolumenie, szybkości napływu lub różnorodności, że tradycyjne systemy na jednej maszynie sobie z nimi nie radzą i potrzebne jest przetwarzanie rozproszone.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Definicja i V
- Gartner (Doug Laney, 2001): "high-volume, high-velocity and high-variety information assets", które wymagają opłacalnych, nowych form przetwarzania.
- **3V:** Volume (wolumen), Velocity (szybkość napływu), Variety (różnorodność: dane ustrukturyzowane, półustrukturyzowane, nieustrukturyzowane).
- **6V:** dochodzą Veracity (wiarygodność), Value (wartość dla biznesu), Variability (zmienność form i znaczeń).

## Big Data vs HPC
| | Big Data | HPC |
|---|---|---|
| Dane | dużo (ponad 1 TB) | mniej |
| Obliczenia | mniej | dużo |
| Sprzęt | tani, zwykłe serwery | specjalizowane klastry, superkomputery |
| Awarie | odporność wbudowana | mała odporność |

## Co warto umieć powiedzieć
- Hadoop to jedno z narzędzi Big Data (wsadowe), a nie synonim. NoSQL to model bazy, nie Big Data.
- Skala zmienia wszystko: 1 s na rekord przy miliardzie rekordów to 32 lata na jednym rdzeniu i 2,5 dnia na 4800 rdzeniach.
- Big Data nie odpowiada na pytania, których nie umiemy zadać, i kosztuje (sprzęt, ludzie, energia).
- Oś czasu: GFS 2003, MapReduce 2004, Hadoop 2006, HBase i Cassandra 2008, MongoDB 2009, Hive 2010, Kafka 2012, Spark 2014.
- Role: administracja (architekci, administratorzy), programowanie (data engineers), analiza (analitycy, data scientists).

## Zagadnienia
- Przetwarzanie: [[Batch vs stream processing]].
- Architektury: [[Lambda vs Kappa architecture]], [[Data Lake]], [[Data warehouse]], [[Data lakehouse]], [[Data Mesh]].
- Wymagania: [[Quality attributes of Big Data systems]].
- Narzędzia: [[Apache Hadoop]], [[Apache Spark]], [[Apache Kafka]].

## Źródła
- [[PW Wprowadzenie do technologii Big Data]], [[PW HBD Apache Hadoop 1]] (01 - Wprowadzenie do Big Data)

## Wcześniejsze notatki

>[! Definition ]
> **Big data** is _high-volume_, _high-velocity_ and _high-variety_ information assets that demand cost-effective, innovative forms of information processing for enhanced insight and decision making.

### 1. **Volume (ilość danych)**
- TB → PB → EB  
    👉 jeden serwer nie wystarcza → potrzebujesz **distributed storage**

### 2. **Velocity (prędkość napływu danych)**
- dane przychodzą ciągle (streaming, logi, IoT)  
    👉 nie możesz robić tylko batch → potrzebujesz **real-time processing**

### 3. **Variety (różnorodność)**
- structured (SQL), semi (JSON), unstructured (logi, obraz)  
    👉 schemat nie jest stały → potrzebujesz **[[Schema-on-write vs Schema-on-read|schema-on-read]] (np. data lake)**

# Architektura systemów Big Data

### 🔹 Batch processing
- dane zbierane i przetwarzane **okresowo / na żądanie**
- brak real-time
👉 mental:
> „najpierw zbierz wszystko → potem policz”

**Przykład:** nocne [[ETL]] na Apache Spark / Hive

### 🔹 Kappa architecture
- wszystko traktujesz jako **stream**
- brak oddzielnego batch layer
👉 mental:
> „masz jeden pipeline → działa ciągle”

**Technologie:**
- [[Apache Kafka]]
- Spark Streaming / Flink
### 🔹 Lambda architecture
- 2 ścieżki:
    - batch (dokładność)
    - speed layer (real-time)
👉 mental:
> „robisz to samo 2 razy (batch + streaming)”

## 🚀 typowa architektura Kappa

![[Pasted image 20260328233109.png]]

**sources → streaming engine → sink**
- input:
    - Kafka / Kinesis / logs
- processing:
    - Spark Streaming
- output:
    - HDFS / DB / dashboards

**Kafka** — kolejka wiadomości. Producenci piszą, konsumenci czytają. Bardzo szybki, rozproszony. Standard w big data.

**Spark Streaming** — odbiera dane w małych porcjach czasowych (micro-batch), przetwarza jak zwykłe RDD/DataFrame.
```python
# co 2 sekundy przetwarzaj nową porcję danych
ssc = StreamingContext(sc, batchDuration=2)
```

**Databases** — np. Cassandra, PostgreSQL, Redis — zapis do bazy.
**Dashboards** — np. Grafana, Kibana — wizualizacja na żywo.
