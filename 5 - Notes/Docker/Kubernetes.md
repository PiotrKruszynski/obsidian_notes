---
type: tool
aliases: ["K8s", "k8s", "orkiestracja kontenerów", "pod", "EKS", "kubectl"]
domain: docker
tags: ["pw-bigdata", "rozmowa-de"]
status: ok
sources: ["sesja LLM, Claude Fable 5.2", "[[PW HBD Apache Spark]]"]
updated: 2026-12-18
---
# Kubernetes

> [!summary] W jednym zdaniu
> Platforma do orkiestracji kontenerów: opisujesz stan docelowy aplikacji, a Kubernetes rozmieszcza kontenery na klastrze maszyn, skaluje je i odtwarza po awarii.

## Czym jest
- Projekt open source wywodzący się z Google (2014), rozwijany przez CNCF. Skrót K8s. W AWS usługa zarządzana [[Amazon EKS]].
- Odpowiada na pytanie, którego nie rozwiązuje sam [[docker]]: jak uruchamiać setki kontenerów na wielu maszynach.

## Do czego służy
- Wdrażanie i skalowanie aplikacji kontenerowych, aktualizacje bez przestoju, samonaprawa.
- W danych: cluster manager dla [[Apache Spark]], executor dla [[Apache Airflow]], środowisko dla Kafki, NiFi i usług ML.

## Jak działa
- **Control plane:** API server (jedyny punkt wejścia), etcd (magazyn stanu klastra), scheduler (wybiera węzeł dla poda), controller manager (pętle uzgadniające).
- **Węzły robocze:** kubelet (uruchamia pody), kube-proxy (sieć), środowisko uruchomieniowe kontenerów.
- **Pod:** najmniejsza jednostka, jeden lub kilka kontenerów ze wspólną siecią i dyskami.
- **Deployment:** deklaruje liczbę replik poda i sposób aktualizacji (rolling update). **StatefulSet** jest dla aplikacji ze stanem, **Job** i **CronJob** dla zadań wsadowych.
- **Service** i **Ingress:** stały adres i równoważenie ruchu do podów, wejście z zewnątrz.
- **ConfigMap** i **Secret:** konfiguracja i dane wrażliwe. **PersistentVolume:** trwały dysk.
- **Model deklaratywny:** w plikach YAML opisujesz stan docelowy, a kontrolery stale porównują go ze stanem rzeczywistym i wyrównują różnice (np. uruchamiają nowy pod w miejsce utraconego).
- **Skalowanie:** ręczne albo automatyczne wg obciążenia (Horizontal Pod Autoscaler).

## Kiedy nie
Jedna aplikacja na jednej maszynie: wystarczy Docker Compose. Kubernetes dokłada dużo złożoności operacyjnej.

## Na egzaminie
- Czym jest, do czego służy i jak działa Kubernetes?

## Źródła
- sesja LLM, Claude Fable 5.2. Na zajęciach Kubernetes pada tylko jako opcja uruchomienia Sparka i NiFi ([[PW HBD Apache Spark]]).
