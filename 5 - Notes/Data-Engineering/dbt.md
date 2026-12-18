---
type: tool
aliases: ["data build tool", "dbt Core", "dbt-core", "modele dbt"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Chmury obliczeniowe CBD]]"]
updated: 2026-12-18
---
# dbt

> [!summary] W jednym zdaniu
> Narzędzie do transformacji danych w SQL wewnątrz hurtowni (krok T w ELT): modele to zapytania SELECT, które dbt materializuje jako tabele lub widoki, z testami, dokumentacją i grafem zależności.

## Czym jest
- data build tool, rdzeń open source (dbt-core). Na zajęciach uruchamiany w [[Snowflake]], w którym jest dostępny natywnie.
- Przenosi do pracy z SQL praktyki programistów: kod w repozytorium, testy, dokumentacja.

## Jak działa
- **Trzy rodzaje obiektów:** models (transformacje), seeds (słowniki ładowane z plików CSV), sources (deklaracje tabel źródłowych: baza, schemat).
- **Model** to plik SQL z jednym SELECT. Modele zależą od siebie i to one są najważniejszymi bytami projektu.
- **Materializacja** to sposób zapisu modelu (widok, tabela, przyrostowo).
- **Convention over configuration:** struktura katalogów ma znaczenie, a konfigurację ustawia się na poziomie projektu lub katalogu. dbt traktuje każdy katalog jak warstwę, np. bronze, silver, gold ([[Medallion architecture]]).
- **`profiles.yml`** z danymi połączenia nie trafia do gita (katalog domowy albo poza repozytorium).
- **Komendy:** `dbt seed`, `dbt run`, `dbt docs generate`.
- **Lineage:** dokumentacja pokazuje, co z czego jest zbudowane ([[Data lineage]]).
- **dbt hub:** pakiety rozszerzeń, np. `dbt_expectations` (gotowe testy jakości) i `elementary` (monitoring, dashboard).

## Miejsce w pipeline
Krok transformacji w ELT ([[ETL]]): dane są już w hurtowni, dbt buduje z nich kolejne warstwy.

## Źródła
- [[PW Chmury obliczeniowe CBD]] (notatki własne z 26-27.06.2026: [[2026-06-26 chmury obliczeniowe]])
