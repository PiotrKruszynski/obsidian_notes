---
type: tool
aliases: ["Snowflake Data Cloud", "virtual warehouse", "hurtownia Snowflake"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Chmury obliczeniowe CBD]]"]
updated: 2026-12-18
---
# Snowflake

> [!summary] W jednym zdaniu
> Chmurowa hurtownia danych z rozdzielonym storage i compute: dane leżą raz, a zapytania wykonują niezależnie skalowane virtual warehouses.

## Z zajęć
- **Warehouse** w Snowflake oznacza compute, a nie magazyn danych.
- **Role** są kluczowe: uprawnienia do obiektów przypisuje się rolom, ludzie się zmieniają, role zostają.
- Ma własny katalog (Horizon Catalog) i formaty tabel ([[Data catalog]], [[Open table formats]]).
- Zbiór TPC-H służy do testowania baz danych.
- [[dbt]] jest dostępny w Snowflake. Integrację z GitHubem włącza się obiektem `API INTEGRATION`:
```sql
create or replace api integration github
    api_provider = git_https_api
    api_allowed_prefixes = ('https://github.com')
    enabled = true
    allowed_authentication_secrets = all;
SHOW API INTEGRATIONS;
```

## Porównania
[[Data warehouse]] w modelu SaaS ([[Cloud service models]]). Odpowiednik w AWS: [[Amazon Redshift]].

## Źródła
- [[PW Chmury obliczeniowe CBD]] (notatki własne: [[2026-06-26 chmury obliczeniowe]])
- zdanie o rozdzieleniu storage i compute: sesja LLM, Claude Fable 5.2
