---
type: concept
aliases: ["deep learning", "uczenie głębokie", "DL vs ML", "przewagi deep learning"]
domain: ai-ml
tags: ["pw-bigdata"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Uczenie maszynowe w rozwiązaniach Big Data]]"]
moje_slowami: false
updated: 2026-12-18
---
# Deep learning vs classical machine learning

> [!summary] W jednym zdaniu
> Modele głębokie same uczą się cech z surowych danych i poprawiają się wraz z ilością danych, dlatego wygrywają na obrazach, tekście i dźwięku; klasyczne modele są tańsze, szybsze i często lepsze na małych danych tabelarycznych.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Główne przewagi deep learning
- **Automatyczne uczenie cech:** sieć sama buduje reprezentacje z pikseli, słów czy próbek dźwięku. W klasycznym ML cechy projektuje człowiek.
- **Dane nieustrukturyzowane:** obrazy, tekst, mowa, wideo.
- **Skalowanie z danymi:** jakość rośnie wraz z ilością danych i mocy obliczeniowej, podczas gdy klasyczne modele wcześniej się nasycają.
- **Uczenie end-to-end:** jeden model od surowego wejścia do wyniku zamiast łańcucha ręcznych kroków.
- **Transfer wiedzy:** gotowe modele wstępnie wytrenowane ([[Transfer learning]]).
- **Elastyczne architektury:** [[Convolutional neural network]] do obrazów, [[Recurrent neural network and LSTM]] i transformery do sekwencji.

## Koszty
| | Klasyczny ML | Deep learning |
|---|---|---|
| Dane | wystarczają tysiące obserwacji | zwykle bardzo dużo danych |
| Sprzęt | CPU | GPU |
| Czas treningu | sekundy, minuty | godziny, dni |
| Interpretowalność | dobra (drzewa, regresja) | słaba |
| Dane tabelaryczne | często najlepszy (boosting, las losowy) | rzadko lepszy |
| Strojenie | prostsze | wiele hiperparametrów |

## Na egzaminie
- Jakie są główne przewagi modeli Deep Learning względem klasycznych modeli Machine Learning?

## Źródła
- sesja LLM, Claude Fable 5.2; modele klasyczne z lekcji 2 i sieci z lekcji 3: [[PW Uczenie maszynowe w rozwiązaniach Big Data]]
