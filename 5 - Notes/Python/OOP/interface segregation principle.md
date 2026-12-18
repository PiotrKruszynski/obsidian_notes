---
type: concept
aliases: ["ISP", "segregacja interfejsów"]
domain: python
status: ok
title: "interface segregation principle"
tags: ["python"]
created: 2026-06-09
---

oddzielenie logiki od szczegółu implementacyjnego
wymuszenie implementacji na dziecku

	tworzymy klase (dowolna, abstrakcyjna, interfejs)
	definiuje wszystko co ma byc w tej klasie # tu jest logika
	
	klasy bazowe mają spełnić interfejs
	
powinna wymuszać spełnianie interfejsów
	w moim świecie definiuje, że samochód ma cztery koła i silnik. Teraz jeżeli ktoś chce zbudować samochód musi przestrzegać moich zasad
		To klasa powinna decydować
