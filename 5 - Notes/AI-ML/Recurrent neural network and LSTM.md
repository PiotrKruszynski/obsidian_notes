---
type: concept
aliases: ["RNN", "LSTM", "sieć rekurencyjna", "GRU", "sieci rekurencyjne"]
domain: ai-ml
tags: ["pw-bigdata"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Recurrent neural network and LSTM

> [!summary] W jednym zdaniu
> Sieć do sekwencji: przetwarza elementy po kolei i przenosi między krokami stan ukryty, czyli pamięć tego, co już widziała; LSTM dodaje bramki, dzięki którym pamięta zależności odległe w czasie.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Mechanika RNN
- W każdym kroku sieć dostaje bieżący element sekwencji i stan ukryty z poprzedniego kroku, a zwraca nowy stan ukryty i opcjonalnie wyjście.
- Te same wagi są używane w każdym kroku, więc sieć obsługuje sekwencje dowolnej długości.
- Trening to propagacja wsteczna w czasie: błąd jest cofany przez kolejne kroki.
- **Problem:** przy długich sekwencjach gradient zanika albo eksploduje, więc zwykła RNN pamięta tylko niedawne elementy.

## Mechanika LSTM
- Oprócz stanu ukrytego ma **stan komórki**, czyli pamięć długoterminową.
- Trzy bramki decydują o przepływie informacji:
  - bramka zapominania: co usunąć z pamięci,
  - bramka wejściowa: co z bieżącego wejścia zapisać,
  - bramka wyjściowa: co z pamięci pokazać jako stan ukryty.
- Dzięki temu gradient płynie przez stan komórki bez zanikania.
- GRU to uproszczona wersja z dwiema bramkami.

## Zastosowania i miejsce dziś
Tekst (klasyfikacja sentymentu, tłumaczenie), szeregi czasowe, mowa. W przetwarzaniu języka sieci rekurencyjne zostały w dużej mierze zastąpione przez transformery, które przetwarzają sekwencję równolegle (zobacz [[MIT2 RRN Transformers]]).

## Na egzaminie
- Opisz mechanikę działania sieci rekurencyjnej (lub LSTM).

## Źródła
- sesja LLM, Claude Fable 5.2. W pobranych materiałach z zajęć nie ma notatnika o sieciach rekurencyjnych.
