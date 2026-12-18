---
type: concept
aliases: ["metryki regresji", "miary jakości regresji", "MAE", "MSE", "RMSE", "R2", "MAPE"]
domain: ai-ml
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW Uczenie maszynowe w rozwiązaniach Big Data]]", "sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Regression metrics

> [!summary] W jednym zdaniu
> Miary błędu modelu przewidującego liczbę: MAE i RMSE mówią, o ile średnio się mylimy w jednostkach zmiennej, R² mówi, jaką część zmienności model wyjaśnia, a MAPE podaje błąd w procentach.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Miary
| Miara | Co liczy | Jednostka | Wrażliwość na duże błędy | Uwagi |
|---|---|---|---|---|
| MAE | średnia z wartości bezwzględnych błędów | jak zmienna | mała | łatwa interpretacja: "mylimy się średnio o X" |
| MSE | średnia z kwadratów błędów | kwadrat jednostki | duża | wygodna jako funkcja straty, trudna do interpretacji |
| RMSE | pierwiastek z MSE | jak zmienna | duża | mocno karze pojedyncze duże pomyłki |
| R² | 1 minus stosunek błędu modelu do błędu przewidywania średniej | bez jednostki, najwyżej 1 | pośrednia | 0 oznacza poziom modelu "zawsze średnia", wartość ujemna gorszy |
| MAPE | średni błąd bezwzględny w procentach wartości prawdziwej | procent | zależy od skali | nie działa przy wartościach bliskich zera i nierówno traktuje zawyżenia oraz zaniżenia |

## Jak wybierać
- Zależy ci na typowym błędzie i dane mają wartości odstające: MAE.
- Duże pomyłki są szczególnie kosztowne: RMSE.
- Chcesz porównać modele na różnych skalach albo pokazać wynik biznesowi: R² lub MAPE (z ostrożnością).
- Zawsze porównaj z modelem bazowym, który przewiduje średnią, i sprawdź różnicę między wynikiem treningowym a walidacyjnym (przeuczenie).

## Z zajęć
Miniprojekt wymaga MAE i RMSE, opcjonalnie R². W notatniku o regresji liniowej jest osobny punkt "problem z MAPE".

## Na egzaminie
- Wymień, opisz i porównaj miary jakości stosowane do problemów regresyjnych.
- Opisz wybrane metryki jakości modeli w problemie regresji.

## Źródła
- [[PW Uczenie maszynowe w rozwiązaniach Big Data]] (lekcja 2: `01_reg_lin`, `02a_metrics`; `zaliczenie.md`)
- definicje i tabela: sesja LLM, Claude Fable 5.2
