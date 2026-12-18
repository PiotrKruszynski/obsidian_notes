---
type: concept
aliases: ["IaaS", "PaaS", "FaaS", "SaaS", "IaaS PaaS FaaS SaaS", "modele usług chmurowych", "serverless"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW Projektowanie rozwiązań Big Data]]"]
moje_slowami: false
updated: 2026-12-18
---
# Cloud service models

> [!summary] W jednym zdaniu
> Cztery poziomy tego, ile zarządzania bierze na siebie dostawca chmury: IaaS daje maszyny, PaaS gotową platformę uruchomieniową, FaaS uruchamia pojedyncze funkcje na żądanie, a SaaS to gotowa aplikacja.

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Porównanie
| | IaaS | PaaS | FaaS | SaaS |
|---|---|---|---|---|
| Co dostajesz | maszyny wirtualne, sieć, dyski | środowisko do uruchomienia aplikacji lub zarządzaną usługę | wykonanie funkcji w reakcji na zdarzenie | gotową aplikację |
| Czym zarządzasz | systemem, środowiskiem, aplikacją, danymi | aplikacją i danymi | kodem funkcji | konfiguracją i danymi |
| Skalowanie | sam, np. grupą auto scaling | platforma, w ustawionych granicach | automatyczne, od zera | po stronie dostawcy |
| Rozliczenie | za działające zasoby | za zasoby platformy | za wywołania i czas wykonania | abonament lub użycie |
| Kontrola | największa | średnia | mała | najmniejsza |
| Przykłady AWS | [[Amazon EC2]], [[Amazon EBS Volume]] | [[AWS Elasti Beanstalk]], [[Amazon RDS]], [[Amazon EMR]] | [[AWS Lambda]] | [[Amazon Quicksight]] |
| Inne przykłady | maszyny w Azure, GCP | Heroku, Databricks | Azure Functions, Cloud Functions | [[Snowflake]], Gmail, Tableau Online |

## Jak to powiedzieć
- Im wyżej, tym mniej administracji i mniej kontroli.
- FaaS to odmiana serverless: brak serwera do utrzymania, limit czasu wykonania, zimny start, brak stanu między wywołaniami.
- W labie z zajęć generator zdarzeń był funkcją [[AWS Lambda]] (FaaS), obliczenia szły na [[Amazon EMR]] (zarządzany klaster), a zapytania w serverless [[Amazon Athena]].

## Na egzaminie
- Opisz i porównaj podejścia IaaS, PaaS, FaaS i SaaS.

## Źródła
- sesja LLM, Claude Fable 5.2; przykłady usług z [[PW Projektowanie rozwiązań Big Data]]
