---
type: concept
aliases: ["pytania problemowe ML", "problemy ML na egzamin", "churn z maili", "klasyfikacja znaków drogowych", "predykcja ceny nieruchomości", "sentyment opinii"]
domain: ai-ml
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW Egzamin końcowy]]", "[[PW Uczenie maszynowe w rozwiązaniach Big Data]]", "sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Egzamin PW - pytania problemowe ML

> [!summary] W jednym zdaniu
> Dla każdego problemu ML odpowiedź ma cztery części: co sprawdzić w eksploracji danych, jak przygotować dane, jakie modele rozważyć i jakimi metrykami ocenić wynik.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## 1. Szansa odejścia klienta na podstawie wymiany maili z konsultantem
- **Typ:** klasyfikacja binarna tekstu, klasy zwykle niezrównoważone.
- **EDA:** proporcja klas, długość wątków i liczba wiadomości, język, braki i duplikaty, najczęstsze słowa w obu klasach, czy w tekście nie ma informacji z przyszłości (np. mail o rezygnacji).
- **Przygotowanie:** złączenie wątku w jeden tekst, usunięcie stopek i danych osobowych, tokenizacja, [[Text vectorization]]; podział tak, żeby jeden klient nie był naraz w treningu i teście.
- **Modele:** TF-IDF z regresją logistyczną jako punkt odniesienia; dostrojony model językowy ([[Transfer learning]]); ewentualnie [[Recurrent neural network and LSTM]].
- **Metryki:** recall i precision dla klasy "odejdzie", F1, ROC AUC lub krzywa precision-recall ([[Classification metrics]]). Próg dobrany do kosztu akcji utrzymaniowej.

## 2. Klasyfikacja obrazów znaków drogowych (wiele klas)
- **EDA:** liczba zdjęć na klasę, rozmiary i jakość obrazów, warunki oświetlenia, błędne etykiety.
- **Przygotowanie:** ujednolicenie rozmiaru, normalizacja pikseli, augmentacja (jasność, drobne obroty, bez odbić lustrzanych, bo zmieniają znaczenie znaku), podział warstwowy.
- **Modele:** [[Convolutional neural network]] od zera albo sieć wstępnie wytrenowana z nową głową ([[Transfer learning]]).
- **Metryki:** accuracy, F1 z uśrednianiem macro, macierz pomyłek pokazująca mylone znaki.

## 3. Predykcja ceny nieruchomości z danych sprzedażowych
- **Typ:** regresja na danych tabelarycznych.
- **EDA:** rozkład ceny (skośność), braki, wartości odstające, zależność ceny od powierzchni i odległości od centrum, korelacje między cechami.
- **Przygotowanie:** uzupełnienie braków, kodowanie zmiennych kategorycznych, skalowanie (dla modeli liniowych i sieci), logarytm ceny; przy danych historycznych podział czasowy.
- **Modele:** regresja liniowa jako punkt odniesienia, las losowy i gradient boosting, ewentualnie [[Multilayer perceptron]].
- **Metryki:** MAE, RMSE, R², ostrożnie MAPE ([[Regression metrics]]).

## 4. Klasyfikacja sentymentu opinii z Google Reviews
- **Typ:** klasyfikacja tekstu (2 lub 3 klasy).
- **EDA:** rozkład klas i gwiazdek, długość opinii, języki, emotikony, ironia, duplikaty.
- **Przygotowanie:** czyszczenie tekstu, tokenizacja, [[Text vectorization]].
- **Modele:** TF-IDF z regresją logistyczną lub SVM, a przy wyższych wymaganiach dostrojony model językowy.
- **Metryki:** accuracy przy zrównoważonych klasach, inaczej F1 macro i macierz pomyłek.

## Wspólne elementy każdej odpowiedzi
Model bazowy, podział na trening, walidację i test, porównanie wyniku treningowego z walidacyjnym, uzasadnienie wyboru metryki kosztem błędu ([[Machine learning]]).

## Źródła
- [[PW Egzamin końcowy]] (lista problemów), struktura odpowiedzi wg `zaliczenie.md` z [[PW Uczenie maszynowe w rozwiązaniach Big Data]]
- propozycje dla poszczególnych problemów: sesja LLM, Claude Fable 5.2
