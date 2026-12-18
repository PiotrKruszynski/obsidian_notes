---
type: concept
aliases: ["data mesh", "siatka danych", "dane jako produkt", "data as a product", "federated governance"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["[[PW Projektowanie rozwiązań Big Data]]", "sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Data Mesh

> [!summary] W jednym zdaniu
> Zdecentralizowana architektura danych: zamiast jednego centralnego zespołu i jeziora każda domena biznesowa sama odpowiada za swoje dane analityczne i udostępnia je innym jako produkt.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Cztery cechy
- **Dane zarządzane w ramach domeny:** właścicielem danych jest zespół domenowy (np. Identity, Sales, Marketing), który zna ich znaczenie.
- **Dane jako produkt:** domena publikuje zbiory o znanej jakości, z opisem, schematem i właścicielem, tak żeby inni mogli z nich korzystać bez pytania.
- **Samoobsługowa platforma danych:** wspólna infrastruktura (magazyn, silniki, katalog), dzięki której domeny nie budują wszystkiego od zera.
- **Federalizacja zarządzania:** część zasad ustala domena, a część obowiązuje wszystkich i pilnuje jej zespół platformy.

## Przykład z zajęć
- Płaszczyzna operacyjna: domeny Identity, Sales, Marketing i Księgowość mają własne bazy Postgres.
- Płaszczyzna analityczna: domena Identity replikuje surowe dane klientów i publikuje wersję znormalizowaną (ETL w Sparku). Sales publikuje dzienną agregację transakcji (SQL w Trino). Marketing buduje metryki z produktów obu domen.
- Polityki: wewnątrz domeny definiuje je domena, a polityki dla wszystkich domen inżynier platformy.

## Data Mesh a Data Lake
| | Scentralizowany Data Lake | Data Mesh |
|---|---|---|
| Właściciel danych | centralny zespół danych | zespoły domenowe |
| Wąskie gardło | zespół centralny | brak, ale potrzebna dojrzałość zespołów |
| Technologia | jedno repozytorium | wspólna platforma, wiele produktów danych |
| Ryzyko | "bagno danych", brak kontekstu | duplikacja, niespójne standardy bez federacji |

Data Mesh to podejście organizacyjne. Produkty danych mogą fizycznie leżeć w [[Data Lake]] albo [[Data lakehouse]].

## Na egzaminie
- Omów podstawowe cechy architektury danych Data Mesh.

## Źródła
- [[PW Projektowanie rozwiązań Big Data]] (slajd "Użyteczność i wartość dla biznesu", diagram data-mesh.png)
- tabela porównawcza: sesja LLM, Claude Fable 5.2
