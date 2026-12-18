---
type: tool
aliases: ["kontener", "container", "konteneryzacja", "Docker", "kontener vs maszyna wirtualna", "Docker Hub", "wolumen"]
domain: docker
tags: ["docker", "pw-bigdata", "rozmowa-de"]
status: ok
sources: ["[[PW Pozyskiwanie danych i przetwarzanie strumieniowe]]"]
updated: 2026-12-18
created: 2026-06-09
---
# docker

> [!summary] W jednym zdaniu
> Narzędzie do pakowania aplikacji razem z zależnościami w przenośne kontenery, które uruchamiają się tak samo na laptopie, serwerze i w chmurze.

## Czym jest
- Kontener to izolowany proces, który współdzieli jądro systemu hosta (namespaces i cgroups w Linuksie). Nie zawiera pełnego systemu operacyjnego.
- Docker dał kontenerom standardowy format obrazów (OCI) i wygodne narzędzia: klient, demon (Docker Host), rejestr.

## Do czego służy
- Rozwiązuje problem "u mnie działa": jeden Dockerfile opisuje całe środowisko.
- Odtwarzalność, izolacja zależności, lekkość, szybkie wdrożenia i testy w CI.
- W świecie danych standard: Spark, Kafka, Airflow, NiFi, Jupyter mają oficjalne obrazy.

## Jak działa
- **Obraz (image):** szablon tylko do odczytu, zbudowany z warstw wg Dockerfile ([[docker image]], [[docker file]]).
- **Kontener:** uruchomiona instancja obrazu z własnymi procesami i systemem plików. Jest jednorazowy.
- **Wolumen:** trwały magazyn danych, który przeżywa kontener. Named volume na dane bazy, bind mount na kod w trakcie pracy.
- **Rejestr:** Docker Hub albo prywatny (np. ECR). Cykl build, ship (push), run.
- **Sieć i porty:** `-p HOST:KONTENER` wystawia port kontenera na hoście.
- **Docker Compose:** jeden plik YAML opisuje kilka serwisów, ich sieć (serwisy widzą się po nazwie), kolejność startu z healthcheckiem i wolumeny ([[docker compose]]).

## Kontener vs maszyna wirtualna
| | Maszyna wirtualna | Kontener |
|---|---|---|
| Wirtualizacja | sprzętu (hypervisor) | systemu operacyjnego |
| Zawartość | pełny system operacyjny | aplikacja i biblioteki, jądro wspólne |
| Start | minuty | sekunda lub mniej |
| Rozmiar | gigabajty | dziesiątki, setki MB |
| Pamięć | alokowana z góry | tyle, ile używa aplikacja |
| Izolacja | pełna | na poziomie procesów |

VM i kontenery często współistnieją: kontenery działają na maszynach wirtualnych w chmurze.

## Docker a Kubernetes
Docker buduje obrazy i uruchamia kontenery na jednej maszynie. [[Kubernetes]] zarządza kontenerami na klastrze wielu maszyn.

## Na egzaminie
- Czym jest, do czego służy i jak działa Docker?

## Recepty
- [[Podstawowe komendy Dockera]]

## Źródła
- [[PW Pozyskiwanie danych i przetwarzanie strumieniowe]] (Docker - wprowadzenie, ćwiczenia CW0-CW5)

## Wcześniejsze notatki

narzędzie do konteneryzacji, które umożliwia tworzenie, uruchamianie i zarządzanie aplikacjami w odizolowanych środowiskach zwanych kontenerami. Kontenery są lekkie, przenośne i działają niezależnie od systemu operacyjnego, co gwarantuje, że aplikacja zachowa się tak samo na każdym komputerze.

- izoluje aplikację
- ułatwia pracę z konteneryzacją 
- platforma do uruchomienia aplikacji w [[container]]
- apka z zależnościami i konfiguracją przechowywana jest w postaci skompresowanych archiwów, warstw, składających się na stos warstw [[docker image]]

![[Pasted image 20260224083817.png]]

[[docker image]] 

[[container]]

[[docker file]]

[[docker compose]]
