---
type: recipe
aliases: ["docker run", "docker ps", "docker exec", "Dockerfile przykład", "docker compose up"]
domain: recepty
tags: ["pw-bigdata"]
status: ok
sources: ["[[PW Pozyskiwanie danych i przetwarzanie strumieniowe]]"]
updated: 2026-12-18
narzedzie: Docker
przetestowane: 
---
# Podstawowe komendy Dockera

## Cel
Uruchomić kontener, zajrzeć do środka, zbudować własny obraz i postawić kilka serwisów jednym plikiem.

## Kroki / komendy
```shell
docker pull postgres:16
docker images
docker run -d -p 8080:80 --name moj-nginx nginx   # -d w tle, -p HOST:KONTENER
docker run -d --name db -e POSTGRES_PASSWORD=haslo -v pgdata:/var/lib/postgresql/data postgres:16
docker ps            # działające;  docker ps -a  wszystkie
docker logs -f moj-nginx
docker exec -it moj-nginx bash
docker stop moj-nginx && docker rm moj-nginx
docker rmi nginx     # usuwa OBRAZ; docker rm usuwa KONTENER
```
Dockerfile:
```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt   # zależności przed kodem, dla cache warstw
COPY generator.py .
ENV PYTHONUNBUFFERED=1                               # bez tego print() buforuje i nie ma logów
CMD ["python", "generator.py"]
```
```shell
docker build -t weather-generator .
docker compose up -d --build
docker compose logs -f
docker compose down        # z flagą -v usuwa też wolumeny, czyli dane
```

## Typowe błędy
- Kontener bez wolumenu traci dane po `docker rm`.
- W sieci Compose serwisy widzą się po nazwie serwisu (`http://weather-api:8000`), nie po `localhost`.

Pojęcia: [[docker]], [[docker compose]]. Ścieżka wolumenu Postgresa: sesja LLM, reszta ze slajdów.
