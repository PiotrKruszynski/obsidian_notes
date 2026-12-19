---
type: concept
aliases: ["Apache Parquet", "format kolumnowy", "columnar format", "columnar storage", "formaty kolumnowe"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Projektowanie rozwiązań Big Data]]", "[[2026-04-19 big data]]", "sesja LLM, Claude Opus 5.5"]
moje_slowami: false
updated: 2026-12-19
---
# Parquet

> [!summary] W jednym zdaniu
> Otwarty, binarny, kolumnowy format plików: wartości jednej kolumny leżą obok siebie, więc zapytanie analityczne czyta tylko potrzebne kolumny, a dane dobrze się kompresują.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Jak to działa
- Plik dzieli się na grupy wierszy, a w nich na kolumny. Schemat i statystyki (minimum, maksimum) są zapisane w pliku.
- Silnik czyta tylko wskazane kolumny i pomija fragmenty, które na pewno nie spełniają filtra.
- Podobne wartości obok siebie kompresują się dużo lepiej niż rekordy tekstowe.
- Dane partycjonuje się katalogami, np. po dacie. W labie z zajęć kluczem partycji była kolumna `review_date`.

## Dlaczego to obniża koszt
[[Amazon Athena]] liczy opłatę za przeskanowane dane. Kompresja, format kolumnowy i filtr po kolumnie partycjonującej potrafią obniżyć koszt zapytania nawet o 90%.

## Kiedy nie
Zapis pojedynczych zdarzeń w strumieniu (lepszy Avro) i dane, które człowiek ma czytać w edytorze (CSV, JSON).

## Porównania
Wszystkie pary z egzaminu (JSON, XML, CSV kontra Parquet, ORC, Avro): [[Data file formats]]. Zapis wierszowy kontra kolumnowy: [[OLTP vs OLAP]].

## Recepty
- [[Skonwertuj JSON do Parquet w AWS Glue]]

> [!warning] Za drobne partycje
> Partycjonowanie po kolumnie o wielu wartościach (np. dzienna data przy małym zbiorze) daje tysiące małych plików. Każdy plik to osobne otwarcie i odczyt metadanych, więc zapytania zwalniają; wtedy partycjonuje się rzadziej (rok, miesiąc) albo scala pliki (compaction).

## Źródła
- [[PW Projektowanie rozwiązań Big Data]], [[2026-04-19 big data]]
- budowa pliku (grupy wierszy, statystyki): sesja LLM, Claude Fable 5.2
