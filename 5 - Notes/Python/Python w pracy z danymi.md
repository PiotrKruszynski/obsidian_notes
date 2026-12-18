---
type: concept
aliases: ["zalety i wady Pythona", "Python do danych", "Python data engineering", "Python pros and cons"]
domain: python
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["[[PW Programowanie zorientowane na dane]]", "[[PW Uczenie maszynowe w rozwiązaniach Big Data]]", "[[PW HBD Apache Spark]]", "sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Python w pracy z danymi

> [!summary] W jednym zdaniu
> Python jest domyślnym językiem pracy z danymi dzięki prostocie i ekosystemowi bibliotek, a płaci za to wolnym wykonaniem czystego kodu, ograniczeniami wielowątkowości i błędami wykrywanymi dopiero w czasie działania.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Zalety
- **Prosta, czytelna składnia** i szybkie prototypowanie; niski próg wejścia dla analityków.
- **Ekosystem:** NumPy, pandas, matplotlib, scikit-learn, PySpark, TensorFlow, PyTorch.
- **Język-klej:** API do Sparka, SDK chmury (boto3), DAG-i w Airflow, procesory w NiFi 2.x, funkcje Lambda.
- **Praca interaktywna:** notatniki Jupyter, REPL.
- **Popularność:** duża społeczność, dokumentacja, wsparcie we wszystkich narzędziach Big Data z zajęć.

## Wady
- **Wydajność:** interpretowany i wolny w pętlach. Ratunkiem są operacje wektorowe (NumPy, pandas) i silniki natywne.
- **GIL:** jeden wątek wykonuje kod Pythona naraz, więc obliczenia równoległe wymagają wielu procesów albo systemu rozproszonego ([[GIL]]).
- **Dynamiczne typowanie:** błędy typów wychodzą w czasie działania. Pomagają adnotacje typów i mypy.
- **Pamięć:** pandas trzyma dane w RAM jednej maszyny. Przy większych danych trzeba czytać porcjami (`chunksize`), używać generatorów albo przejść na Sparka ([[Apache Spark#Spark vs Pandas]]).
- **W Sparku:** funkcje użytkownika w Pythonie (UDF) i operacje na RDD są wolniejsze niż w Scali przez serializację między JVM a Pythonem. API DataFrame ma tę samą wydajność we wszystkich językach.
- **Zależności:** wersje pakietów i środowiska wirtualne wymagają dyscypliny (venv, Docker).

## Na egzaminie
- Opisz zalety i wady wykorzystywania języka Python do pracy z danymi.
- Porównaj Apache Spark i Pandas.

## Źródła
- [[PW Programowanie zorientowane na dane]] (notatniki: numpy, pandas, współbieżność), [[PW Uczenie maszynowe w rozwiązaniach Big Data]] (dane a pamięć: generatory, `chunksize`), [[PW HBD Apache Spark]]
- zestawienie zalet i wad: sesja LLM, Claude Fable 5.2
