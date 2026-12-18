---
type: concept
aliases: ["trenowanie sieci neuronowej", "backpropagation", "propagacja wsteczna", "gradient descent", "spadek gradientu", "epoka", "early stopping"]
domain: ai-ml
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW Uczenie maszynowe w rozwiązaniach Big Data]]", "sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Neural network training

> [!summary] W jednym zdaniu
> Trening sieci to powtarzanie czterech kroków: przepuść paczkę danych przez sieć, policz błąd funkcją straty, policz gradienty propagacją wsteczną i przesuń wagi w kierunku, który zmniejsza błąd.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Przebieg
1. **Przygotowanie:** podział na zbiór treningowy, walidacyjny i testowy; skalowanie cech; losowa inicjalizacja wag.
2. **Przejście w przód (forward pass):** paczka danych (mini-batch) przechodzi przez warstwy i daje predykcje.
3. **Funkcja straty:** mierzy różnicę między predykcją a prawdą (np. MSE w regresji, entropia krzyżowa w klasyfikacji).
4. **Propagacja wsteczna (backpropagation):** z reguły łańcuchowej liczy, jak każda waga wpływa na stratę.
5. **Aktualizacja wag:** optymalizator (SGD, Adam) przesuwa wagi przeciwnie do gradientu, o krok zależny od learning rate.
6. **Epoka** to jedno przejście przez cały zbiór treningowy. Po każdej epoce liczy się stratę i metryki na walidacji.
7. **Koniec:** po ustalonej liczbie epok albo gdy wynik walidacyjny przestaje się poprawiać (early stopping). Ocena końcowa na zbiorze testowym.

## Hiperparametry
Learning rate, wielkość paczki, liczba epok, liczba warstw i neuronów, funkcje aktywacji, optymalizator.

## Przeuczenie
Objaw: strata treningowa spada, walidacyjna rośnie. Środki: early stopping, dropout, regularyzacja L2, więcej danych, augmentacja, prostsza sieć.

## W Keras
`model.compile(optimizer, loss, metrics)`, potem `model.fit(X, y, epochs, batch_size, validation_data)`. Gradienty liczy [[TensorFlow]].

## Na egzaminie
- Jak przebiega proces trenowania sieci neuronowej?
- Powiązane: [[Multilayer perceptron]], [[Convolutional neural network]].

## Źródła
- [[PW Uczenie maszynowe w rozwiązaniach Big Data]] (lekcja 3: `01_nn`, `02_tf_nn`, `03_keras_nn`)
- opis kroków: sesja LLM, Claude Fable 5.2
