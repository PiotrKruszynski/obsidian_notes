---
type: concept
aliases: ["Test-Driven Development", "red green refactor"]
domain: testy
status: ok
title: "TDD"
tags: ["methodology", "pytest", "refactoring", "testing"]
created: 2026-06-09
---

Polega na wymuszeniu u programisty postępowania wg kroków:
Zaplanowanie rozwiązania -> Minimalna implementacja - znalezienie rozwiązania -> Refactor - poprawienie żeby było lepiej

testy składają się z 
asserty / 
asserty zbieramy w test case ( jedna logiczna sytuacja testowa)
test case zbieramy w **test suite** (zestaw testów) - w [[pytest]] używa się funkcji

🔴 napisz test (pytest)
🟢 zaimplementuj minimum
🔵 refactor

![[Pasted image 20260330155220.png]]
