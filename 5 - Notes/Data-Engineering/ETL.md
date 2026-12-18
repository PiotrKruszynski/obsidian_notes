---
type: concept
aliases: ["ELT", "Extract Transform Load", "ETL vs ELT", "ekstrakcja transformacja ładowanie", "pipeline danych"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# ETL

> [!summary] W jednym zdaniu
> Proces przenoszenia danych ze źródeł do miejsca analizy w trzech krokach: extract (pobierz), transform (przekształć), load (załaduj). W ELT dwa ostatnie kroki są zamienione: surowe dane trafiają do celu i dopiero tam są transformowane.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Jak to działa
- **Extract:** pełny zrzut albo przyrostowo (po znaczniku czasu lub przez CDC, czyli change data capture)
- **Transform:** czyszczenie, ujednolicenie typów, deduplikacja, joiny, agregacje, maskowanie danych osobowych
- **Load:** zapis do [[Data warehouse]] albo [[Data Lake]], zwykle w formacie kolumnowym ([[Parquet]])
- **Tryb:** batch (wg harmonogramu) albo streaming (np. [[Apache Kafka]] i Spark Structured Streaming)
- Dobry pipeline jest idempotentny ([[indepotensy|idempotencja]]): ponowne uruchomienie daje ten sam wynik, bez duplikatów

## Porównanie / kiedy co
| | ETL | ELT |
|---|---|---|
| Gdzie transformacja | w osobnym silniku, przed załadowaniem | w systemie docelowym, po załadowaniu (SQL, [[dbt]]) |
| Surowe dane w celu | nie | tak, transformację można puścić od nowa |
| Schemat | ustalony przed zapisem (schema-on-write) | często nakładany przy odczycie (schema-on-read) |
| Typowe środowisko | klasyczna hurtownia, dane wrażliwe | Snowflake, BigQuery, Databricks, data lake |

Zobacz też [[Schema-on-write vs Schema-on-read]] i [[OLTP vs OLAP]] (ETL przenosi dane z systemów OLTP do OLAP).

## Na rozmowie
- **Pytanie:** "Czym różni się ETL od ELT i co byś wybrał?"
- **Dobra odpowiedź (3 zdania):** Różni je miejsce transformacji: w ETL dane są przekształcane przed załadowaniem, w ELT po załadowaniu, już w systemie docelowym. ELT zostawia surowe dane, więc transformację można poprawić i uruchomić ponownie. ETL wybieram, gdy surowych danych nie wolno ładować do celu (np. dane osobowe) albo gdy obliczenia w systemie docelowym są drogie.

> [!warning] Pułapka
> "ETL to Glue". ETL to proces, a Glue, dbt i Spark to narzędzia, które go realizują. Orkiestrator (np. Airflow) niczego nie transformuje, tylko uruchamia kroki w ustalonej kolejności.

## Narzędzia, które to realizują
- [[AWS Glue]] - serverless joby Spark i Python oraz Data Catalog
- [[dbt]] - krok T w ELT: transformacje SQL wewnątrz hurtowni
- [[Apache Spark]] - silnik transformacji, batch i streaming
- [[Amazon EMR]] - zarządzany klaster Spark i Hadoop, gdy potrzebna pełna kontrola
- [[DMS AWS Database Migration Service]] - kroki E i L przy migracji i replikacji baz (CDC)

## Recepty
- jeszcze brak; powstaną przy ingest labów z zajęć

## Źródła
- sesja LLM, Claude Fable 5.2 (treść do sprawdzenia z materiałami z zajęć)
- w źródłach vaultu: DDIA, dzień 5 i dzień 23 (`2 - Source Materials/DDIA - Poranna lektura`)
