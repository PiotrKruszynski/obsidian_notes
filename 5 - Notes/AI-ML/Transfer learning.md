---
type: concept
aliases: ["uczenie transferowe", "fine-tuning", "dostrajanie", "pretrained model", "model wstępnie wytrenowany"]
domain: ai-ml
tags: ["pw-bigdata"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Transfer learning

> [!summary] W jednym zdaniu
> Zamiast trenować sieć od zera, bierze się model wytrenowany na dużym zbiorze i dostosowuje go do własnego zadania na małej ilości własnych danych.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Jak to działa
1. Wybierasz model wstępnie wytrenowany na dużym zbiorze (obrazy: sieci uczone na ImageNet; tekst: modele językowe).
2. **Ekstrakcja cech:** zamrażasz wagi bazy, wymieniasz ostatnie warstwy na własne i trenujesz tylko je.
3. **Fine-tuning:** odmrażasz część wyższych warstw i trenujesz dalej z małym learning rate.

Działa, bo wczesne warstwy uczą się cech ogólnych (krawędzie, tekstury, składnia), przydatnych w wielu zadaniach.

## Korzyści
- Mało własnych danych wystarcza do dobrego wyniku.
- Krótszy trening i mniejszy koszt obliczeń.
- Zwykle lepsza jakość niż model trenowany od zera na małym zbiorze.
- Szybkie prototypy.

## Ograniczenia
- Różnica domen: model uczony na zdjęciach z internetu słabo przenosi się np. na obrazy medyczne (transfer negatywny).
- Duże modele: rozmiar, czas odpowiedzi, koszt wdrożenia.
- Narzucony format wejścia i architektura.
- Odziedziczone uprzedzenia i ograniczenia licencyjne modelu bazowego.
- Zbyt agresywny fine-tuning niszczy wyuczone cechy.

## Zastosowania
Klasyfikacja obrazów z [[Convolutional neural network]], klasyfikacja tekstu i sentymentu na modelach językowych, gotowe modele w [[Amazon SageMaker]].

## Na egzaminie
- Opisz metodę Transfer Learning: jakie są główne korzyści i ograniczenia?

## Źródła
- sesja LLM, Claude Fable 5.2. W pobranych materiałach z zajęć nie ma notatnika o transfer learningu.
