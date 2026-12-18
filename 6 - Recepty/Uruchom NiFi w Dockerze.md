---
type: recipe
aliases: ["nifi docker", "nifi docker-compose", "nifi python processor"]
domain: recepty
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW Pozyskiwanie danych i przetwarzanie strumieniowe]]"]
updated: 2026-12-18
narzedzie: Apache NiFi
przetestowane: 
---
# Uruchom NiFi w Dockerze

## Cel
Lokalne NiFi 2.x w kontenerze z własnym procesorem w Pythonie.

## Kroki / komendy
```yaml
services:
  nifi:
    image: apache/nifi:2.0.0
    container_name: nifi
    ports: ["8443:8443"]
    environment:
      SINGLE_USER_CREDENTIALS_USERNAME: admin
      SINGLE_USER_CREDENTIALS_PASSWORD: adminadmin123   # minimum 12 znaków
    volumes:
      - ./python-extensions:/opt/nifi/nifi-current/python_extensions
```
```shell
docker compose up -d
# interfejs: https://localhost:8443/nifi
```
Pierwszy flow: `GetFile` (katalog wejściowy, co 10 s) połączony relacją success z `PutFile`.

## Typowe błędy
- Katalog rozszerzeń w kontenerze musi nazywać się `python_extensions` (podkreślnik), a plik `.py` leżeć bezpośrednio w nim. Inaczej procesor po cichu nie pojawia się na liście.
- Żółty trójkąt na procesorze oznacza błędną konfigurację, zwykle niepodłączoną relację.
- NiFi i API, z którego pobiera dane, muszą być w tej samej sieci Dockera.

Pojęcia: [[Apache NiFi]].
