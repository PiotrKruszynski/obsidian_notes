---
type: concept
aliases: ["schema-on-read", "schema-on-write", "schema on read", "schemat przy odczycie", "schemat przy zapisie"]
domain: data-engineering
tags: ["pw-bigdata", "rozmowa-de"]
status: seed
sources: ["sesja LLM, Claude Fable 5.2"]
moje_slowami: false
updated: 2026-12-18
---
# Schema-on-write vs Schema-on-read

> [!summary] W jednym zdaniu
> Schema-on-write wymusza schemat przy zapisie (baza relacyjna, hurtownia), a schema-on-read zapisuje dane tak, jak przyszły, i nakłada schemat dopiero przy odczycie (data lake).

## Moimi słowami
<!-- pisze tylko Piotr; agent tej sekcji nie wypełnia ani nie poprawia -->

## Powiązane
- [[Data Lake]] - schema-on-read
- [[Data warehouse]] - schema-on-write
- [[AWS Glue]] - crawler odczytuje schemat z plików w S3
- [[ETL]] - w ELT schemat często powstaje dopiero przy transformacji

## Do uzupełnienia przy ingest
- pojęcie pada w notatkach [[Big Data]], [[Data Lake]] i [[AWS Glue]]; nie ma go jeszcze w żadnym streszczeniu źródła
