---
type: concept
aliases: ["platforma danych", "nowoczesna platforma danych", "wymagania funkcjonalne platformy danych", "data governance", "obserwowalność", "orkiestracja"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["[[PW Projektowanie rozwiązań Big Data]]"]
moje_slowami: false
updated: 2026-12-18
---
# Data platform

> [!summary] W jednym zdaniu
> Zestaw procesów i narzędzi, który prowadzi dane od źródeł przez pozyskiwanie i przechowywanie do konsumpcji, z zarządzaniem, orkiestracją i monitorowaniem w tle.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Przepływ w nowoczesnej platformie
- **Źródła:** aplikacje, operacyjne bazy danych, magazyny obiektowe, IoT.
- **Pozyskiwanie:** system strumieniowy i system wsadowy.
- **Przechowywanie:** jezioro danych (data lake) z metadanymi (katalog).
- **Serwowanie i konsumpcja:** hurtownia danych, wyszukiwanie, analityka BI, aplikacje, notebooki.
- **W poprzek:** zarządzanie, monitorowanie, orkiestracja.

Raporty i dashboardy to wierzchołek góry lodowej. Pod spodem są pozyskiwanie, przechowywanie, czyszczenie, jakość, katalogowanie i bezpieczeństwo.

## Wymagania funkcjonalne
- **Pozyskiwanie:** połączenie z różnymi źródłami (relacyjne, NoSQL, API, pliki, kolejki), bezpieczeństwo połączeń, tryby ekstrakcji (wsadowa pełna lub przyrostowa, strumieniowa ciągła), wstępne transformacje, ewolucja schematów, ładowanie do Parquet, ORC lub Avro, obsługa błędów (kwarantanna DLQ, ponawianie), skalowalność horyzontalna.
- **Przechowywanie** i **konsumpcja:** osobne slajdy, tylko jako diagramy.

## Wymagania niefunkcjonalne
- **Zarządzanie (data governance):** katalog i metadane, bezpieczeństwo (RBAC, ABAC, szyfrowanie), jakość danych (walidacja, profilowanie, monitorowanie), zgodność (retencja, RODO).
- **Automatyzacja (orchestration):** zarządzanie potokami (DAG-i, planowanie, automatyzacja ETL i ELT), zarządzanie zasobami, odporność (obsługa awarii, ponowienia).
- **Obserwowalność:** monitorowanie i alerty, śledzenie i logowanie, diagnozowanie wąskich gardeł.
- Atrybuty jakości: [[Quality attributes of Big Data systems]].

## Cechy platformy
Różnorodność formatów, skala (terabajty, petabajty), szybkość i aktualność (strumień, autoskalowanie), jakość i spójność (dane surowe i agregaty, dane niemutowalne), użyteczność ([[Data Mesh]], modelowanie Kimballa, Data Vault), dostępność (samoobsługa, [[Data catalog]], warstwa semantyczna), bezpieczeństwo (PII, RBAC, ABAC, ReBAC).

## Integracja z LLM
Bazy wektorowe (embedding, indeks, wyszukiwanie podobieństwa), RAG, Graph RAG, Model Context Protocol.

## Źródła
- [[PW Projektowanie rozwiązań Big Data]]
