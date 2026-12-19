---
type: concept
aliases: ["okna czasowe", "okno przesuwne", "okno stałe", "sliding window", "tumbling window", "session window", "event time", "watermark"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["[[PW Projektowanie rozwiązań Big Data]]", "sesja LLM, Claude Opus 5.5"]
moje_slowami: false
updated: 2026-12-19
---
# Stream windowing

> [!summary] W jednym zdaniu
> Strumień nie ma końca, więc agregacje (liczniki, średnie) liczy się w oknach czasowych: stałych (tumbling), przesuwnych (sliding, hopping) albo sesyjnych.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Jak to działa
- **Okno stałe (tumbling):** okna o stałej długości, które nie nachodzą na siebie. Każde zdarzenie należy do dokładnie jednego okna, np. kolejnych minut.
- **Okno przesuwne (sliding, hopping):** ma długość i krok. Przy oknie 1 min z krokiem 30 s okna nachodzą na siebie i każde zdarzenie trafia do dwóch okien.
- **Okno sesyjne (session):** zamyka je przerwa bez zdarzeń dłuższa niż ustalony próg, więc długość okna zależy od aktywności.
- **Event time a processing time:** okno można liczyć po czasie zapisanym w rekordzie albo po chwili, w której silnik rekord przetwarza. Event time daje ten sam wynik przy ponownym przetworzeniu i poprawnie przypisuje rekordy, które przyszły z opóźnieniem.
- **Watermark:** znacznik postępu czasu zdarzeń. Mówi silnikowi, że rekordów starszych niż T już się nie spodziewa, więc okna kończące się przed T można zamknąć i wyemitować wynik.

## Porównanie / kiedy co
| | Tumbling | Sliding | Session |
|---|---|---|---|
| Okna nachodzą na siebie | nie | tak | nie |
| W ilu oknach jest zdarzenie | w jednym | długość / krok | w jednym |
| Typowe użycie | raporty co minutę albo godzinę | wykrywanie anomalii, średnie kroczące | sesje użytkowników |

## Przykład z projektu
- Flink liczy recenzje każdego recenzenta w oknie 1 min przesuwanym co 30 s. Okno, w którym recenzent ma dwie recenzje, trafia do strumienia `suspicious_activity` (diagram `okno-przesuwne`).
- Recenzje o 0:50 i 1:20: okna stałe 0:00-1:00 i 1:00-2:00 widzą po jednej, okno przesuwne 0:30-1:30 widzi obie.
- `event_time` dopisuje Lambda `reviewProducer` przy wysyłce (`datetime.now()`), więc okna mierzą czas wysłania, a nie `review_date`.

## Na rozmowie
- **Pytanie:** "Czym różni się okno tumbling od sliding i kiedy które wybrać?"
- **Dobra odpowiedź (3 zdania):** Okna tumbling mają stałą długość i nie nachodzą na siebie, więc każde zdarzenie liczy się raz. Okna sliding mają długość i krok, nachodzą na siebie, więc zdarzenie trafia do kilku okien. Tumbling wystarcza do raportów okresowych, sliding wybieram, gdy wzorzec może przeciąć granicę okna, np. przy wykrywaniu anomalii.

> [!warning] Pułapka
> Okno liczone po czasie przetwarzania daje inny wynik przy każdym ponownym uruchomieniu i źle przypisuje rekordy, które przyszły z opóźnieniem.

## Narzędzia, które to realizują
- Apache Flink (w AWS: Managed Service for Apache Flink, dawniej Kinesis Data Analytics) - okna tumbling, sliding i session, watermarki
- [[Apache Spark]] Structured Streaming - funkcja `window()` z długością i krokiem, watermark
- [[Apache Kafka]] Streams - okna tumbling, hopping i session
- [[AWS Lambda]] - dla strumieni Kinesis tylko okna stałe (tumbling)

## Recepty
- [[Zbuduj strumień Kinesis, Lambda i Managed Flink]]

## Źródła
- [[PW Projektowanie rozwiązań Big Data]] (lab 3, okno przesuwne we Flinku) i diagram `dokumentacja/okno-przesuwne.png` w `~/projects/big-data-pw/Projektowanie rozwiązań Big Data/`
- typy okien, event time i watermark: sesja LLM, Claude Opus 5.5
