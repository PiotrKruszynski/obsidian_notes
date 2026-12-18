# Index

Plik generowany przez `tools/build_index.py` (2026-12-18). Nie edytuj ręcznie.
Notatek: 444. Linia: nazwa (aliasy) - typ - opis. Dopisek `seed` oznacza notatkę do uzupełnienia.

Działy: [[#root]] · [[#ai-ml]] · [[#algorytmy]] · [[#aws]] · [[#bazy-danych]] · [[#c]] · [[#data-engineering]] · [[#docker]] · [[#fastapi]] · [[#projekty]] · [[#python]] · [[#recepty]] · [[#sieci]] · [[#testy]]

## root

- [[00 — MASTER MOC]] (MASTER MOC) - map - Główna mapa nawigacyjna całego vaultu.

## ai-ml

- [[00 — MOC AI-ML]] (MOC AI-ML) - map - llm · LLM- Wiki · Agentic AI Architecture · constrains for agentic ai
- [[Agentic AI Architecture]] (architektura agentowa, agentic AI, AI agents) - concept - brak opisu
- [[constrains for agentic ai]] (constraints for agentic AI, ograniczenia agentów AI) - concept - krótkie pliki
- [[llm]] (large language model, duży model językowy) - concept - brak opisu · seed
- [[LLM- Wiki]] (LLM Wiki, Karpathy wiki) - concept - Karpathy‑style
- [[MIT1 introduction to deep learning]] (deep learning, wprowadzenie do deep learning) - concept - iloczyn kropkowy
- [[MIT2 RRN Transformers]] (RNN, Transformers, transformer, rekurencyjne sieci neuronowe) - concept - MIT pokazuje podstawowy schemat:
- [[PyTorch]] (torch) - tool - images = torch.zeros(10, 3, 256, 256)

## algorytmy

- [[00 — MOC Algorytmy]] (MOC Algorytmy) - map - stack · queue · heap · data structure
- [[algorytm]] (algorithm) - concept - skończony zbiór kroków prowadzący do rozwiązania danego problemu · seed
- [[data structure]] (struktura danych, struktury danych) - concept - data types -> build-in , standard library , 3rd party , custom
- [[heap]] (kopiec) - concept - Sterta (ang. heap) to obszar pamięci RAM, który służy do dynamicznej alokacji pamięci – tzn. przydzielania pamięci w...
- [[queue]] (kolejka, FIFO) - concept - struktura danych FIFO · seed
- [[recursion]] (rekurencja) - concept - wywoływanie samej siebie
- [[stack]] (stos (struktura danych), LIFO) - concept - W kontekście pamięci programu, stack (stos) to specjalny obszar w RAM-ie, który służy do przechowywania:

## aws

- [[00 — MOC AWS]] (MOC AWS) - map - Usługi AWS pogrupowane według kategorii.
- [[AMI]] (Amazon Machine Image) - concept - AMI = template (image) używany do uruchamiania EC2
- [[aws caa scenatio]] (scenariusze AWS, aws scenario) - concept - definition
- [[aws disaster recovery]] (disaster recovery, DR, RTO RPO, odtwarzanie po awarii) - concept - definition
- [[AWS integation and messaging]] (AWS integration and messaging, messaging w AWS, kolejki i zdarzenia AWS) - concept - definition
- [[bastion host]] (bastion, jump host, jump box) - concept - it is ec2 instance name Bastion Host in public subnet. It has _security group_ · seed
- [[Bootstrapping (User Data)]] (User Data, EC2 User Data, bootstrapping) - concept - brak opisu · seed
- [[CIDR]] (Classless Inter-Domain Routing, notacja CIDR, maska podsieci) - concept - Classless Inter-Domain Routing:
- [[Connection Draining  (Deregistration Deley)]] (Connection Draining, Deregistration Delay) - concept - nie wyłączaj serwera od razu i pozwól mu dokończyć to, co już robi · seed
- [[Golden AMI]] - concept - brak opisu · seed
- [[health check]] (health checks) - concept - definition
- [[high availability]] (HA, wysoka dostępność) - concept - it means running your system in at least 2 data centers (== AZ)
- [[mount target]] (EFS mount target) - concept - wejście do Amazon EFS - elastic file system w danej AZ
- [[on-premises with AWS]] (on-prem, hybrid cloud, chmura hybrydowa) - concept - Strategia On-Premises + AWS polega na integracji infrastruktury lokalnej z chmurą AWS.
- [[resource-based policy]] (resource policy, polityka zasobu) - concept - resource-based policy przypięta do zasobu.
- [[scalability]] (skalowalność, skalowanie pionowe i poziome) - concept - to handle grater loads( users) by adapting
- [[serverless in AWS]] (serverless, bezserwerowe) - concept - definition · seed
- [[tier]] (three-tier, architektura trójwarstwowa) - concept - logical layer of an application architecture with specific responsibility · seed
- [[Amazon API Gateway]] (API Gateway, APIGW) - tool - API Gateway = managed service do tworzenia API (HTTP/REST/WebSocket)
- [[Amazon Athena]] (Athena, AWS Athena) - tool - Athena → serverless query engine (SQL on S3)
- [[Amazon Aurora]] (Aurora, AWS Aurora) - tool - Aurora = AWS-native relational DB (MySQL/PostgreSQL compatible)
- [[Amazon CloudFront]] (CloudFront, CDN) - tool - CloudFront = CDN (Content Delivery Network)
- [[Amazon Data Firehose]] (Firehose, Kinesis Data Firehose, Kinesis Firehose) - tool - zarządzany potok dostarczania danych strumieniowych do miejsc docelowych.
- [[Amazon DynamoDB]] (DynamoDB, Dynamo, DDB) - tool - AWS native technology
- [[Amazon EBS Volume]] (EBS, Elastic Block Store) - tool - EBS = block storage (pamięć blokowa) dla EC2
- [[Amazon EC2]] (EC2, Elastic Compute Cloud) - tool - EC2 = compute (VM) w AWS
- [[Amazon ECR]] (ECR, Elastic Container Registry) - tool - Prywatne repozytorium obrazów Docker na AWS.
- [[Amazon ECS]] (ECS, Elastic Container Service, Fargate) - tool - ECS → managed container orchestration (Docker) bez Kubernetes
- [[Amazon EFS - elastic file system]] (EFS, Elastic File System) - tool - EFS = POSIX file storage (system plików NFS) for Linux instanecs
- [[Amazon EKS]] (EKS, Elastic Kubernetes Service, Kubernetes na AWS) - tool - EKS = managed Kubernetes (control plane by AWS)
- [[Amazon ElastiCache]] (ElastiCache, Redis na AWS, Memcached) - tool - ElastiCache = managed in-memory cache (_Redis_, _Memcached_)
- [[Amazon EMR]] (EMR, Elastic MapReduce, AWS EMR) - tool - EMR → managed big data platform (Hadoop/Spark ecosystem)
- [[Amazon EventBridge]] (EventBridge, CloudWatch Events) - tool - centralny router zdarzeń event bus, który działa w modelu push + filtering + routing
- [[Amazon GuardDuty]] (GuardDuty) - tool - logi + ML + threat intel → wykrywanie zagrożeń
- [[Amazon Macie]] (Macie) - tool - S3 objects → analiza zawartości → wykrywanie danych wrażliwych
- [[Amazon MQ]] (ActiveMQ, RabbitMQ na AWS) - tool - Amazon MQ → managed message broker (ActiveMQ / RabbitMQ)
- [[Amazon Neptune]] (Neptune, baza grafowa AWS) - tool - graph database
- [[Amazon OpenSearch]] (OpenSearch, Elasticsearch, Amazon OpenSearch Service) - tool - OpenSearch → managed search & analytics engine (Elasticsearch-based)
- [[Amazon Quicksight]] (QuickSight, AWS QuickSight) - tool - brak opisu · seed
- [[Amazon RDS]] (RDS, Relational Database Service) - tool - RDBMS_ystem_ (=SQL _język_ /OLTP online transaction processing - _typ obciążenia_)
- [[Amazon RDS Custom]] (RDS Custom) - tool - Amazon RDS Custom to wyspecjalizowana usługa bazodanowa przeznaczona dla silników:
- [[Amazon Redshift]] (Redshift, AWS Redshift, Redshift Spectrum) - tool - Redshift → managed data warehouse (OLAP) online _analytical processing_
- [[Amazon S3]] (S3, Simple Storage Service, bucket) - tool - Amazon S3 = object storage
- [[Amazon SNS]] (SNS, Simple Notification Service) - tool - SNS = pub/sub messaging (push model)
- [[Amazon SQS]] (SQS, Simple Queue Service, kolejka SQS) - tool - SQS = managed durable message queue (asynchronous decoupling layer między komponentami)
- [[auto scaling group]] (ASG, Auto Scaling, EC2 Auto Scaling) - tool - scale out → increase instances
- [[AWS App Runner]] (App Runner) - tool - App Runner → fully managed PaaS dla web apps (code / Docker → running service)
- [[AWS App2Container A2C]] (App2Container, A2C) - tool - CLI tool for migrating and modernizing Java and .NET web apps into Docker Containers · seed
- [[AWS Certificate Manager ACM]] (ACM, Certificate Manager) - tool - Easily provision, manage, and deploy TLS Certificates
- [[AWS CloudTrail]] (CloudTrail) - tool - CloudTrail = audit + logging wykonanej akcji, kliknięcia (API calls) w AWS
- [[AWS Cognito]] (Cognito, Amazon Cognito, User Pools) - tool - User logs in → Cognito → token (JWT) → access to app / AWS
- [[AWS Config]] - tool - AWS Config → resource configuration tracking + compliance auditing
- [[AWS DataSync]] (DataSync) - tool - DataSync = automatyczny, szybki transfer danych (on-prem ↔ AWS / AWS ↔ AWS)
- [[AWS Direct Connect DX]] (Direct Connect, DX) - tool - Direct Connect = dedicated private connection (on-prem → AWS)
- [[AWS Elasti Beanstalk]] (Elastic Beanstalk, AWS Elastic Beanstalk, Beanstalk) - tool - WS Elastic Beanstalk is a managed service that provides a developer-centric approach to deploying and scaling...
- [[AWS ENI]] (ENI, Elastic Network Interface) - tool - ENI (Elastic Network Interface) = virtual NIC w VPC (network identity)
- [[AWS FSx]] (FSx, FSx for Lustre, FSx for Windows) - tool - FSx = managed file systems (nie object, nie block)
- [[AWS Global Accelerator]] (Global Accelerator) - tool - Global Accelerator = network layer optimizer (TCP/UDP)
- [[AWS Glue]] (Amazon Glue, Glue, Glue Data Catalog, Glue crawler) - tool - Glue → serverless batch ETL service + Data Catalog
- [[AWS IAM Identity Center]] (IAM Identity Center, AWS SSO, SSO) - tool - one login (single sign-on) for all · seed
- [[AWS Lake Formation]] (Lake Formation) - tool - Data Lake → centralne repo danych (S3) w raw form (structured + semi + unstructured)
- [[AWS Lambda]] (Lambda, funkcja Lambda, FaaS) - tool - Lambda → serverless compute (run code without servers)
- [[AWS Organizations]] (Organizations, SCP, Service Control Policies) - tool - AWS Organizations to control plane dla multi-account AWS → zamiast jednego konta robisz isolation + governance przez...
- [[AWS Private Link]] (PrivateLink, AWS PrivateLink) - tool - PrivateLink = private connection to service via VPC Endpoint
- [[AWS Route 53]] (Route 53, Route53, DNS w AWS) - tool - Route 53 = managed DNS + routing policy engine
- [[AWS Shield]] (Shield, ochrona DDoS) - tool - DDoS (Distributed Denial of Service) to atak polegający na zalaniu systemu ogromną ilością ruchu, aby przestał działać...
- [[AWS snowball]] (Snowball, Snow Family) - tool - Highly-secure,
- [[AWS Storage Gateway]] (Storage Gateway) - tool - Storage Gateway = hybrid _ONLY_ storage (on-prem ↔ AWS)
- [[AWS Transfer Family]] (Transfer Family, SFTP na AWS) - tool - Transfer Family = usługa managed file transfer in/out of S3 or EFS using FTP protocol
- [[CloudWatch]] (Amazon CloudWatch, CloudWatch Logs, CloudWatch Alarms) - tool - CloudWatch → monitoring + observability
- [[CloudWatch Metrics]] (metryki CloudWatch) - tool - metrics for every services in AWS
- [[DMS AWS Database Migration Service]] (DMS, AWS DMS, Database Migration Service) - tool - DMS = migracja baz danych z minimal downtime
- [[DocumentDB]] (Amazon DocumentDB, DocDB) - tool - similar to _Aurora_ (architektura rozproszona storage + compute) but compatible with _MongoDB_ API
- [[IAM]] (AWS IAM, Identity and Access Management, role IAM, IAM policy) - tool - IAM → authentication (who?) + authorization (what?)
- [[Internet Gateway IGW]] (IGW, Internet Gateway) - tool - komponent VPC , który zapewnia dwukierunkową komunikację między zasobami w twojej chmurze a Internetem. Umożliwia...
- [[Keyspaces for Apache Cassandra]] (Amazon Keyspaces, Keyspaces) - tool - managed Apache Cassandra-compatible database service
- [[Kinesis Data Streams]] (Kinesis, KDS, Amazon Kinesis) - tool - KDS → real-time streaming platform (ordered, replay able event log)
- [[load balancer]] (ELB, ALB, NLB, Elastic Load Balancing) - tool - Load Balancer = managed service, który rozdziela ruch na wiele backendów (targets)
- [[NACLs]] (NACL, Network ACL, Network Access Control List) - tool - NACLs act as a firewall that controls traffic to and from your subnets.
- [[NAT]] (NAT Gateway, NAT Instance, Network Address Translation) - tool - NAT = (tylko) outbound internet access dla private subnet , odpowiedź sama wraca
- [[S2S VPN]] (Site-to-Site VPN, AWS Site-to-Site VPN) - tool - definition
- [[security group]] (SG, security groups, grupa bezpieczeństwa) - tool - Security Group = statefull, instance-level firewall (L4) with only ALLOW rule
- [[target groups]] (target group) - tool - target groups = collection of backends (np. EC2, ECS tasks, IP adress) do których load balancer faktycznie wysyła ruch
- [[Transit Gateway]] (TGW, AWS Transit Gateway) - tool - zamiast wielu połączeń typu VPC peering
- [[VPC]] (Virtual Private Cloud, Amazon VPC) - tool - VPC (Virtual Private Cloud): A private network within AWS
- [[VPC endpoints]] (VPC endpoint, Gateway endpoint, Interface endpoint) - tool - VPC Endpoint = private access to AWS services (bez Internetu, to nie tunel)
- [[VPC Flow Logs]] (Flow Logs) - tool - VPC Flow Logs to funkcja, która zbiera informacje o ruchu sieciowym w Twoim VPC. Rejestruje zarówno ruch przychodzący,...
- [[VPN]] (Virtual Private Network) - tool - VPN = encrypted tunnel over Internet
- [[VPN CloudHub]] (CloudHub) - tool - provide secure communication between multiple sites if you have multiple VPN connection · seed

## bazy-danych

- [[00 — MASTER MOC Bazy danych (SQL + DDIA)]] (MASTER MOC Bazy danych (SQL + DDIA)) - map - Nadrzędny punkt wejścia łączący dwie warstwy wiedzy o bazach: warstwę zapytań (SQL pod rozmowę — jak pisać i nie wpaść...
- [[00 — MOC SQL (DDIA)]] (MOC SQL (DDIA)) - map - Punkt wejścia do notatek z Designing Data-Intensive Applications (Kleppmann, 2017), rozdział SQL i relacyjne bazy...
- [[00 — MOC SQL (zapytania)]] (MOC SQL (zapytania)) - map - Punkt wejścia do vaultu SQL pod rozmowę kwalifikacyjną. Zakres przekrojowy: fundament → średni → kluczowe zaawansowane...
- [[ACID — co to naprawdę znaczy]] (ACID, atomicity consistency isolation durability) - concept - ACID to cztery gwarancje transakcji. Brzmią prosto, ale każda ma subtelne implikacje. Kleppmann: "C w ACID to marketing...
- [[Agregacje i GROUP BY]] (GROUP BY, aggregations, COUNT SUM AVG) - concept - Funkcje agregujące (COUNT/SUM/AVG/MIN/MAX) zwijają wiele wierszy w jedną wartość, a GROUP BY robi to osobno dla każdej...
- [[B-Tree — jak SQL przechowuje dane]] (B-Tree, B-drzewo, B+Tree) - concept - B-Tree to drzewo zbalansowane na stałych blokach dyskowych. Niemal wszystkie relacyjne bazy używają go jako domyślnej...
- [[CASE WHEN]] (CASE) - concept - CASE WHEN to "if/else" wewnątrz zapytania — zwraca różne wartości zależnie od warunku; jego najmocniejsze rozmowowe...
- [[COALESCE i NULLIF]] (COALESCE, NULLIF) - concept - COALESCE zwraca pierwszą nie-NULL wartość z listy (zastępuje NULL czymś sensownym), a NULLIF zamienia konkretną wartość...
- [[CREATE VIEW]] (VIEW, widok, widoki SQL) - concept - VIEW (widok) to wirtualna tabela — zapisane zapytanie SELECT, które działa jak tabela. Gdy ktoś SELECT-uje z widoku,...
- [[CTE (WITH)]] (CTE, Common Table Expression, WITH) - concept - CTE (Common Table Expression, klauzula WITH) to nazwane podzapytanie zdefiniowane na górze zapytania — poprawia...
- [[Database]] (baza danych, DBMS) - concept - Baza danych to zbiór danych + mechanizmy zapisu, odczytu, aktualizacji i wyszukiwania, wysoka dostępność dla wielu...
- [[DELETE, TRUNCATE i DROP]] (DELETE, TRUNCATE, DROP) - concept - Wszystkie trzy "usuwają", ale na różnym poziomie: DELETE kasuje wybrane wiersze (i da się cofnąć w transakcji),...
- [[Dirty Read, Non-Repeatable Read, Phantom Read]] (dirty read, phantom read, non-repeatable read, anomalie odczytu) - concept - Trzy klasy anomalii transakcyjnych. Im słabszy poziom izolacji, tym więcej anomalii. Musisz wiedzieć które cię dotyczą...
- [[EXISTS kontra IN]] (EXISTS, EXISTS vs IN) - concept - IN sprawdza przynależność do listy wartości, EXISTS sprawdza, czy podzapytanie zwraca cokolwiek — różnią się...
- [[Impedance Mismatch — SQL a obiekty]] (impedance mismatch, ORM, niedopasowanie obiektowo-relacyjne) - concept - Impedance mismatch = niezgodność między obiektowym modelem kodu a relacyjnym modelem bazy. Musisz tłumaczyć między nimi...
- [[Indeks — jak działa i kiedy pomaga]] (indeks, index, indeksy SQL) - concept - Indeks to dodatkowa struktura (zwykle B-drzewo), która pozwala bazie znaleźć wiersze bez skanowania całej tabeli —...
- [[JOIN — siła relacyjnego modelu]] - concept - JOIN przeniesiony do bazy to główna przewaga modelu relacyjnego nad dokumentowym (NoSQL). Kleppmann: w modelu...
- [[JOIN — typy i co zwracają]] (JOIN, INNER JOIN, LEFT JOIN, typy JOIN) - concept - JOIN łączy wiersze z dwóch tabel po warunku (zwykle PK=FK); typ JOIN-a decyduje, co zrobić z wierszami bez dopasowania...
- [[Kiedy SQL, kiedy NoSQL]] (SQL vs NoSQL) - concept - Nie ma odpowiedzi "SQL zawsze" ani "NoSQL jest nowocześniejszy". Każdy model danych ma swoje przypadki użycia....
- [[Klucz główny i obcy]] (primary key, foreign key, PK, FK) - concept - Klucz główny (PK) jednoznacznie identyfikuje wiersz w tabeli; klucz obcy (FK) to kolumna wskazująca na PK innej tabeli...
- [[Logiczna kolejność wykonania zapytania]] (kolejność wykonania SQL, order of execution, FROM WHERE GROUP BY HAVING SELECT) - concept - SQL wykonuje klauzule w innej kolejności, niż je piszesz: najpierw FROM, na końcu SELECT i ORDER BY — co tłumaczy...
- [[LSM-Tree vs B-Tree — porównanie]] (LSM-Tree, LSM, SSTable) - concept - LSM-Tree pisze szybko (zawsze append), B-Tree czyta szybko (stała liczba seek'ów). Wybór zależy od stosunku odczytów do...
- [[Model relacyjny]] (relational model, relacyjna baza danych, RDBMS) - concept - Baza relacyjna to zbiór tabel (relacji), gdzie wiersz to jeden rekord, kolumna to jeden atrybut, a powiązania między...
- [[Model Relacyjny — dlaczego wygrał]] - concept - Model relacyjny wygrał, bo ukrywa ścieżki dostępu za optymalizatorem — programista mówi CO chce, nie JAK tego szukać.
- [[MVCC — Snapshot Isolation]] (MVCC, snapshot isolation, multi-version concurrency control) - concept - MVCC (Multi-Version Concurrency Control) daje każdej transakcji "zdjęcie" bazy z momentu startu. Czytasz swoją kopię —...
- [[Normalizacja (1NF, 2NF, 3NF)]] (normalizacja, normalization, 1NF, 3NF) - concept - Normalizacja to rozkładanie danych na tabele tak, by każdy fakt był zapisany raz — eliminuje powtarzanie i anomalie...
- [[Normalizacja vs Denormalizacja]] (denormalizacja, denormalization) - concept - Normalizacja eliminuje duplikację danych kosztem JOIN-ów. Denormalizacja przyspiesza odczyty kosztem duplikacji i...
- [[NoSQL]] (bazy NoSQL, nierelacyjne bazy danych) - concept - Teoria distributed systems: dlaczego NoSQL powstał, CAP, BASE, eventual consistency, replikacja, sharding, quorum...
- [[NULL i logika trójwartościowa]] (NULL, three-valued logic, IS NULL) - concept - NULL znaczy "brak wartości / nieznane", a nie zero ani pusty string — i wciąga SQL w logikę trójwartościową...
- [[Podzapytania (subqueries)]] (subquery, podzapytanie, podzapytanie skorelowane) - concept - Podzapytanie to zapytanie w zapytaniu; bywa skalarne (zwraca jedną wartość), wielowierszowe (do IN/EXISTS) albo...
- [[Poziomy izolacji transakcji]] (isolation levels, READ COMMITTED, REPEATABLE READ, SERIALIZABLE) - concept - Pełna izolacja (serializable) jest droga, więc bazy oferują słabsze poziomy, z których każdy dopuszcza określone...
- [[Pytania: indeksy, projektowanie i transakcje]] - concept - Pytania "systemowe", sprawdzające, czy rozumiesz koszty i projektowanie, nie tylko składnię. Bazy: Indeks — jak działa...
- [[Pytania: JOIN-y]] - concept - JOIN-y padają niemal zawsze. Klucz to umieć powiedzieć, co dzieje się z wierszami bez dopasowania. Baza: JOIN — typy i...
- [[Pytania: kolejność wykonania i WHERE vs HAVING]] - concept - Najczęstszy "filtr na zrozumienie" na rozmowach SQL. Jeśli umiesz wyprowadzić odpowiedzi z kolejności wykonania,...
- [[Pytania: NULL i agregacje]] - concept - NULL to ulubiona pułapka rozmówców, bo łamie intuicję z innych języków. Baza: NULL i logika trójwartościowa i Agregacje...
- [[Pytania: window functions]] - concept - Odróżnia kandydata średniozaawansowanego od podstawowego. Baza: Window functions.
- [[SELECT i filtrowanie (WHERE)]] (SELECT, WHERE) - concept - SELECT wybiera kolumny, FROM źródło, WHERE odfiltrowuje wiersze po warunku — to szkielet każdego zapytania...
- [[Self-join]] (self join, złączenie tabeli z samą sobą) - concept - Self-join to JOIN tabeli z samą sobą — używasz dwóch aliasów tej samej tabeli, by porównywać wiersze między sobą;...
- [[SQL jako język deklaratywny]] (declarative SQL, język deklaratywny) - concept - SQL jest deklaratywny — opisujesz WYNIK, nie algorytm. Baza sama wybiera plan wykonania. To nie komfort składni, to...
- [[transactions]] (transakcje, transaction) - concept - Implementacja transakcji przez context manager w Pythonie + SQLAlchemy. Teoria ACID → Transakcje i ACID.
- [[Transakcje i ACID]] (transakcja, COMMIT, ROLLBACK) - concept - Transakcja grupuje kilka operacji w jedną "wszystko albo nic"; ACID to cztery gwarancje, które baza relacyjna daje...
- [[types of databases]] (typy baz danych, rodzaje baz danych) - concept - Przykłady: PostgreSQL, MySQL, SQL Server, Oracle, DB2
- [[UNION, DISTINCT i czyszczenie wyniku]] (UNION, UNION ALL, DISTINCT) - concept - DISTINCT usuwa duplikaty wierszy, UNION skleja wyniki dwóch zapytań usuwając duplikaty, a UNION ALL skleja zachowując...
- [[WAL — Write-Ahead Log]] (WAL, write-ahead log, write ahead logging) - concept - WAL to append-only dziennik zmian na dysku. Każda modyfikacja trafia najpierw do WAL, potem do rzeczywistych struktur....
- [[WHERE kontra HAVING]] (HAVING, WHERE vs HAVING) - concept - WHERE filtruje wiersze przed grupowaniem, HAVING filtruje grupy po grupowaniu — różnica wynika wprost z kolejności...
- [[Window functions]] (funkcje okna, OVER, PARTITION BY, ROW_NUMBER) - concept - Funkcje okienkowe liczą wartość "po grupie" wierszy, ale — w przeciwieństwie do GROUP BY — nie zwijają wierszy: każdy...
- [[Cassandra database]] (Cassandra, Apache Cassandra) - tool - main: #database #nosql #distributed #cassandra
- [[MongoDB]] (Mongo) - tool - MongoDB to document database — przechowuje dane jako dokumenty BSON (JSON-like), bez sztywnego schematu. Dobra gdy dane...
- [[00 — Setup Sakila (Docker)]] (Sakila, baza Sakila, setup Sakila) - recipe - Sakila to przykładowa baza MySQL (wypożyczalnia DVD): ~16 tabel z realnymi relacjami M:N i łańcuchami kluczy obcych....
- [[Seria 1 — SELECT i JOINy]] - project - Osiem zadań od prostego filtrowania do łańcuchów 4 JOIN-ów i LEFT JOIN z NULL-em. Najpierw rozwiąż sam w kontenerze (00...
- [[Seria 2 — Agregacje i GROUP BY]] - project - Osiem zadań na GROUP BY, HAVING i pułapki COUNT-a z NULL-ami. Warunek wejścia: Seria 1 zrobiona — tu JOIN-y są...
- [[Seria 3 — Podzapytania i CTE]] - project - Siedem zadań: od podzapytania skalarnego, przez pułapkę NOT IN z NULL-em, po rekurencyjne CTE generujące kalendarz. Tu...
- [[Seria 4 — Window functions]] - project - Siedem zadań na funkcje okienkowe: rankingi, running total, LAG i udziały procentowe. Kluczowa lekcja serii: okno NIE...

## c

- [[00 — MOC C]] (MOC C) - map - To Map of Content — punkt wejścia do działu C. Nie czyta się jej liniowo: wchodzisz, klikasz w notatkę, której teraz...
- [[argc i argv]] (argc, argv, argumenty programu) - concept - int main(int argc, char argv) — argumenty wiersza poleceń
- [[array - c]] (tablica w C, array, tablice) - concept - tablica = zmienne jednego typu obok siebie w pamięci, indeksowane od 0: int tab[5] = {10,20,30,40,50};
- [[Arytmetyka ASCII]] (ASCII, ASCII arithmetic, char to int) - concept - char to mała liczba całkowita — każdy znak ma kod: '0'=48 … '9'=57, 'A'=65, 'a'=97
- [[bits operator - c]] (operatory bitowe, bitwise operators, przesunięcie bitowe) - concept - liczby w pamięci to bity; operatory bitowe działają bit po bicie (przykłady dla x=5 → 0101, y=3 → 0011)
- [[Deklaracja kontra definicja]] (declaration vs definition, deklaracja, definicja, extern) - concept - kompilator widzi każdy .c osobno (Potok kompilacji w C) — o funkcjach z innych plików mówisz mu deklaracją
- [[free, leak i use-after-free]] (free, memory leak, wyciek pamięci, use-after-free) - concept - Gdy w serii alokacji któryś malloc zwróci NULL, zwolnij wcześniejsze bloki przed return — inaczej wyciekają.
- [[function C]] (funkcja w C, prototyp funkcji) - concept - funkcja = zbiór instrukcji pod identyfikatorem; cel: reużywalność
- [[Header file]] (plik nagłówkowy, nagłówek, .h) - concept - plik .h = deklaracje pisane raz, wklejane przez #include do każdego .c, który ich potrzebuje
- [[Include guard]] (#ifndef, pragma once, strażnik nagłówka) - concept - problem: #include to dosłowne wklejanie — gdy a.h i b.h obie wklejają utils.h, jego treść trafia do .c dwa razy →...
- [[Kropka kontra strzałka]] (dot vs arrow, operator ->, operator strzałki) - concept - masz strukturę → kropka: p.x = 42;
- [[main - c]] (funkcja main w C) - concept - argv[i] > argv[j] porównuje adresy, nie tekst — używaj strcmp. Start od i = 0 wypisuje nazwę programu. argv to tablica,...
- [[Makro]] (macro, #define) - concept - Argument bez nawiasów psuje kolejność działań → Pułapka precedencji w makrach. Makro używające argumentu dwa razy (np....
- [[malloc, void gwiazdka i size_t]] (malloc, void *, size_t, alokacja dynamiczna) - concept - c
- [[Pamięć to taśma adresów]] (pamięć, memory model, adresy pamięci) - concept - pamięć = długi rząd ponumerowanych komórek po 1 bajcie; numer komórki to adres
- [[Podwójny wskaźnik char gwiazdka gwiazdka]] (char **, double pointer, podwójny wskaźnik, wskaźnik na wskaźnik) - concept - char — znak · char — string (adres 1. znaku) · char — tablica stringów (adres 1. wskaźnika)
- [[pointers - c]] (pointers) - concept - Praktyczne pułapki przy pisaniu — teoria w Wskaźnik i Przekazywanie przez wartość kontra przez adres.
- [[Potok kompilacji w C]] (compilation pipeline, kompilacja, linker, preprocessing compiling linking) - concept - preprocesor działa zanim kompilator zobaczy kod — błędy makr powstają na etapie tekstu
- [[Preprocesor to silnik wklejania tekstu]] (preprocesor, preprocessor, #include) - concept - pracownik, który nie zna C — umie tylko przepisywać tekst, zanim kompilator cokolwiek zobaczy
- [[Przekazywanie przez wartość kontra przez adres]] (pass by value, pass by reference, przekazywanie przez wskaźnik) - concept - w C argument idzie do funkcji przez wartość — funkcja pracuje na kopii, oryginał nietknięty
- [[Pułapka precedencji w makrach]] (macro precedence, nawiasy w makrach) - concept - #define SQUARE(x) x x + SQUARE(2 + 3) → dosłowne podstawienie: 2 + 3 2 + 3 = 11, nie 25
- [[Rekurencja i stos wywołań]] (call stack, stos wywołań, stack frame, rekurencja w C) - concept - każde wywołanie funkcji dostaje własną ramkę na stosie (argumenty + zmienne lokalne)
- [[Stos kontra sterta]] (stack vs heap, stos, sterta) - concept - int tab[100]; return (tab); — tab znika w momencie return, wywołujący dostaje wskaźnik na śmieci (dangling pointer)....
- [[str - c]] (string functions, strlen, funkcje str) - concept - string = tablica char + \0; teoria → String i null terminator
- [[String i null terminator]] (null terminator, C string, łańcuch znaków, NUL) - concept - w C nie ma typu "string": to char na pierwszy znak + \0 (bajt 0) na końcu
- [[Struktura]] (struct, struktura w C) - concept - grupuje kilka zmiennych (pól) w jedną całość leżącą obok siebie w pamięci
- [[typedef]] (alias typu) - concept - tworzy alias typu rozumiany przez kompilator: typedef int t_bool; — odtąd t_bool = int
- [[write i deskryptory plików]] (write, file descriptor, deskryptor pliku, fd) - concept - ssize_t write(int fd, const void buf, size_t count) — syscall: wypisz count bajtów spod adresu buf
- [[Wskaźnik]] (pointer, wskaźniki, dereferencja, operator adresu) - concept - zmienna, która zamiast wartości trzyma adres innej komórki pamięci
- [[Znacznik końca tablicy (sentinel)]] (sentinel, NULL-terminated array, wartownik) - concept - gdy funkcja nie zna długości tablicy, na końcu stoi umówiona wartość-strażnik — czytający jedzie, aż na nią trafi

## data-engineering

- [[00 Mapa Data Engineering]] (Mapa Data Engineering, MOC Data Engineering, MOC Big Data, mapa Big Data) - map - Pojęcia i narzędzia w kolejności nauki. Notatki ze statusem seed mają na razie jedno zdanie i czekają na ingest zajęć.
- [[Big Data]] (3V, Volume Velocity Variety, Lambda architecture, Kappa architecture) - concept - Big data is _high-volume_, _high-velocity_ and _high-variety_ information assets that demand cost-effective, innovative... · pw-bigdata
- [[Data catalog]] (katalog danych, katalog metadanych, metastore, Hive Metastore) - concept - Centralny spis metadanych: jakie tabele istnieją, jaki mają schemat i gdzie fizycznie leżą dane; z katalogu korzystają... · seed · pw-bigdata, rozmowa-de
- [[Data Lake]] (jezioro danych) - concept - Data Lake to centralny storage (najczęściej object storage), gdzie trzymasz surowe dane w dowolnym formacie, a schemat... · seed · pw-bigdata
- [[Data lakehouse]] (lakehouse, jezioro-hurtownia) - concept - Architektura, która na tanim object storage data lake daje cechy hurtowni (transakcje ACID, schemat, wersjonowanie)... · seed · pw-bigdata, rozmowa-de
- [[Data lineage]] (lineage, rodowód danych, pochodzenie danych) - concept - Informacja, skąd pochodzą dane i przez jakie transformacje przeszły, zanim trafiły do tabeli lub raportu. · seed · pw-bigdata, rozmowa-de
- [[Data warehouse]] (DWH, hurtownia danych, EDW, enterprise data warehouse) - concept - Centralna baza analityczna z danymi z wielu systemów, oczyszczonymi i ułożonymi w ustalony schemat przed zapisem... · seed · pw-bigdata, rozmowa-de
- [[ETL]] (ELT, Extract Transform Load, ETL vs ELT, ekstrakcja transformacja ładowanie) - concept - Proces przenoszenia danych ze źródeł do miejsca analizy w trzech krokach: extract (pobierz), transform (przekształć),... · pw-bigdata, rozmowa-de
- [[MapReduce]] (Map Reduce, map reduce) - concept - definition · seed · pw-bigdata
- [[Medallion architecture]] (medallion, bronze silver gold, architektura medalionowa, warstwy bronze silver gold) - concept - Układ warstw danych w lakehouse: bronze (dane surowe), silver (oczyszczone i ujednolicone), gold (agregaty i modele... · seed · pw-bigdata, rozmowa-de
- [[OLTP vs OLAP]] (OLTP, OLAP, Online Transaction Processing, Online Analytical Processing) - concept - OLTP to obsługa wielu krótkich transakcji na pojedynczych rekordach (systemy operacyjne, zapis wierszowy), a OLAP to... · seed · pw-bigdata, rozmowa-de
- [[Open table formats]] (Delta Lake, Apache Iceberg, Iceberg, Apache Hudi) - concept - Warstwa metadanych nad plikami (zwykle Parquet) w object storage, która daje tabelom transakcje ACID, ewolucję schematu... · seed · pw-bigdata, rozmowa-de
- [[Parquet]] (Apache Parquet, format kolumnowy, columnar format, columnar storage) - concept - Kolumnowy format plików: wartości jednej kolumny leżą obok siebie, więc zapytanie analityczne czyta tylko potrzebne... · seed · pw-bigdata, rozmowa-de
- [[Schema-on-write vs Schema-on-read]] (schema-on-read, schema-on-write, schema on read, schemat przy odczycie) - concept - Schema-on-write wymusza schemat przy zapisie (baza relacyjna, hurtownia), a schema-on-read zapisuje dane tak, jak... · seed · pw-bigdata, rozmowa-de
- [[Apache Hadoop]] (Hadoop) - tool - Hadoop = batch processing + distributed storage HDFS · pw-bigdata
- [[Apache Kafka]] (Kafka, broker komunikatów, topic, consumer group) - tool - Rozproszony log zdarzeń: producenci dopisują komunikaty do topiców podzielonych na partycje, a konsumenci czytają je we... · seed · pw-bigdata, rozmowa-de
- [[Apache Spark]] (Spark, PySpark, RDD, Spark DataFrame) - tool - Hadoop · seed
- [[dbt]] (data build tool, dbt Core, dbt-core, modele dbt) - tool - Narzędzie do transformacji danych w SQL wewnątrz hurtowni (krok T w ELT): modele to zapytania SELECT, które dbt... · seed · pw-bigdata, rozmowa-de
- [[HDFS]] (Hadoop Distributed File System, NameNode, DataNode) - tool - definition · seed · pw-bigdata
- [[Snowflake]] (Snowflake Data Cloud, virtual warehouse, hurtownia Snowflake) - tool - Chmurowa hurtownia danych z rozdzielonym storage i compute: dane leżą raz, a zapytania wykonują niezależnie skalowane... · seed · pw-bigdata, rozmowa-de
- [[Trino]] (Presto, PrestoDB, PrestoSQL, Presto i Trino) - tool - Rozproszony silnik zapytań SQL bez własnego storage: odpytuje dane tam, gdzie leżą (S3, HDFS, bazy). Trino to fork... · seed · pw-bigdata, rozmowa-de
- [[YARN]] (Yet Another Resource Negotiator, Hadoop YARN) - tool - definition · seed · pw-bigdata

## docker

- [[docker]] (kontener, container, konteneryzacja) - tool - narzędzie do konteneryzacji, które umożliwia tworzenie, uruchamianie i zarządzanie aplikacjami w odizolowanych...
- [[docker compose]] (docker-compose, compose.yaml) - tool - To narzędzie służące do definiowania i uruchamiania wielu kontenerów jako jednej aplikacji (np. Django + PostgreSQL +... · seed
- [[docker file]] (Dockerfile) - tool - To plik tekstowy z instrukcjami budowania obrazu Dockera. Zawiera m.in. bazowy obraz (FROM), polecenia kopiujące pliki,... · seed
- [[docker image]] (obraz Docker, image) - tool - Obraz Dockera to niezmienna „migawka” środowiska aplikacji: zawiera system plików, zależności, kod źródłowy i... · seed
- [[tmux]] (terminal multiplexer) - tool - brak opisu

## fastapi

- [[00 — MOC FastAPI]] (MOC FastAPI) - map - Mapa treści pod rozmowę rekrutacyjną (junior Python backend). Nie czytaj
- [[APIRouter]] (router FastAPI) - concept - APIRouter to "mini-aplikacja" gromadząca trasy jednej domeny (users, items)
- [[5 - Notes/FastAPI-vault/Koncepcje/ASGI vs WSGI|ASGI vs WSGI]] (ASGI, WSGI) - concept - WSGI obsługuje jedno żądanie na wątek i blokuje się na czekaniu (np. na bazę
- [[async def vs def w FastAPI]] (async def, async w FastAPI) - concept - async def mówi FastAPI "ufaj mi, nigdzie się nie zablokuję — puść mnie w
- [[Automatyczna dokumentacja OpenAPI]] (OpenAPI, Swagger, Swagger UI) - concept - FastAPI z samych adnotacji typów buduje schemat OpenAPI (JSON opisujący każde
- [[Depends — wstrzykiwanie zależności]] (Depends, dependency injection, DI) - concept - Depends(funkcja) mówi FastAPI "zanim wywołasz mój endpoint, wywołaj tę
- [[FastAPI na tle Flask i Django]] (FastAPI vs Flask, FastAPI vs Django) - concept - Flask to minimalny zestaw "zrób wszystko sam", Django to kompletna fabryka z
- [[FastAPI — framework na Starlette i Pydantic]] (FastAPI, Starlette) - concept - FastAPI to cienka warstwa kleju, która łączy Starlette (asynchroniczna obsługa
- [[HTTPException]] (obsługa błędów FastAPI) - concept - raise HTTPException(status_code=404, detail="...") to sposób, by z dowolnej
- [[Middleware w FastAPI]] (middleware) - concept - Middleware to funkcja opakowująca każde żądanie — widzi je przed routingiem
- [[Model Pydantic]] (Pydantic, BaseModel, walidacja danych) - concept - Model Pydantic to klasa z adnotacjami typów, która na granicy systemu zamienia
- [[Path operation]] (endpoint, route, @app.get) - concept - Path operation to para "ścieżka + metoda HTTP" przypięta dekoratorem do
- [[response_model]] (response model, schemat odpowiedzi) - concept - response_model to filtr na wyjściu: cokolwiek zwróci funkcja, FastAPI
- [[Skąd FastAPI bierze parametry]] (path params, query params, request body, parametry FastAPI) - concept - FastAPI patrzy na sygnaturę funkcji i wnioskuje źródło każdego parametru z
- [[TestClient]] (testy FastAPI) - concept - TestClient wywołuje aplikację FastAPI w pamięci, bez uruchamiania serwera i
- [[Ściąga na rozmowę]] (ściąga FastAPI, FastAPI rozmowa) - concept - Najczęstsze pytania o FastAPI z odpowiedzią w dwóch zdaniach każdą — do
- [[Uvicorn]] (serwer ASGI) - tool - Uvicorn to serwer ASGI — program, który nasłuchuje na porcie, rozumie surowe
- [[Mini CRUD — kompletny przykład]] (CRUD FastAPI, mini CRUD) - recipe - Jeden plik łączący wszystkie koncepcje z vaultu w działające API — przepisz

## projekty

- [[00 — MOC FastAPI Rekrutacja]] (MOC FastAPI Rekrutacja) - map - Punkt wejścia do vaultu. Czytaj nie liniowo — wchodź przez pytanie, które cię blokuje.
- [[5 - Notes/Projekty/fastapi-rekrutacja/Koncepcje/ASGI vs WSGI|ASGI vs WSGI]] (ASGI, WSGI) - concept - WSGI to synchroniczny protokół — jeden request blokuje wątek do końca obsługi; ASGI to asynchroniczny — jeden wątek...
- [[async def vs def w FastAPI — kiedy co]] - concept - W FastAPI piszesz async def gdy używasz bibliotek które obsługują await (async ORM, httpx, aiofiles) — wtedy zwalniasz...
- [[Automatyczna dokumentacja OpenAPI — skąd FastAPI wie co wygenerować]] - concept - FastAPI generuje specyfikację OpenAPI 3.x w locie — analizuje dekoratory (ścieżka, metoda), type hints parametrów i...
- [[Dekorator @app.get i co się za nim kryje]] - concept - @app.get("/path") rejestruje funkcję jako handler HTTP GET dla danej ścieżki i jednocześnie analizuje jej sygnaturę —...
- [[Depends — jak działa DI w FastAPI]] - concept - Depends() to mechanizm Dependency Injection w FastAPI — zamiast tworzyć zasoby (sesję DB, token auth, konfigurację)...
- [[FastAPI co to jest i skąd się wziął]] - concept - FastAPI to framework webowy dla Pythona zbudowany na ASGI (asynchroniczny), który używa type hints do walidacji danych...
- [[Pydantic model — co robi i dlaczego]] - concept - Pydantic model to klasa Pythona dziedzicząca z BaseModel, która przy tworzeniu instancji automatycznie waliduje i...
- [[Response model — dlaczego oddzielny schemat wyjściowy]] - concept - response_model w dekoratorze definiuje kształt odpowiedzi i filtruje dane wyjściowe — bez niego FastAPI zwróci wszystko...
- [[TestClient — jak testować FastAPI bez serwera]] - concept - TestClient to wrapper Starlette'a oparty na httpx, który wykonuje requesty HTTP bezpośrednio w procesie Pythona bez...
- [[edd]] - project - reagujemy na zdarzenia · seed
- [[english]] - project - (stuck) in a rut
- [[jevons paradox]] (paradoks Jevonsa) - project - zwiększenie efektywności prowadzi do zwiększenia zużycia · seed
- [[lekarz_app]] - project - wybierz plan
- [[mvp]] (Minimum Viable Product) - project - działająca funkcjonalność, bez dodatkowych funkcjonalności · seed
- [[poc]] (Proof of Concept) - project - proof of concent · seed
- [[project]] - project - poc - max 6 tyg · seed
- [[road to AI project]] - project - research - business / ux / technical
- [[road to project]] - project - 1. Idea
- [[rozmowa kwalifikacyjna]] (interview, rozmowa rekrutacyjna) - project - 1. [range(10)] nie ewaluuje range'a
- [[scrum]] (sprint) - project - brak opisu · seed
- [[SDLC]] (Software Development Life Cycle, cykl życia oprogramowania) - project - brak opisu
- [[template]] - project - design pattern

## python

- [[00 — MOC Python]] (MOC Python) - map - Punkt wejścia do notatek Python. Wchódź przez temat, który cię blokuje.
- [[__closure__]] - concept - __closure__ to atrybut funkcji, który zawiera zmienne przechwycone z zakresu zewnętrznego (closure variables). · seed
- [[__doc__]] (docstring) - concept - przechowuje dokumentację
- [[__init__]] (init, konstruktor, inicjalizator) - concept - odpowiada za ustawienie początkowego stanu obiektu (np. przypisanie wartości pól).
- [[__new__]] (new) - concept - konstruktor, który tworzy obiekt.
- [[__set_name]] (__set_name__) - concept - jeżeli potrzebujesz __set_name to powinieneś używać deskryptora z __set_name zamist metaklasy
- [[__slots__]] (slots) - concept - Przy dziedziczeniu musimy pamiętać aby zawsze dodawać slots do Y(x)
- [[__str__]] (str(), __str__ vs __repr__) - concept - reprezentacja tekstowa dla użytkownika · seed
- [[abstract class]] (klasa abstrakcyjna, ABC, abstractmethod) - concept - Klasa w Pythonie to tylko namespace.
- [[abstraction]] (abstrakcja) - concept - trzy poziomy abstrakcji:
- [[annotations]] (adnotacje typów, type hints, __annotations__) - concept - __annotations__ -> specjalny atrybut (słownik) Pythona przechowujący _adnotacje typów_ (type hints) dla zmiennych,...
- [[assert]] (asercja) - concept - sprawdzenie, · seed
- [[async]] (asyncio, await, coroutine, korutyna) - concept - przez race condition nie może działać domyślnie. race condition rozumiem jak koparka wywrotka.
- [[attribute lookup vs fallback vs descriptors]] (attribute lookup, __getattr__, __getattribute__) - concept - Python szuka atrybutu wg kolejności:
- [[bool]] (boolean, truthy falsy) - concept - wartość logiczna (int 0,1)
- [[casting]] (rzutowanie, konwersja typów) - concept - jawna konwersja jednego typu danych na inny · seed
- [[class]] (klasa) - concept - class = namespace (schema)
- [[closure]] (domknięcie, closures) - concept - dostęp do zmiennych z poza aktualnie obsługiwanego zasięgu
- [[coercion]] (koercja, niejawna konwersja) - concept - niejawna konwersja jednego typu danych na inny · seed
- [[complex]] (liczby zespolone) - concept - liczba urojona · seed
- [[composition]] (kompozycja, composition over inheritance) - concept - funkcje można komponować ze sobą , wynika to z higher-order functions
- [[container]] - concept - Kontener to uruchomiona instancja obrazu. · seed
- [[container protocol]] (__contains__, __getitem__) - concept - https://docs.python.org/3/library/collections.abc.html#collections-abstract-base-classes
- [[context manager]] (with, __enter__, __exit__, contextlib) - concept - np. open(), służy do wyjątków, błędów i automatyzacji powtarzających się czynności (pliki, locki, połączenia,...
- [[contract]] (design by contract, kontrakt) - concept - zbiór wymagań, które obiekt musi spełniać, aby być akceptowany przez dany interfejs · seed
- [[currying and partial applications]] (currying, partial, functools.partial) - concept - każdą fn wieloparametrową można zamienić na wiele fn jednoparametrowych (unary functions) · seed
- [[custom constructor]] (classmethod, alternatywny konstruktor) - concept - niestandardowy konstruktor klasy
- [[data object descriptor]] (data descriptor, non-data descriptor) - concept - ==“Descriptors are the magic behind properties, methods, and super() in Python.”==
- [[decorator]] (dekorator, dekoratory, functools.wraps) - concept - binduje name do nowego obiektu
- [[decorator class]] (dekorator klasy, class decorator) - concept - Dekorator klas to funkcja, która przyjmuje obiekt klasy i zwraca obiekt klasy (ten sam lub zmodyfikowany)
- [[dependency inversion]] (DIP, odwrócenie zależności) - concept - Moduły wysokiego poziomu nie powinny zależeć od modułów niskiego poziomu · seed
- [[descriptor]] (deskryptor, __get__, __set__) - concept - ==“Descriptors are the magic behind properties, methods, and super() in Python.”== · seed
- [[design pattern]] (wzorzec projektowy, design patterns, wzorce projektowe) - concept - optymalne rozwiązanie często występujących problemów · seed
- [[dict()]] (dict, słownik, dictionary) - concept - 1. Hashmap
- [[dir()]] (dir) - concept - zwraca wszystkie atrybuty i metody, dostępne dla danego obiektu
- [[duck typing]] (kacze typowanie) - concept - paradygmat
- [[dynamic typing]] (typowanie dynamiczne) - concept - typ w momencie, gdy jest potrzebny · seed
- [[easier to ask forgiveness than permission]] (EAFP, LBYL, try except zamiast if) - concept - nie sprawdzamy, czy to jest możliwe tylko po prostu to robimy
- [[encapsulation]] (enkapsulacja, hermetyzacja) - concept - ograniczenie dostępu
- [[enumerate()]] (enumerate) - concept - Build-in
- [[event loop]] (pętla zdarzeń) - concept - Event loop to pętla, która uruchamia zadania asynchroniczne, oddaje sterowanie podczas await i wraca do zadania, gdy...
- [[exceptions]] (wyjątki, try except, raise) - concept - interpreter nie kończy instrukcji → natychmiast szuka handlera.
- [[factory fn]] (factory function, fabryka, factory) - concept - design pattern -> optymalne rozwiązanie do często występujących problemów
- [[first-class functions]] (funkcje pierwszej klasy, first class functions) - concept - fn są najwyższej poziomu abstrakcją (są obiektami) · seed
- [[float]] (zmiennoprzecinkowe, floating point) - concept - double, IEE754 , Bankers Rounting
- [[function python]] (funkcja w Pythonie, def) - concept - zbiór instrukcji zamknięte pod indetyfikatorem
- [[functional programming]] (programowanie funkcyjne, FP) - concept - ==oddzielenie state od funkcji==
- [[generator expression]] (genexp, wyrażenie generatorowe) - concept - (expression for item in iterable if condition)
- [[generators]] (generator, yield, generatory) - concept - iterator
- [[GIL]] (Global Interpreter Lock) - concept - global interpreter lock · seed
- [[globals()]] (globals, locals) - concept - nie reprezentuje, a jest zasięgiem globalnym · seed
- [[hasattr()]] (hasattr, getattr) - concept - hasattr(_object_, _name_, _/_) · seed
- [[hash]] (__hash__, funkcja skrótu) - concept - ciąg znaków. Hashe tworzą coś w rodzaju indeksu jak w książkach, wszystkie elementy są zindeksowane. jak chcemy... · seed
- [[hashable]] (haszowalny) - concept - tzn że da się wyliczyć hash ( cig znaków, który spełnia 2 warunki) · seed
- [[higher-order functions]] (funkcje wyższego rzędu, HOF) - concept - mogą przyjmować deklaracje innej fn jako parametr lub/i ją zwracać · seed
- [[immutability]] (niemutowalność, immutable) - concept - nie modyfikujemy obiektu, tylko tworzymy nowy
- [[inheritence]] (inheritance, dziedziczenie) - concept - robienie lookup do __dict__ klasy bazowej · seed
- [[inspect]] (moduł inspect) - concept - inspect to standardowy moduł Pythona, który pozwala badać obiekty w czasie działania programu (runtime): funkcje,...
- [[instantiating applications]] - concept - Uruchamianie pełnego stosu technologicznego (EC2, EBS, RDS) tradycyjnymi metodami może być czasochłonne ze względu na...
- [[int]] (integer, liczby całkowite) - concept - int to typ liczby całkowitej w Pythonie: reprezentuje wartości bez części ułamkowej i może rosnąć tak długo, jak...
- [[interface segregation principle]] (ISP, segregacja interfejsów) - concept - oddzielenie logiki od szczegółu implementacyjnego
- [[interning]] (string interning, internowanie) - concept - reużywanie obiektu pod inną zmienną
- [[introspection]] (introspekcja) - concept - odczytywanie kodu,
- [[invariant]] (niezmiennik, invariants) - concept - niezmienne · seed
- [[issubclass() vs isinstance()]] (isinstance, issubclass) - concept - __mro__ - zwraca rzeczywiste dziedziczenie
- [[iterable]] (__iter__, obiekt iterowalny) - concept - po czym można iterować
- [[iterator]] (__next__, StopIteration) - concept - obiekt , który iteruje
- [[lambda python]] (lambda, funkcja anonimowa) - concept - brak opisu
- [[lazy evaluation]] (leniwa ewaluacja, leniwe obliczanie) - concept - odwlekanie obliczeń do momentu jak są potrzebne.
- [[liskov substitution]] (LSP, zasada podstawienia Liskov) - concept - Każdą klasę bazową można zastąpić jej podklasą · seed
- [[list()]] (list, lista, list comprehension) - concept - order collection
- [[logging]] (logi, logger, moduł logging) - concept - Pythonowy moduł logging to standardowy, produkcyjny mechanizm obserwowalności aplikacji.
- [[look up]] (lookup, name lookup) - concept - oto pseudo kod jak działa look up w pythonie ( bo oryginał napisany w C)
- [[main]] (__main__, if __name__ == '__main__') - concept - 1. Level main
- [[map(), filter(), reduce()]] (map, filter, reduce, functools.reduce) - concept - functional programming
- [[mapping proxy]] (MappingProxyType) - concept - to specjalny wrapper typu read-only na słownik w Pythonie
- [[materialized object]] (materializacja) - concept - fizyczna lista / tupla / kolekcja wyliczona
- [[memoizing]] (memoization, memoizacja, lru_cache) - concept - zapamiętywanie wyniku funkcji, żeby reużyć, bez ponownego obliczania
- [[metaclass]] (metaklasa) - concept - __prepare__ odpowiada za utworzenie przestrzeni nazw klasy jeszcze _przed_ wykonaniem ciała klasy i umożliwia kontrolę...
- [[metaprogramming]] (metaprogramowanie) - concept - traktowanie programu (kodu) jako danych · seed
- [[method resolution order]] (MRO, __mro__) - concept - algorytm c3 - służy do tworzenia drzewa dziedziczenia · seed
- [[module]] (moduł, import) - concept - Instancja klasy types.ModuleType.
- [[monkey patching]] (monkeypatch) - concept - technika do podmiany kolaboranta, działa w runtime
- [[name mangling]] (__private, podwójne podkreślenie) - concept - Name mangling to mechanizm _kompilacyjny_ (na etapie tworzenia klasy), który zmienia nazwę atrybutów/metod...
- [[namespace]] (przestrzeń nazw, scope, zasięg) - concept - (przestrzeń nazw) jest strukturą (jak słownik), w której python mapuje nazwy (identyfikatory) do obiektów (referencji...
- [[none]] (NoneType, is None) - concept - singeltone w Pythonie – istnieje tylko jeden obiekt None w całym procesie.
- [[NotImplemented]] (NotImplementedError) - concept - class
- [[object]] (obiekt) - concept - funkcjonalności i właściwości · seed
- [[oop]] (programowanie obiektowe, object-oriented programming) - concept - main paradigms in python
- [[open close]] (open-closed principle, OCP, zasada otwarte-zamknięte) - concept - Otwarte na rozszerzanie, zamknięte na modyfikację · seed
- [[package]] (pakiet, __init__.py) - concept - Package to moduł, który może zawierać inne moduły: w praktyce katalog importowalny przez Pythona, używany do grupowania...
- [[paradigms]] (paradygmaty programowania, programming paradigms) - concept - imperative programming
- [[parametry vs argumenty]] (parameters vs arguments, *args, **kwargs, argumenty) - concept - parametry (to, co jest w definicji funkcji) pozycyjne i nazwane (defaultowe)
- [[parser]] - concept - analizowanie i rozbijanie danych na użyteczną strukture ( np. dict)
- [[pattern matching]] (match case, structural pattern matching, dopasowanie wzorców) - concept - wzorzec dopasowania
- [[polymorphism]] (polimorfizm) - concept - różne zachowania w zależności od kontekstu · seed
- [[property]] (@property, getter setter) - concept - metaclass
- [[protocols]] (Protocol, typing.Protocol, structural subtyping, protokoły) - concept - Typing
- [[proxy]] (wzorzec proxy, pełnomocnik) - concept - to pudełko , które może ograniczać dostęp do oryginalnej funkcji obiektu, może modyfikować, może dodawać mu różnych...
- [[pure functions]] (czyste funkcje, pure function, side effects) - concept - są deterministyczne - dla tego samego inputu, dają ten sam output,
- [[python concepts]] (koncepcje Pythona) - concept - Python jest językiem interpretowanym — kod wykonuje interpreter CPython. Istnieje też kompilacja JIT (PyPy). Jak nie...
- [[race condition]] (wyścig, thread safety, Lock) - concept - Wyobraź sobie, że:
- [[range()]] (range) - concept - generator danych
- [[reactive programming]] (programowanie reaktywne) - concept - reagujemy na streaming danych · seed
- [[referential tansparency]] (referential transparency, przezroczystość referencyjna) - concept - wyrażenie można zastąpić jego wartością bez zmiany zachowania programu. · seed
- [[reprezentacja tekstowa obiektu]] (__repr__, repr, str vs repr) - concept - __str__ nie istnieje → Python używa __repr__ jako fallback. Odwrotnie NIE zachodzi.
- [[Rozpakowywanie tupli i słowników]] (unpacking, rozpakowywanie, star expression) - concept - python
- [[self]] - concept - obiekt
- [[Sequence]] (sekwencja, collections.abc.Sequence) - concept - pozwala przetwarzać po indeksie
- [[set()]] (set, zbiór, frozenset) - concept - kolekcja, nieuporządkowana, heterogeniczna -> tylko z hashable, mutowalna, unique
- [[single responsibility]] (SRP, single responsibility principle, zasada jednej odpowiedzialności) - concept - jedna klasa = jedna odpowiedzialność · seed
- [[single tone]] (singleton) - concept - design pattern
- [[Sized]] (__len__, collections.abc.Sized) - concept - zwraca liczbę elementów len(sized)
- [[solid]] (zasady SOLID) - concept - single responsibility · seed
- [[sorted()]] (sorted, sort, sortowanie) - concept - sorted() zwraca nową uporządkowaną listę z items in iterable · seed
- [[special methods]] (dunder methods, magic methods, metody specjalne, metody magiczne) - concept - dunder methods
- [[static method]] (staticmethod, @staticmethod, metoda statyczna) - concept - nie ma świadomości klasowej · seed
- [[str]] (string, napis, f-string) - concept - uporządkowana coll charpoints, składa się z str, or, homo, immutable · seed
- [[strong typing]] (silne typowanie) - concept - typowany jest obiekt · seed
- [[subtel differences]] (subtle differences, subtelne różnice) - concept - NotImplemented vs NotImplementedError · seed
- [[super()]] (super) - concept - proxy do klasy bazowej, przekierowuje do nadklasy · seed
- [[syntatic sugar]] (syntactic sugar, lukier składniowy) - concept - lukier składniowy · seed
- [[tail call optimization]] (TCO, rekurencja ogonowa, tail recursion) - concept - python Nie implementuje TCO tail call optimization
- [[tuple()]] (tuple, krotka, namedtuple) - concept - packing
- [[type inference]] (wnioskowanie typów) - concept - auto wykrywanie typu · seed
- [[type()]] (type) - concept - wbudowana metaclass , której wywołanie z argumentami
- [[typing]] (moduł typing, Generic, TypeVar, Optional) - concept - Adnotacje typów w Pythonie nie zmieniają semantyki runtime, lecz dostarczają kontraktów dla:
- [[variable python]] (zmienna, variable, przypisanie) - concept - [zmienna] = nazwa
- [[vars()]] (vars, __dict__) - concept - słownik ze wszystkimi property (atrybutami) jakie istnieją w obiekcie
- [[virtual inheritance]] - concept - mechanizm, w którym klasa jest uznawana za podklasę interfejsu/klasy bazowej, mimo że nie dziedziczy po niej nominalnie
- [[weak reference]] (weakref, słaba referencja) - concept - nie są mocne
- [[zip()]] (zip) - concept - zip(iterables, strict=False)
- [[live templates]] (PyCharm live templates) - tool - algorytm live template do pycharm · seed
- [[mypy]] (type checker, sprawdzanie typów) - tool - Python pozostaje dynamiczny → mypy to _opcjonalna_ warstwa kontroli.
- [[PIP]] (pip install, requirements.txt) - tool - instalator paczek w python · seed
- [[repl]] (interpreter interaktywny, read-eval-print loop) - tool - read evaluate pring loop · seed
- [[ruff]] (linter, formatter) - tool - https://docs.astral.sh/ruff/
- [[snippets - class positive class planet]] (snippets) - tool - brak opisu
- [[UV]] (astral uv, uv venv) - tool - uv to nowoczesny, ultralekki i szybki menedżer pakietów dla Python, alternatywa dla pip i virtualenv. Wysoka wydajność...
- [[Running scripts]] (uruchamianie skryptów, python -m) - recipe - Uruchomienie skryptu python z instalacją tymczasową zależności przy użyciu UV.

## recepty

- [[raw — schowek do inboxu]] (raw, schowek do inboxu, funkcja raw) - recipe - Funkcja zsh: kopiujesz odpowiedź LLM (Cmd+C), piszesz raw nazwa-pliku [model] → plik ląduje w 1 - Raw Notes/ z datą i...
- [[terminal]] (komendy terminala) - recipe - cat ~/.python_history - historia komend + shell · seed

## sieci

- [[00 — MOC Sieci]] (MOC Sieci) - map - DNS · DHCP · SSL TLS · WebSocket · CORS cross-origin resource sharing
- [[API]] (Application Programming Interface, interfejs API) - concept - application programming interface · seed
- [[CORS cross-origin resource sharing]] (CORS, cross-origin) - concept - CORS is a web browser-based mechanism that allows a web application running at one origin to access resources from a...
- [[DHCP]] (Dynamic Host Configuration Protocol) - concept - protokół automatycznej konfiguracji ustawień sieci przydzielający hostom adresy IP, maski podsieci oraz adresy bram · seed
- [[DNS]] (Domain Name System, rekordy DNS) - concept - Domain Name System · seed
- [[host]] (hostname) - concept - urządzenie z przypisanym adresem IP, którego zadaniem jest odbieranie i wysyłanie danych od lub do innych urządzeń · seed
- [[indepotensy]] (idempotency, idempotencja, idempotent, idempotentność) - concept - Idempotentna operacja to taka, którą można wykonać wielokrotnie, a wynik po pierwszym wykonaniu już się nie zmienia.
- [[IP adres]] (adres IP, IP address, IPv4, IPv6) - concept - Adres IP = adres interfejsu sieciowego, nie urządzenia
- [[IP multicast]] (multicast) - concept - _IP multicast_ to metoda przesyłania pakietów IP do wielu odbiorców jednocześnie. · seed
- [[Kernel]] (jądro systemu) - concept - brak opisu · seed
- [[Klient]] (client) - concept - komputer (oprogramowanie) korzystającty z usług udostępnionych przez serwer · seed
- [[list of ports]] (porty, well-known ports, port 22, port 443) - concept - Important ports:
- [[network protocol]] (protokół sieciowy, TCP, UDP, HTTP) - concept - sposób komunikacji i wymiany danych określający reguły i zasady tej komunikacji
- [[port]] (port sieciowy) - concept - Port to abstrakcyjny identyfikator na poziomie warstwy transportowej (TCP/UDP), reprezentujący logiczny kanał... · seed
- [[RESTful API]] (REST, REST API) - concept - brak opisu · seed
- [[Serwer]] (server) - concept - komputer oferujący usługi takie jak strony WWW, poczta elektroniczna czy wymiana plików innym komputerom · seed
- [[ssh]] (Secure Shell) - concept - SSH to zaszyfrowany transport TCP z wbudowaną możliwością uruchamiania zdalnych procesów
- [[ssh keys]] (klucze ssh, ssh-keygen, klucz publiczny) - concept - man ssh-keygen
- [[ssh tunnel]] (tunel ssh, port forwarding, ssh -L) - concept - tunel SSH przekierowuje lokalny port → zdalny port
- [[SSL TLS]] (TLS, SSL, HTTPS, certyfikat TLS) - concept - SSL (Secure Sockets Layer) oraz jego nowsza wersja TLS (Transport Layer Security) to protokoły kryptograficzne służące...
- [[virtual machine]] (VM, maszyna wirtualna, hypervisor) - concept - virtual machine (VM) is an emulation of a computer system. It uses software (called hypervisor) instead of a physical...
- [[WebSocket]] (WebSockets) - concept - persistent connection + full-duplex + real-time communication. · seed
- [[ssh commands]] (komendy ssh, scp) - recipe - brak opisu
- [[ssh config]] (~/.ssh/config) - recipe - ~/.ssh/config

## testy

- [[00 — MOC Testy]] (MOC Testy) - map - TDD · BDD
- [[acceptance tests]] (testy akceptacyjne) - concept - wysokopoziomowe, które sprawdzają, czy cały system spełnia wymagania biznesowe i jest gotowy do odbioru przez... · seed
- [[api tests]] (testy API) - concept - programista · seed
- [[assertion library]] (asercje) - concept - biblioteka z metodami pozwala sprawdzać warunki · seed
- [[BDD]] (Behavior-Driven Development, Gherkin) - concept - behaviour-driven development · seed
- [[end2end tests]] (e2e, end-to-end tests, testy end-to-end) - concept - QA · seed
- [[fixture]] (fixtures, pytest fixture) - concept - do wyciągania Arrange · seed
- [[functional tests]] (testy funkcjonalne) - concept - QA · seed
- [[integration tests]] (testy integracyjne) - concept - brak opisu · seed
- [[mock]] (mocking, unittest.mock, MagicMock, patch) - concept - tworzenie wirtualnych elementów
- [[performance tests]] (testy wydajnościowe, load tests) - concept - DevOPs · seed
- [[security tests]] (testy bezpieczeństwa) - concept - DevSecOps · seed
- [[smoke tests]] (testy dymne) - concept - kluczowe testy do działania aplikacji · seed
- [[TDD]] (Test-Driven Development, red green refactor) - concept - Polega na wymuszeniu u programisty postępowania wg kroków:
- [[test case]] (przypadek testowy) - concept - sprawdzenie konkretnego przypadku · seed
- [[test double]] (stub, fake, spy, dubler testowy) - concept - collaborator doubles- „bierni pomocnicy”
- [[test plan]] (plan testów) - concept - strategia testowania · seed
- [[test runner]] - concept - coś co odpala testy · seed
- [[test suite]] (zestaw testów) - concept - zestaw logiczny · seed
- [[tests]] (testy, piramida testów, testing) - concept - unit tests - P - tanie i szybkie,
- [[unit tests]] (testy jednostkowe, unit test) - concept - odizolowane środowisko · seed
- [[pytest]] (py.test) - tool - test runner do testów automatycznych w Pythonie. Upraszcza pisanie testów (brak klas testowych), oferuje czytelne...

## Czeka na ingest

- [[2026-03-08 BigData]] (`2 - Source Materials/PW Big Data`)
- [[2026-03-14 BigData Programowanie zorientowane na dane]] (`2 - Source Materials/PW Big Data`)
- [[2026-04-19 big data]] (`2 - Source Materials/PW Big Data`)
- [[2026-06-13 hadoop 2]] (`2 - Source Materials/PW Big Data`)
- [[2026-06-14 spark3]] (`2 - Source Materials/PW Big Data`)
- [[2026-06-26 chmury obliczeniowe]] (`2 - Source Materials/PW Big Data`)
- [[commands_python_installation_guide]] (`1 - Raw Notes`)
- [[new note]] (`1 - Raw Notes`)
- [[python]] (`1 - Raw Notes`)
