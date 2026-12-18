---
type: concept
aliases: ["OLTP", "OLAP", "Online Transaction Processing", "Online Analytical Processing", "przetwarzanie transakcyjne i analityczne"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: seed
sources: ["sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# OLTP vs OLAP

> [!summary] W jednym zdaniu
> OLTP to obsługa wielu krótkich transakcji na pojedynczych rekordach (systemy operacyjne, zapis wierszowy), a OLAP to zapytania analityczne agregujące dużą część danych (hurtownia, zapis kolumnowy).

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Powiązane
- [[ETL]] - przenosi dane z systemów OLTP do OLAP
- [[Data warehouse]] - typowy system OLAP
- [[Parquet]] - zapis kolumnowy pod zapytania OLAP
- [[Transakcje i ACID]] - fundament OLTP

## Do uzupełnienia przy ingest
- [[2026-04-19 big data]] - Postgres a hurtownia, przejście na formaty kolumnowe
- DDIA, dzień 5 (`2 - Source Materials/DDIA - Poranna lektura`)
