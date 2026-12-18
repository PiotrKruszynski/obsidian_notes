---
type: concept
aliases: ["Apache Parquet", "format kolumnowy", "columnar format", "columnar storage", "formaty kolumnowe"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: seed
sources: ["sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Parquet

> [!summary] W jednym zdaniu
> Kolumnowy format plików: wartości jednej kolumny leżą obok siebie, więc zapytanie analityczne czyta tylko potrzebne kolumny, a dane dobrze się kompresują.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Powiązane
- [[OLTP vs OLAP]] - zapis wierszowy a kolumnowy
- [[Amazon Athena]] - płacisz za przeskanowane dane, więc Parquet i partycjonowanie obniżają koszt
- [[Open table formats]] - formaty tabel budowane na plikach Parquet

## Do uzupełnienia przy ingest
- [[2026-04-19 big data]] - formaty kolumnowe w rozwiązaniach analitycznych, koszt zapytań w Athenie
- DDIA, dzień 5 (`2 - Source Materials/DDIA - Poranna lektura`)
