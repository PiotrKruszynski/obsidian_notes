---
type: concept
aliases: ["MLP", "wielowarstwowy perceptron", "prosta sieć neuronowa", "sieć gęsta", "MLP klasyfikacja vs regresja"]
domain: ai-ml
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW Uczenie maszynowe w rozwiązaniach Big Data]]", "sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Multilayer perceptron

> [!summary] W jednym zdaniu
> Najprostsza sieć neuronowa: warstwa wejściowa, jedna lub kilka gęstych warstw ukrytych z nieliniową aktywacją i warstwa wyjściowa, której kształt zależy od tego, czy przewidujemy liczbę, czy klasę.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Budowa
- Neuron liczy sumę ważoną wejść, dodaje bias i przepuszcza wynik przez funkcję aktywacji.
- Warstwy ukryte (zwykle z aktywacją ReLU) są takie same w obu typach problemów. Bez nieliniowej aktywacji cała sieć byłaby modelem liniowym.

## Różnice: regresja a klasyfikacja
| | Regresja | Klasyfikacja binarna | Klasyfikacja wieloklasowa |
|---|---|---|---|
| Neurony wyjściowe | 1 (albo tyle, ile przewidywanych wartości) | 1 | tyle, ile klas |
| Aktywacja wyjścia | liniowa (brak) | sigmoid | softmax |
| Wynik | dowolna liczba | prawdopodobieństwo klasy pozytywnej | rozkład prawdopodobieństwa po klasach |
| Funkcja straty | MSE lub MAE | binarna entropia krzyżowa | kategoryczna entropia krzyżowa |
| Metryki | [[Regression metrics]] | [[Classification metrics]] | accuracy, F1 z uśrednianiem |
| Przygotowanie celu | często skalowanie | etykiety 0 i 1 | one-hot albo numery klas |

Klasyfikacja wieloetykietowa (kilka klas naraz) ma po jednym neuronie sigmoid na klasę.

## Z zajęć
Notatniki pokazują te same trzy przypadki: regresję, klasyfikację binarną i wieloklasową w [[TensorFlow]], a w Keras ceny nieruchomości (regresja) i diagnostykę nowotworów (klasyfikacja z regularyzacją).

## Na egzaminie
- Opisz różnice w architekturze prostej sieci neuronowej (wielowarstwowego perceptronu) przy problemie klasyfikacji i regresji.
- Trening: [[Neural network training]].

## Źródła
- [[PW Uczenie maszynowe w rozwiązaniach Big Data]] (lekcja 3)
- tabela: sesja LLM, Claude Fable 5.2
