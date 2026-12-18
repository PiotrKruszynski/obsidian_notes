---
type: tool
aliases: ["TF", "Keras", "tf.keras", "tensor"]
domain: ai-ml
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW Uczenie maszynowe w rozwiązaniach Big Data]]", "sesja LLM, Claude Fable 5.2"]
updated: 2026-12-18
---
# TensorFlow

> [!summary] W jednym zdaniu
> Otwarta biblioteka Google do obliczeń numerycznych i uczenia maszynowego, głównie do budowy i trenowania sieci neuronowych, z wysokopoziomowym API Keras.

## Czym jest
- Biblioteka open source (2015). Nazwa od tensorów, czyli wielowymiarowych tablic, które przepływają przez graf operacji.
- Główna alternatywa: [[PyTorch]].

## Do czego służy
- Budowa, trenowanie i wdrażanie modeli: od regresji liniowej po głębokie sieci ([[Convolutional neural network]], [[Recurrent neural network and LSTM]]).
- Trenowanie na CPU, GPU i w sposób rozproszony; wdrożenia na serwerach (TF Serving), urządzeniach mobilnych (TFLite) i w przeglądarce.

## Jak działa
- **Tensory i operacje:** obliczenia to operacje na tensorach. W TensorFlow 2 wykonują się od razu (eager), a `tf.function` kompiluje kod do grafu dla wydajności.
- **Automatyczne różniczkowanie:** `GradientTape` zapisuje operacje i liczy gradienty funkcji straty względem wag. To podstawa treningu ([[Neural network training]]).
- **Keras:** model składa się z warstw (`Sequential` albo API funkcyjne), `compile` ustawia optymalizator, funkcję straty i metryki, `fit` trenuje, `evaluate` i `predict` oceniają i przewidują.
- **Dane:** `tf.data` buduje potoki wejściowe (wczytanie, mieszanie, paczki).
- **Narzędzia:** TensorBoard do podglądu treningu.

## Z zajęć
Notatniki `02_tf_nn` (regresja liniowa w czystym TensorFlow, regresja, klasyfikacja binarna i wieloklasowa) i `03_keras_nn` (wycena kamieni szlachetnych, ceny nieruchomości, diagnostyka nowotworów z regularyzacją).

## Na egzaminie
- Czym jest, do czego służy i jak działa Tensorflow?

## Źródła
- [[PW Uczenie maszynowe w rozwiązaniach Big Data]] (lekcja 3: notatniki nn, tensorflow, keras)
- opis mechanizmów: sesja LLM, Claude Fable 5.2
