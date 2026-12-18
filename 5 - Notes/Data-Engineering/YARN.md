---
type: tool
aliases: ["Yet Another Resource Negotiator", "Hadoop YARN", "ResourceManager", "NodeManager", "ApplicationMaster", "Capacity Scheduler"]
domain: data-engineering
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW HBD Apache Hadoop 1]]"]
updated: 2026-12-18
created: 2026-06-09
---
# YARN

> [!summary] W jednym zdaniu
> Zarządca zasobów klastra Hadoop: przydziela aplikacjom kontenery z CPU i RAM i pilnuje ich wykonania.

## Czym jest
- Yet Another Resource Negotiator, wprowadzony w Hadoop 2. Rozwiązał problemy pierwszej implementacji MapReduce: słabą dystrybucję zasobów i limit około 4 tys. węzłów.
- Platforma, na której działają różne silniki: [[MapReduce]], Tez, [[Apache Spark]], Flink, Storm, HBase (Hoya).

## Jak działa
- **ResourceManager (RM):** na węźle głównym, globalnie rozdziela zasoby między aplikacje.
- **NodeManager (NM):** na każdym węźle roboczym, uruchamia kontenery i raportuje do RM.
- **Container:** przydział CPU i RAM na węźle, tworzony przez RM na żądanie.
- **ApplicationMaster (AM):** jeden na aplikację, sam działa w kontenerze, negocjuje z RM kolejne kontenery i nadzoruje zadania.
- **Scheduler:** FIFO (kolejka), Capacity (kolejki z gwarantowanym udziałem zasobów), Fair (sprawiedliwy podział między działające aplikacje).
- **Awarie:** AM restartuje zadania na innych węzłach, YARN restartuje AM, a zapasowy RM czeka dzięki ZooKeeperowi.

## Na egzaminie
- Część odpowiedzi na: jak działa Apache Hadoop, jak działa Apache Spark (YARN jako cluster manager).

## Źródła
- [[PW HBD Apache Hadoop 1]] (03 - YARN, 05 - MapReduce)
