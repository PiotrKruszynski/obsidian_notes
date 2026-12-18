---
type: concept
aliases: ["formaty danych", "formaty plików", "CSV", "JSON", "XML", "Avro", "Apache Avro", "ORC", "Apache ORC", "JSON vs Parquet", "CSV vs Parquet"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["[[PW Projektowanie rozwiązań Big Data]]", "[[PW Pozyskiwanie danych i przetwarzanie strumieniowe]]", "[[PW HBD Apache Hadoop 2]]", "sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Data file formats

> [!summary] W jednym zdaniu
> CSV, JSON i XML to tekstowe formaty wierszowe czytelne dla człowieka, Avro to binarny format wierszowy ze schematem, a Parquet i ORC to binarne formaty kolumnowe do analityki.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Tabela
| | CSV | JSON | XML | Avro | Parquet | ORC |
|---|---|---|---|---|---|---|
| Zapis | tekst, wierszowy | tekst, wierszowy | tekst, drzewo znaczników | binarny, wierszowy | binarny, kolumnowy | binarny, kolumnowy |
| Schemat | brak (najwyżej nagłówek) | brak, klucze w każdym rekordzie | opcjonalny (XSD) | wbudowany, zapisany w JSON | wbudowany | wbudowany |
| Typy | wszystko jest tekstem | kilka podstawowych, zagnieżdżenia | tekst, zagnieżdżenia | bogate, silne typowanie | bogate, zagnieżdżenia | bogate |
| Czytelny dla człowieka | tak | tak | tak | nie | nie | nie |
| Rozmiar | duży | duży | największy | zwarty | najmniejszy | najmniejszy |
| Odczyt wybranych kolumn | nie | nie | nie | nie | tak | tak |
| Ewolucja schematu | brak | nieformalna | przez XSD | tak (zgodność wsteczna i w przód) | ograniczona | ograniczona |
| Zapis rekord po rekordzie | łatwy | łatwy | łatwy | szybki | paczkami, wolniejszy | paczkami, wolniejszy |
| Typowe użycie | eksport, wymiana prostych tabel | API, logi, zdarzenia, konfiguracja, metadane | systemy legacy, dokumenty | Kafka, dane strumieniowe, wymiana między systemami | data lake, BI, Spark, Athena | Hive (tam najwydajniejszy) |

## Jak odpowiadać na "porównaj X i Y"
1. Tekstowy czy binarny, wierszowy czy kolumnowy.
2. Schemat: brak, opcjonalny czy wbudowany; czy da się go zmieniać.
3. Rozmiar i kompresja.
4. Do czego: zapis pojedynczych zdarzeń (formaty wierszowe) czy skany analityczne (kolumnowe).
5. Przykład użycia z zajęć: JSON z Kaggle przekonwertowany w Glue do Parquet, partycjonowany po dacie i odpytywany w Athenie.

## JSON
- Lekki, czytelny format tekstowy. Elastyczny, bez predefiniowanego schematu.
- Zastosowania: metadane (opisy plików, schematy), dane półstrukturalne (logi, zdarzenia z API), konfiguracja.
- Wady przy dużej skali: duży rozmiar (klucze powtarzane w każdym rekordzie), brak typów, wolne parsowanie.

## Avro
- Binarny format serializacji z wbudowanym schematem. Schemat opisuje strukturę w JSON, dane są zwarte i silnie typowane (int, string, record, enum).
- Kompaktowy i wydajniejszy niż JSON przy dużych wolumenach.
- Zastosowania: dane strumieniowe ([[Apache Kafka]] ze Schema Registry), wymiana danych ze spójnością schematów, ekosystem Hadoop.
- Ewolucja schematu: zgodność wsteczna (nowy konsument czyta stare wiadomości; wolno dodawać pola z wartością domyślną i usuwać pola), w przód (stary konsument czyta nowe) i pełna.

## Parquet i ORC
- Kolumnowe formaty analityczne z wbudowanym schematem i wysoką kompresją.
- Silnik czyta tylko potrzebne kolumny, co przyspiesza analizy i zmniejsza ilość czytanych danych. Szczegóły: [[Parquet]].
- ORC powstał w ekosystemie Hive i tam ma największą wydajność. Parquet jest domyślny w Sparku i w jeziorach danych.

## Na egzaminie
- Opisz i porównaj formaty: JSON, XML albo CSV z Apache Parquet, Apache ORC albo Apache Avro (9 pytań, jedna tabela).
- Omów cechy i zastosowania formatu Avro. Omów cechy i zastosowania formatu JSON.
- Formaty i bazy kolumnowe oraz wierszowe: [[OLTP vs OLAP]].

## Źródła
- [[PW Projektowanie rozwiązań Big Data]] (slajdy "Otwarte formaty danych"), [[PW Pozyskiwanie danych i przetwarzanie strumieniowe]] (Kafka: format danych, ewolucja schematu), [[PW HBD Apache Hadoop 2]] (Hive: ORC)
- kolumny CSV i XML oraz wiersze o rozmiarze i typach: sesja LLM, Claude Fable 5.2
