---
type: concept
aliases: ["lineage", "rodowód danych", "pochodzenie danych"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Chmury obliczeniowe CBD]]", "[[PW Projektowanie rozwiązań Big Data]]"]
moje_slowami: false
updated: 2026-12-18
---
# Data lineage

> [!summary] W jednym zdaniu
> Informacja, skąd pochodzą dane i przez jakie transformacje przeszły, zanim trafiły do tabeli lub raportu.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Z zajęć
- Chcemy widzieć, co jest źródłem raportu i co z czego jest zbudowane.
- Data lineage i data quality to obowiązkowe elementy projektu danych.
- [[dbt]] buduje graf lineage z zależności między modelami (`dbt docs generate`).
- W wymaganiach platformy danych lineage należy do metadanych w katalogu ([[Data catalog]], [[Data platform]]).

## Źródła
- [[PW Chmury obliczeniowe CBD]] ([[2026-06-26 chmury obliczeniowe]]), [[PW Projektowanie rozwiązań Big Data]]
