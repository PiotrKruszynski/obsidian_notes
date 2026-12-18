---
type: concept
aliases: ["magazyn blokowy", "magazyn plikowy", "magazyn obiektowy", "block storage", "file storage", "object storage", "typy magazynów danych"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["[[PW Projektowanie rozwiązań Big Data]]", "sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Block vs file vs object storage

> [!summary] W jednym zdaniu
> Magazyn blokowy udostępnia surowe bloki dysku jednej maszynie, plikowy udostępnia wspólne drzewo katalogów przez sieć, a obiektowy przechowuje niepodzielne obiekty pod kluczami w płaskiej przestrzeni i udostępnia je przez API.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Porównanie
| | Blokowy | Plikowy | Obiektowy |
|---|---|---|---|
| Jednostka | blok o stałym rozmiarze | plik w katalogu | obiekt: dane, metadane, klucz |
| Struktura | adresy bloków, system plików nakłada klient | hierarchia katalogów | płaska (bucket i klucz) |
| Dostęp | wolumen podłączony do serwera | protokół sieciowy (NFS, SMB), wielu klientów | HTTP API |
| Modyfikacja | dowolny blok w miejscu | plik w miejscu | cały obiekt od nowa |
| Opóźnienie | najniższe | niskie | wyższe |
| Skala | ograniczona wolumenem | ograniczona systemem plików | praktycznie bez limitu |
| Koszt za GB | najwyższy | średni | najniższy |
| Przykłady AWS | [[Amazon EBS Volume]] | [[Amazon EFS - elastic file system]], [[AWS FSx]] | [[Amazon S3]] |
| Typowe użycie | dyski baz danych i maszyn wirtualnych | współdzielone katalogi, starsze aplikacje | data lake, backup, archiwum, media |

Na zajęciach [[HDFS]] jest opisany jako rozproszony magazyn blokowy (bloki 128 MB z replikacją), a S3 jako magazyn obiektowy.

## Dlaczego magazyn obiektowy jest idealny dla dużych wolumenów
- Płaska struktura bez limitu liczby obiektów; partycjonowanie i replikacja są automatyczne.
- Plik (obiekt) jest niepodzielną jednostką, bez ograniczeń co do typu danych.
- Najniższy koszt za GB i klasy dostępu dla danych rzadko używanych oraz archiwalnych.
- Bardzo wysoka trwałość dzięki kopiom w kilku strefach.
- Compute jest oddzielony od storage: klaster obliczeniowy można wyłączyć, dane zostają.
- Dostęp przez API z wielu silników naraz (Spark, Athena, Glue, EMR).
- Słabości: brak modyfikacji w miejscu i wyższe opóźnienie, więc nie nadaje się na dysk bazy transakcyjnej.

## Na egzaminie
- Różnice pomiędzy magazynem blokowym, plikowym i obiektowym.
- Dlaczego magazyn obiektowy jest idealny do przechowywania dużych wolumenów danych?
- Omów magazyn obiektowy AWS S3 ([[Amazon S3]]). Porównaj HDFS i S3 ([[HDFS#HDFS vs AWS S3]]).

## Źródła
- [[PW Projektowanie rozwiązań Big Data]] (slajdy "Hadoop: HDFS", "Jeziora Danych: Amazon S3", klasy dostępu)
- tabela porównawcza trzech typów: sesja LLM, Claude Fable 5.2
