---
type: concept
aliases: ["CNN", "sieć konwolucyjna", "sieć splotowa", "konwolucja", "pooling"]
domain: ai-ml
tags: ["pw-bigdata"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Convolutional neural network

> [!summary] W jednym zdaniu
> Sieć do danych o strukturze siatki, głównie obrazów: małe filtry przesuwają się po obrazie i wykrywają lokalne wzorce, a kolejne warstwy składają z nich coraz bardziej złożone cechy.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Mechanika
1. **Warstwa konwolucyjna:** filtr (np. 3x3) przesuwa się po obrazie i w każdym miejscu liczy sumę ważoną pikseli. Wynikiem jest mapa cech pokazująca, gdzie wzorzec występuje. Warstwa ma wiele filtrów, a ich wagi są uczone.
2. **Współdzielenie wag:** ten sam filtr działa na całym obrazie, więc sieć ma mało parametrów i rozpoznaje wzorzec niezależnie od położenia.
3. **Aktywacja:** ReLU po każdej konwolucji.
4. **Pooling:** np. max pooling 2x2 zmniejsza mapę cech, zostawiając najsilniejsze odpowiedzi. Zmniejsza liczbę obliczeń i uodparnia na małe przesunięcia.
5. **Hierarchia:** pierwsze warstwy wykrywają krawędzie i plamy, środkowe kształty, ostatnie całe obiekty.
6. **Głowa klasyfikująca:** spłaszczenie map cech, warstwy gęste i softmax na wyjściu.

Parametry warstwy: liczba filtrów, rozmiar filtra, krok (stride), dopełnienie (padding).

## Dlaczego nie zwykły MLP
Obraz 224x224x3 to ponad 150 tys. wejść. Warstwa gęsta miałaby miliony wag i nie wykorzystywałaby tego, że sąsiednie piksele są powiązane.

## Zastosowania
Klasyfikacja obrazów (np. znaki drogowe), detekcja obiektów, segmentacja, OCR. W praktyce zwykle przez [[Transfer learning]].

## Na egzaminie
- Opisz mechanikę działania sieci konwolucyjnej.

## Źródła
- sesja LLM, Claude Fable 5.2. W pobranych materiałach z zajęć nie ma notatnika o sieciach konwolucyjnych.
