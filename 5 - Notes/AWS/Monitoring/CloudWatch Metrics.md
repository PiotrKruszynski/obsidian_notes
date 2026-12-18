---
type: tool
aliases: ["metryki CloudWatch"]
domain: aws
status: ok
title: "CloudWatch Metrics"
tags: ["aws"]
created: 2026-06-09
---

>[! ]
>metrics for every services in AWS

**Metric** - variable to monitor (CPUUtilization.., bucket size)
- belong to namespaces
- have _dimension_, up to 30 per metric
- have timestamps
- can create CloudWatch dashboards of metric
- can create CloudWarch Custom Metrics (for RAM exaple)

**CloudWatch Metric Streams**
- dodajesz [[Amazon Data Firehose]] i do S3 -> Athena / Redfhift / OpenSearch
