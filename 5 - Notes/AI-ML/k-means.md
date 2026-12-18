---
type: concept
aliases: ["algorytm k-średnich", "k-średnich", "kmeans", "klastrowanie", "segmentacja klientów", "centroid"]
domain: ai-ml
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW Uczenie maszynowe w rozwiązaniach Big Data]]", "sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# k-means

> [!summary] W jednym zdaniu
> Algorytm klastrowania bez nadzoru: dzieli obserwacje na k grup, na przemian przypisując każdy punkt do najbliższego środka grupy i przesuwając środki do średniej przypisanych punktów.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Logika działania
1. Wybierz liczbę grup k.
2. Wylosuj k początkowych środków (centroidów); wariant k-means++ rozrzuca je daleko od siebie.
3. Przypisz każdy punkt do najbliższego centroidu (zwykle odległość euklidesowa).
4. Przelicz każdy centroid jako średnią punktów w jego grupie.
5. Powtarzaj kroki 3 i 4, aż przypisania przestaną się zmieniać albo minie limit iteracji.

Algorytm minimalizuje sumę kwadratów odległości punktów od ich centroidów (inercję). Znajduje minimum lokalne, więc uruchamia się go kilka razy z różnym startem.

## Dobór k
- Metoda łokcia: wykres inercji od k, szuka się zagięcia.
- Współczynnik silhouette: jak dobrze punkt pasuje do swojej grupy względem sąsiedniej.
- Wiedza biznesowa, np. ile segmentów klientów da się obsłużyć.

## Ograniczenia
- Trzeba podać k z góry.
- Cechy trzeba przeskalować, bo decyduje odległość.
- Zakłada grupy kuliste o podobnej wielkości; słabo radzi sobie z wartościami odstającymi i zmiennymi kategorycznymi.

## Z zajęć
Notatnik `05_segmentacja_klientow` (lekcja 1) w Spark ML.

## Na egzaminie
- Opisz logikę działania algorytmu k-średnich.

## Źródła
- [[PW Uczenie maszynowe w rozwiązaniach Big Data]] (lekcja 1: segmentacja klientów)
- opis algorytmu: sesja LLM, Claude Fable 5.2
