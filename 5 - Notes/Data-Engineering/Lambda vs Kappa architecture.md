---
type: concept
aliases: ["architektura Lambda", "architektura Kappa", "Lambda architecture", "Kappa architecture", "batch layer", "speed layer", "serving layer"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["[[PW Projektowanie rozwiązań Big Data]]", "[[PW HBD Apache Hadoop 1]]", "sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Lambda vs Kappa architecture

> [!summary] W jednym zdaniu
> Lambda prowadzi dane dwiema ścieżkami, wsadową (dokładną) i strumieniową (szybką), i łączy ich wyniki, a Kappa ma jedną ścieżkę: wszystko jest strumieniem.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Architektura Lambda
- **Batch layer:** przetwarza wsadowo duże partie danych historycznych; wynik jest pełny i dokładny, ale opóźniony.
- **Speed layer:** przetwarza przyrostowo najnowsze zdarzenia, aż do bieżącej chwili.
- **Warstwa serwująca:** daje spójny widok danych historycznych i tych z czasu rzeczywistego.
- **Zastosowania:** system potrzebuje naraz dokładnych raportów historycznych i podglądu na żywo, np. raportowanie finansowe z dashboardem bieżących transakcji; przeliczanie historii innym algorytmem.
- **Wada:** dwie ścieżki to dwa kody tej samej logiki i dwa systemy do utrzymania.

## Architektura Kappa
- Tylko warstwa strumieniowa odpowiada za zbieranie, przetwarzanie i przechowywanie danych. Każde zdarzenie trafia do strumienia (logu, np. [[Apache Kafka]]).
- Strumień można przedstawić jako tabelę. Historię przelicza się przez ponowne odczytanie logu.
- **Zastosowania:** duże wolumeny danych przychodzących w czasie rzeczywistym i analityka na żywo: IoT, wykrywanie anomalii, transakcje giełdowe, monitoring.
- **Wada:** wymaga długiej retencji logu i mocy na ponowne przetworzenie historii; ciężkie analizy historyczne są trudniejsze niż w batchu.

## Porównanie
| | Lambda | Kappa |
|---|---|---|
| Ścieżki | wsadowa i strumieniowa | tylko strumieniowa |
| Kod | dwie implementacje | jedna |
| Dane historyczne | batch layer | ponowne odczytanie strumienia |
| Złożoność | wyższa | niższa |
| Kiedy | historia i czas rzeczywisty liczone inaczej | ta sama logika dla historii i bieżących danych |

W ujęciu z wykładu są trzy warianty architektury Big Data: samo przetwarzanie wsadowe, Kappa i Lambda ([[Batch vs stream processing]]).

## Na egzaminie
- Czym jest architektura Lambda i jakie są jej zastosowania?
- Czym jest architektura Kappa i jakie są jej zastosowania?

## Źródła
- [[PW Projektowanie rozwiązań Big Data]], [[PW HBD Apache Hadoop 1]] (01 - Wprowadzenie do Big Data)
- wady i tabela porównawcza: sesja LLM, Claude Fable 5.2
