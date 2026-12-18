---
type: concept
aliases: ["wektoryzacja tekstu", "bag of words", "TF-IDF", "word2vec", "embeddings", "embedding", "HashingTF", "tokenizacja tekstu"]
domain: ai-ml
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW Uczenie maszynowe w rozwiązaniach Big Data]]", "[[PW Projektowanie rozwiązań Big Data]]", "sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Text vectorization

> [!summary] W jednym zdaniu
> Zamiana tekstu na wektory liczb, na których może pracować model: od zliczania słów (bag of words, TF-IDF) po gęste embeddingi, które oddają znaczenie.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Metody
| Metoda | Jak działa | Wektor | Znaczenie i kolejność słów |
|---|---|---|---|
| Bag of words | liczy wystąpienia każdego słowa ze słownika | rzadki, długość słownika | nie |
| N-gramy | jak wyżej, ale dla par i trójek słów | rzadki, bardzo długi | lokalna kolejność |
| TF-IDF | częstość słowa w dokumencie ważona rzadkością w całym zbiorze | rzadki | nie, ale tłumi słowa pospolite |
| Hashing trick | funkcja skrótu przypisuje słowo do jednej z ustalonej liczby pozycji | rzadki, stała długość | nie; możliwe kolizje |
| Embeddingi słów (word2vec, GloVe, fastText) | każde słowo ma wyuczony gęsty wektor; podobne słowa leżą blisko | gęsty, 100-300 wymiarów | znaczenie tak, kontekst nie |
| Embeddingi kontekstowe (BERT, modele zdań) | wektor zależy od całego zdania | gęsty, setki wymiarów i więcej | tak |

## Przed wektoryzacją
Tokenizacja, małe litery, usunięcie znaków i słów nieznaczących, stemming lub lematyzacja.

## Jak wybierać
- Mały zbiór i prosty model (regresja logistyczna): TF-IDF.
- Duży strumień danych bez słownika w pamięci: hashing trick.
- Liczy się znaczenie (sentyment, podobieństwo, wyszukiwanie): embeddingi, zwykle z modelu wstępnie wytrenowanego ([[Transfer learning]]).

## Z zajęć
- Przykład Spark ML: `Tokenizer`, potem `HashingTF`, potem `LogisticRegression` w jednym `Pipeline`.
- W projektowaniu platformy danych embeddingi trafiają do bazy wektorowej i służą do RAG ([[Data platform]]).

## Na egzaminie
- Opisz metody wektoryzacji tekstu.

## Źródła
- [[PW Uczenie maszynowe w rozwiązaniach Big Data]] (slajd Spark ML), [[PW Projektowanie rozwiązań Big Data]] (bazy wektorowe)
- tabela metod: sesja LLM, Claude Fable 5.2
