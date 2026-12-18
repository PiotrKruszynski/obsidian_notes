---
type: concept
aliases: ["macro precedence", "nawiasy w makrach"]
domain: c
status: ok
tags: [c, koncepcja, preprocesor, pułapka]
powiązane: ["[[Makro]]", "[[Preprocesor to silnik wklejania tekstu]]"]
---

# Pułapka precedencji w makrach

- `#define SQUARE(x) x * x` + `SQUARE(2 + 3)` → dosłowne podstawienie: `2 + 3 * 2 + 3` = **11**, nie 25
- zero błędów i ostrzeżeń — po prostu zła liczba; kod wygląda poprawnie
- lekarstwo: `#define SQUARE(x) ((x) * (x))`
- nawias **wewnętrzny** `(x)` chroni przed precedencją wewnątrz argumentu; **zewnętrzny** — na zewnątrz (`SQUARE(3) + 1`)

> [!tip] Reguła: w makrze z argumentem owijaj w nawiasy każde wystąpienie argumentu i całe wyrażenie. Zawsze.

## Połączenia

- [[Makro]] — pojęcie nadrzędne
