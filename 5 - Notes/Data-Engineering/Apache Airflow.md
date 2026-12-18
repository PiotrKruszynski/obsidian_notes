---
type: tool
aliases: ["Airflow", "DAG", "orkiestracja", "orkiestrator", "MWAA", "workflow orchestration"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Projektowanie rozwiązań Big Data]]"]
updated: 2026-12-18
---
# Apache Airflow

> [!summary] W jednym zdaniu
> Platforma do orkiestracji: potoki danych definiuje się w Pythonie jako grafy zadań (DAG), a Airflow uruchamia je wg harmonogramu, pilnuje zależności, ponawia nieudane kroki i pokazuje stan w interfejsie.

## Czym jest
- Projekt open source, powstał w Airbnb (2014), dziś w Apache. W AWS dostępny jako usługa zarządzana MWAA.
- Orkiestrator, nie silnik obliczeń: sam nie transformuje dużych danych, tylko zleca pracę innym systemom (Spark, Glue, EMR, baza, dbt).

## Do czego służy
- Harmonogram i zależności wsadowych potoków [[ETL]] i ELT: "najpierw pobierz, potem przetwórz, na końcu załaduj i sprawdź jakość".
- Ponawianie po błędach, alerty, uzupełnianie zaległych okresów (backfill).
- W wymaganiach platformy danych to obszar "automatyzacja i orkiestracja" ([[Data platform]]).

## Jak działa
- **DAG:** skierowany graf acykliczny zadań, zapisany jako plik Pythona, z harmonogramem.
- **Task i operator:** zadanie to instancja operatora (BashOperator, PythonOperator, operatory dla Sparka, EMR, Glue, S3). **Sensor** czeka na zdarzenie, np. pojawienie się pliku.
- **Scheduler** decyduje, co i kiedy uruchomić. **Executor** wykonuje zadania (lokalnie, na workerach Celery albo w podach Kubernetes).
- **Baza metadanych** trzyma stan przebiegów, a **webserver** pokazuje DAG-i, logi i historię.
- Zadania powinny być idempotentne, żeby ponowienie i backfill dawały ten sam wynik.

## Kiedy nie
- Przetwarzanie strumieniowe i reakcja w milisekundach.
- Przekazywanie dużych danych między zadaniami (zadania wymieniają tylko małe metadane).

## Porównania
- Z [[Apache NiFi]]: NiFi przesyła i przekształca dane w przepływie ciągłym, Airflow planuje i nadzoruje joby wsadowe.
- Z [[AWS Glue]] i [[Apache Spark]]: to one przetwarzają dane, Airflow je uruchamia w odpowiedniej kolejności.

## Na egzaminie
- Czym jest, do czego służy i jak działa Apache Airflow?

## Źródła
- sesja LLM, Claude Fable 5.2. Airflow jest w stosie technologicznym projektu ([[PW Projektowanie rozwiązań Big Data]]), ale w materiałach z zajęć nie ma o nim prezentacji.
