---
type: concept
aliases: ["metryki klasyfikacji", "miary jakości klasyfikacji", "macierz pomyłek", "confusion matrix", "precision", "recall", "F1", "accuracy", "ROC AUC"]
domain: ai-ml
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW Uczenie maszynowe w rozwiązaniach Big Data]]", "sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Classification metrics

> [!summary] W jednym zdaniu
> Miary jakości modelu przewidującego klasę wynikają z macierzy pomyłek: accuracy liczy wszystkie trafienia, precision i recall patrzą osobno na fałszywe alarmy i na przeoczenia, a ROC AUC ocenia model niezależnie od progu decyzji.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Macierz pomyłek
| | Przewidziano: tak | Przewidziano: nie |
|---|---|---|
| Naprawdę tak | TP | FN (przeoczenie) |
| Naprawdę nie | FP (fałszywy alarm) | TN |

## Miary
| Miara | Wzór słownie | Kiedy ważna | Pułapka |
|---|---|---|---|
| Accuracy | trafne / wszystkie | klasy zrównoważone | przy 1% oszustw model "zawsze nie" ma 99% |
| Precision | TP / (TP + FP) | fałszywy alarm jest drogi (filtr spamu) | można ją podbić, przewidując "tak" bardzo rzadko |
| Recall (czułość) | TP / (TP + FN) | przeoczenie jest drogie (choroba, oszustwo) | można go podbić, przewidując zawsze "tak" |
| F1 | średnia harmoniczna precision i recall | potrzebny jeden wynik przy niezrównoważonych klasach | ukrywa, która z dwóch miar jest słaba |
| ROC AUC | pole pod krzywą czułości względem odsetka fałszywych alarmów dla wszystkich progów | porównywanie modeli bez wyboru progu | zbyt optymistyczna przy bardzo rzadkiej klasie; wtedy lepsza krzywa precision-recall |

## Co jeszcze powiedzieć
- **Próg decyzji** (domyślnie 0,5) przesuwa kompromis między precision a recall. Próg wybiera się na walidacji.
- **Wiele klas:** uśrednianie macro (każda klasa waży tyle samo), weighted (wg liczności), micro.
- **Niezrównoważone klasy:** wagi klas, patrzenie na recall i precision zamiast accuracy.
- **Model bazowy:** przewidywanie najczęstszej klasy.

## Z zajęć
Miniprojekt wymaga macierzy pomyłek, precision, recall i F1 oraz podania sposobu uśredniania. W notatniku o regresji logistycznej są ROC i AUC, krzywa precision-recall, zmiana progu i wagi klas.

## Na egzaminie
- Wymień, opisz i porównaj miary jakości stosowane do problemów klasyfikacyjnych.
- Opisz wybrane metryki jakości modeli w problemie klasyfikacji.

## Źródła
- [[PW Uczenie maszynowe w rozwiązaniach Big Data]] (lekcja 2: `02a_metrics`, `02b_reg_log`; `zaliczenie.md`)
- definicje i tabela: sesja LLM, Claude Fable 5.2
