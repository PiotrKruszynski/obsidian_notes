---
type: concept
aliases: ["EFS mount target"]
domain: aws
status: ok
title: "mount target"
tags: ["aws"]
created: 2026-06-09
---

>[! Important]
>> **wejście do [[Amazon EFS - elastic file system]] w danej AZ**
>EFS to usługa magazynowania, aby się podłączyć potrzebujesz Mount Target = most między EC2 a EFS


# Cechy
- jedne na subnet
- ENI pod spodem: Mount Target wykorzystuje ENI do komunikacji
- IP w sieci: ma przypisany prywatny IP w danej subnet
- Security group: można ustawić zasady dostępu

Bez Mount Targetu w danej AZ ❌ **nie da się zamontować EFS**
