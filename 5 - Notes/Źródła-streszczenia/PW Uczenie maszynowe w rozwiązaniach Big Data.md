---
type: source
aliases: ["Uczenie maszynowe w rozwiązaniach Big Data", "ML w Big Data"]
domain: zrodla
raw: ["~/projects/big-data-pw/Uczenie maszynowe w rozwiązaniach Big Data/"]
przedmiot: Uczenie maszynowe w rozwiązaniach Big Data
tags: ["pw-bigdata"]
status: ok
sources: []
updated: 2026-12-18
---
# PW Uczenie maszynowe w rozwiązaniach Big Data

Prowadzący: Wojciech Stasiuk. Pliki: prezentacja `Wprowadzenie do technologii Big Data - ML.pdf` (28 slajdów), archiwa z notatnikami z trzech zjazdów, `Projekt zaliczeniowy/zaliczenie.md`.

## O czym były zajęcia
- Wprowadzenie: definicja ML, AI a ML a DL, słownik (rekord, cechy, target), rodzaje problemów, pipeline, biblioteki (scikit-learn, Spark ML), wdrażanie i MLOps (MLflow), rodzaje zmiennych.
- Lekcja 1 (17-18.10.2026): dane a pamięć (generatory, `chunksize`), Spark i przygotowanie danych, regresja i pipeline Spark ML, klasyfikacja i ocena modeli, segmentacja klientów, MLflow.
- Lekcja 2 (07-08.11.2026): regresja liniowa, metryki, regresja logistyczna (ROC, AUC, próg, wagi klas), kNN, SVM, drzewa decyzyjne, las losowy, boosting, wykrywanie obserwacji odstających.
- Lekcja 3 (21-22.11.2026): sieci neuronowe od podstaw, TensorFlow, Keras, zadania (klasyfikacja binarna, regresja, ryzyko kredytowe LendingClub).

## Nowe pojęcia
[[Machine learning]], [[Regression metrics]], [[Classification metrics]], [[k-means]], [[Multilayer perceptron]], [[Neural network training]], [[TensorFlow]], [[Text vectorization]], [[Deep learning vs classical machine learning]], [[Egzamin PW - pytania problemowe ML]]

## Co mówi prowadzący inaczej niż wiki
- Nie porównywałem treści notatników z wiki: z archiwów odczytane są tylko spisy notatników i ich nagłówki.

## Do zrobienia
- Miniprojekt zaliczeniowy: notatnik z analizą wybranego zbioru i modelem klasyfikacji lub regresji (model bazowy, co najmniej jeden model z zajęć, porównanie dwóch konfiguracji), ocena (regresja: MAE i RMSE; klasyfikacja: macierz pomyłek, precision, recall, F1) oraz skrypt w Pythonie, który wczytuje zapisany model i robi predykcje z pliku. Szczegóły w `Projekt zaliczeniowy/zaliczenie.md`.
- Tematy egzaminacyjne bez materiału w pobranych plikach: sieci konwolucyjne, rekurencyjne, transfer learning. Notatki o nich pochodzą z sesji LLM.
- Notatniki z lekcji 2 (kNN, SVM, drzewa, las losowy, boosting) nie mają jeszcze własnych notatek w wiki.
