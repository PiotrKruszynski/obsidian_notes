---
type: concept
aliases: ["IaC", "infrastruktura jako kod", "Terraform", "CloudFormation", "AWS CDK"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Infrastructure as Code

> [!summary] W jednym zdaniu
> Podejście, w którym infrastrukturę (sieci, maszyny, bazy, uprawnienia) opisuje się w plikach trzymanych w repozytorium, a narzędzie tworzy i zmienia zasoby tak, żeby stan rzeczywisty zgadzał się z opisem.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Do czego służy
- Powtarzalne środowiska (dev, test, prod) tworzone tym samym kodem zamiast klikania w konsoli.
- Historia i przegląd zmian infrastruktury jak w zwykłym kodzie (git, code review).
- Automatyzacja wdrożeń w CI/CD i szybkie odtworzenie środowiska po awarii.

## Jak działa
1. Opisujesz stan docelowy w pliku (deklaratywnie) albo kroki do wykonania (imperatywnie).
2. Narzędzie porównuje opis ze stanem rzeczywistym (zapamiętanym w pliku stanu) i pokazuje plan zmian.
3. Po akceptacji wywołuje API dostawcy chmury i tworzy, zmienia albo usuwa zasoby.
4. Operacja jest idempotentna: ponowne uruchomienie bez zmian w kodzie niczego nie zmienia.

## Narzędzia
| Narzędzie | Styl | Uwagi |
|---|---|---|
| Terraform, OpenTofu | deklaratywny (HCL) | wielu dostawców, plik stanu |
| AWS CloudFormation | deklaratywny (YAML, JSON) | tylko AWS, stan po stronie usługi |
| AWS CDK, Pulumi | kod w języku programowania | generuje definicje deklaratywne |
| Ansible | proceduralny | głównie konfiguracja maszyn |

## Zalety i ryzyka
- Zalety: powtarzalność, szybkość, mniej błędów ręcznych, dokumentacja w kodzie.
- Ryzyka: dryf (ręczne zmiany poza kodem), sekrety w repozytorium, błąd w kodzie powielony na wszystkie środowiska.

## Związek z zajęciami
W labach zasoby powstawały ręcznie w konsoli i przez CLI (`aws s3api create-bucket`). IaC zapisałby te same kroki jako kod. Plik `docker-compose.yml` to mała skala tej samej idei: deklaratywny opis środowiska ([[docker]]).

## Na egzaminie
- Czym jest, do czego służy i jak działa podejście infrastruktura jako kod (IaC)?

## Źródła
- sesja LLM, Claude Fable 5.2 (w materiałach z zajęć nie ma prezentacji o IaC)
