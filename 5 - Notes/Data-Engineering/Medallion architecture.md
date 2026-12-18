---
type: concept
aliases: ["medallion", "bronze silver gold", "architektura medalionowa", "warstwy bronze silver gold"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Chmury obliczeniowe CBD]]", "[[PW Projektowanie rozwiązań Big Data]]"]
moje_slowami: false
updated: 2026-12-18
---
# Medallion architecture

> [!summary] W jednym zdaniu
> Układ warstw danych w lakehouse: bronze (dane surowe), silver (oczyszczone i ujednolicone), gold (agregaty i modele gotowe dla biznesu).

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Z zajęć
- W projekcie [[dbt]] katalogi modeli odpowiadają warstwom bronze, silver i gold; nazwy można zmienić, bo dbt traktuje każdy katalog jak warstwę.
- Ten sam pomysł w jeziorze danych na S3 nazywa się strefami: landing-zone, raw, trusted, curated ([[Data Lake#Strefy]]).

## Po co
Każda warstwa ma jasny kontrakt jakości, surowe dane zostają do ponownego przeliczenia, a błędy można śledzić wstecz ([[Data lineage]]).

## Źródła
- [[PW Chmury obliczeniowe CBD]] ([[2026-06-26 chmury obliczeniowe]]), [[PW Projektowanie rozwiązań Big Data]]
