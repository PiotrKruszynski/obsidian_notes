---
type: source
aliases: ["Projektowanie rozwiązań Big Data", "projekt grupowy Big Data"]
domain: zrodla
raw: ~/projects/big-data-pw/Projektowanie rozwiązań Big Data/
przedmiot: Projektowanie rozwiązań Big Data
tags: ["pw-bigdata"]
status: ok
sources: []
updated: 2026-12-18
---
# PW Projektowanie rozwiązań Big Data

Prowadzący: Damian Warszawski. Pliki: prezentacja `projektowanie-rozwiązań-big-data.pdf` (59 slajdów), diagramy `data-mesh.png` i `przeglad_technologii.png`, kopia repozytorium `projektowanie_big_data` (skrypty labów, instrukcje projektu).

## O czym były zajęcia
- Organizacje napędzane danymi i charakterystyka platformy danych (różnorodność, skala, szybkość, jakość, dostępność, bezpieczeństwo).
- Wymagania funkcjonalne i niefunkcjonalne, sześć atrybutów jakości.
- Ewolucja: hurtownie (pierwsza generacja), jezioro danych na Hadoopie i S3 (druga), lakehouse (trzecia).
- Otwarte formaty danych i formaty tabel, strefy jeziora, klasy dostępu S3, katalog danych.
- Architektury Lambda i Kappa, Change Data Capture, nowoczesna platforma danych, integracja LLM (bazy wektorowe, RAG, MCP).
- Laby na AWS: konwersja JSON do Parquet w Glue, analiza w Athenie, batch na EMR, stream na Kinesis, Lambdzie i Flinku.

## Nowe pojęcia
[[Data platform]], [[Quality attributes of Big Data systems]], [[Data warehouse]], [[Data Lake]], [[Data lakehouse]], [[Open table formats]], [[Data file formats]], [[Parquet]], [[Block vs file vs object storage]], [[Data catalog]], [[Lambda vs Kappa architecture]], [[Change Data Capture]], [[Data Mesh]], [[Egzamin PW - pytania problemowe]]

## Recepty z labów
[[Skonwertuj JSON do Parquet w AWS Glue]], [[Utwórz tabelę w Athenie na danych Parquet]], [[Uruchom job PySpark na EMR przez add-steps]], [[Zbuduj strumień Kinesis, Lambda i Managed Flink]]

## Co mówi prowadzący inaczej niż wiki
- HDFS nazywa magazynem blokowym i zestawia z S3 jako magazynem obiektowym. Tak jest to ujęte w [[Block vs file vs object storage]].
- [ ] W stosie technologicznym projektu jest "Kinesis Data Analytics". Usługa nazywa się dziś Amazon Managed Service for Apache Flink i pod tą nazwą występuje w labie.

## Do zrobienia
- Projekt grupowy (2-3 osoby albo indywidualnie): proces ETL lub ELT wsadowy i strumieniowy na AWS, dokumentacja 2-5 stron z diagramem komponentów, opisem transformacji, metryk i wizualizacji, numer konta AWS. Akceptacja projektu jest warunkiem podejścia do egzaminu ustnego.
- Terminy ze slajdu "Harmonogram": pierwszy zjazd 5-6.12 (planowanie pracy grupowej), drugi zjazd 19-20.12 (wg układu slajdu to termin składania projektów grupowych), egzaminy ustne 16-17.01. Slajd jest w tej części nieczytelny po ekstrakcji, a plik `src/instrukcje/harmonogram.md` w repozytorium ma daty z 2024 roku, więc termin trzeba potwierdzić u prowadzącego.
- Alternatywa dla chętnych: indywidualna praca końcowa z obroną.
