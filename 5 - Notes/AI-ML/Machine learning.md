---
type: concept
aliases: ["uczenie maszynowe", "ML", "supervised learning", "unsupervised learning", "pipeline ML", "MLOps", "MLflow"]
domain: ai-ml
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW Uczenie maszynowe w rozwiązaniach Big Data]]"]
moje_slowami: false
updated: 2026-12-18
---
# Machine learning

> [!summary] W jednym zdaniu
> Obszar sztucznej inteligencji, w którym algorytm buduje model na podstawie danych i poprawia się przez doświadczenie, zamiast wykonywać ręcznie zapisane reguły.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Słownik
- **Rekord, obserwacja:** pojedynczy element zbioru (klient, zdjęcie, dokument).
- **Cechy, zmienne objaśniające, X:** wartości, na podstawie których model przewiduje.
- **Zmienna objaśniana, target, y:** to, co przewidujemy.
- **Rodzaje zmiennych:** numeryczne (ciągłe, dyskretne), kategoryczne (binarne, nominalne, uszeregowane), szeregi czasowe, złożone (tekst, obrazy, wideo).

## Rodzaje problemów
| Rodzaj | Dane uczące | Zadania | Przykłady |
|---|---|---|---|
| Uczenie z nadzorem | pary wejście i oczekiwane wyjście | regresja, klasyfikacja | cena nieruchomości, wykrywanie oszustw, klasyfikacja obrazów |
| Uczenie bez nadzoru | same dane, bez etykiet | klastrowanie, redukcja wymiarów | segmentacja klientów ([[k-means]]), rekomendacje |
| Uczenie ze wzmocnieniem | nagrody za działania | sterowanie, gry | roboty, strategie |

## Główny pipeline
1. Analiza danych (EDA).
2. Preprocessing: braki, kodowanie kategorii, skalowanie.
3. Modelowanie i trenowanie.
4. Tuning hiperparametrów.
5. Ewaluacja ([[Regression metrics]], [[Classification metrics]]).
6. Wdrożenie na produkcję i monitorowanie, ponowne trenowanie.

Parametry przekształceń dopasowuje się tylko na danych treningowych. Zbiór dzieli się na część treningową, walidacyjną i testową, a wynik porównuje z prostym modelem bazowym.

## Narzędzia z zajęć
- scikit-learn i pandas na jednej maszynie; Spark ML (`Pipeline`, `Tokenizer`, `HashingTF`, `LogisticRegression`) na klastrze.
- Sieci neuronowe: [[TensorFlow]] z Keras.
- MLflow do porównywania eksperymentów; w chmurze [[Amazon SageMaker]].
- Modele z lekcji 2: regresja liniowa i logistyczna, kNN, SVM, drzewa decyzyjne, las losowy, boosting (AdaBoost, Gradient Boosting, XGBoost), wykrywanie obserwacji odstających.

## Źródła
- [[PW Uczenie maszynowe w rozwiązaniach Big Data]] (prezentacja wprowadzająca, spis notatników, wymagania miniprojektu)
