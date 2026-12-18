---
type: concept
aliases: ["medallion", "bronze silver gold", "architektura medalionowa", "warstwy bronze silver gold"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: seed
sources: ["sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Medallion architecture

> [!summary] W jednym zdaniu
> Układ warstw danych w lakehouse: bronze (dane surowe), silver (oczyszczone i ujednolicone), gold (agregaty i modele gotowe dla biznesu).

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Powiązane
- [[Data lakehouse]] - gdzie ten układ się stosuje
- [[dbt]] - katalogi modeli często odpowiadają warstwom
- [[ETL]] - każda warstwa to kolejny krok transformacji

## Do uzupełnienia przy ingest
- [[2026-06-26 chmury obliczeniowe]] - katalogi projektu dbt a warstwy bronze, silver, gold
