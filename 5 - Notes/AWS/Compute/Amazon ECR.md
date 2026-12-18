---
type: tool
aliases: ["ECR", "Elastic Container Registry"]
domain: aws
status: ok
title: "Amazon ECR"
tags: ["aws"]
created: 2026-06-09
---

>[!tip]
>Prywatne repozytorium obrazów Docker na AWS.

![[Pasted image 20260224091049.png]]



```
docker build -t my-app .
docker tag my-app 123456.dkr.ecr.eu-west-1.amazonaws.com/my-app:latest
docker push 123456.dkr.ecr.eu-west-1.amazonaws.com/my-app:latest
```

- skanowanie obrazów pod kątem podatności (CVE)
- replikacja między regionami
- integracja z ECS, EKS, Lambda
