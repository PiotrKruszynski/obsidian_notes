---
type: tool
aliases: ["SageMaker", "AWS SageMaker", "SageMaker AI"]
domain: aws
tags: ["pw-bigdata"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Projektowanie rozwiązań Big Data]]"]
updated: 2026-12-18
---
# Amazon SageMaker

> [!summary] W jednym zdaniu
> Zarządzana platforma AWS do całego cyklu uczenia maszynowego: przygotowanie danych, trenowanie modeli na wynajętych instancjach, wdrożenie jako endpoint i monitorowanie.

## Czym jest
- Zestaw usług ML bez własnej infrastruktury. Od końca 2024 klasyczna usługa występuje pod nazwą Amazon SageMaker AI.

## Do czego służy
- Trenowanie i strojenie modeli na dużych danych, wdrażanie modeli na produkcję, automatyzacja potoków ML (MLOps).
- W stosie technologicznym projektu z zajęć jest obok Spark ML jako narzędzie do uczenia maszynowego.

## Jak działa
- **Przygotowanie:** notatniki w SageMaker Studio, zadania przetwarzania danych, Feature Store.
- **Trening:** zadanie treningowe uruchamia kontener z algorytmem (wbudowanym albo własnym) na wybranych instancjach, czyta dane z [[Amazon S3]] i zapisuje tam artefakt modelu. Po zakończeniu instancje są zwalniane. Jest też automatyczne strojenie hiperparametrów.
- **Wdrożenie:** endpoint czasu rzeczywistego z autoskalowaniem, inferencja serverless albo wsadowa (batch transform).
- **MLOps:** Pipelines (potok kroków), Model Registry (wersje modeli), Model Monitor (dryf danych i jakości).
- **Gotowe modele:** JumpStart, w tym modele do dostrojenia ([[Transfer learning]]).
- Opłata za czas pracy instancji w każdej fazie.

## Kiedy nie
Mały model trenowany lokalnie w scikit-learn; zespół bez AWS (alternatywy: MLflow, Databricks, Vertex AI).

## Na egzaminie
- Czym jest, do czego służy i jak działa Amazon SageMaker?

## Źródła
- sesja LLM, Claude Fable 5.2. Na zajęciach SageMaker jest tylko na liście narzędzi projektu ([[PW Projektowanie rozwiązań Big Data]]).
