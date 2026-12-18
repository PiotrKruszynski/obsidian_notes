---
type: concept
aliases: ["CDC", "przechwytywanie zmian", "Debezium", "log-based CDC"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["[[PW Projektowanie rozwiązań Big Data]]", "[[PW Pozyskiwanie danych i przetwarzanie strumieniowe]]", "sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Change Data Capture

> [!summary] W jednym zdaniu
> Technika przenoszenia zmian z bazy operacyjnej do innych systemów na bieżąco: każda operacja INSERT, UPDATE i DELETE jest odczytywana z dziennika zmian bazy i publikowana jako zdarzenie.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Jak to działa (schemat z zajęć)
1. Operacyjna baza danych zapisuje zmiany w swoim dzienniku (changelog, replika).
2. Debezium czyta dziennik i zamienia każdą zmianę na zdarzenie.
3. Zdarzenia trafiają do [[Apache Kafka]].
4. Procesowanie strumieniowe albo konsumenci zapisują je do miejsca przeznaczenia: kolejki danych, magazynu metadanych, jeziora danych.
5. Całość spinają zarządzanie, orkiestracja i monitorowanie.

## Dwa podejścia
| | CDC z dziennika (log-based) | Odpytywanie (query-based) |
|---|---|---|
| Jak | czyta log transakcji bazy | cyklicznie `SELECT ... WHERE updated_at > ostatni` |
| Opóźnienie | sekundy | zależy od harmonogramu |
| Obciążenie źródła | małe | zapytania obciążają bazę |
| Usunięcia | widoczne | niewidoczne bez dodatkowych zabiegów |
| Koszt wdrożenia | wyższy (konektor, Kafka, uprawnienia do logu) | niski |

Narzędzia: Debezium z Kafka Connect, w AWS [[DMS AWS Database Migration Service]].

## Kiedy
Hurtownia lub jezioro potrzebuje świeżych danych z bazy operacyjnej bez obciążania jej ciężkimi zapytaniami. To alternatywa dla wsadowego [[ETL]]. Typowa odpowiedź na pytanie problemowe "BI potrzebuje nowych danych z relacyjnej bazy": [[Egzamin PW - pytania problemowe]].

## Źródła
- [[PW Projektowanie rozwiązań Big Data]] (slajd "Change Data Capture"), [[PW Pozyskiwanie danych i przetwarzanie strumieniowe]] (zastosowania Kafki)
- tabela dwóch podejść: sesja LLM, Claude Fable 5.2
