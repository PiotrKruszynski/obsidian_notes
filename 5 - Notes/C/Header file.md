---
type: concept
aliases: ["plik nagłówkowy", "nagłówek", ".h"]
domain: c
status: ok
tags: [c, koncepcja, preprocesor]
powiązane: ["[[Deklaracja kontra definicja]]", "[[Include guard]]", "[[Preprocesor to silnik wklejania tekstu]]"]
---

# Header file

- plik `.h` = **deklaracje** pisane raz, wklejane przez `#include` do każdego `.c`, który ich potrzebuje
- header **nie jest osobno kompilowany** — nie istnieje `header.o`; preprocesor kopiuje jego treść do `.c` (sprawdź: `cc -E`)
- do headera wkładasz: prototypy, `typedef`, makra, definicje struktur
- **nie** wkładasz ciał funkcji — header wklejony do dwóch `.c` dałby dwie definicje → błąd linkera

## Połączenia

- [[Deklaracja kontra definicja]] — co header zawiera
- [[Include guard]] — obowiązkowe zabezpieczenie headera
- [[Preprocesor to silnik wklejania tekstu]] — mechanizm `#include`
