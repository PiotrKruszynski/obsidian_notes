---
type: tool
aliases: ["TGW", "AWS Transit Gateway"]
domain: aws
status: ok
title: "Transit Gateway"
tags: ["aws"]
created: 2026-06-09
---

![[Pasted image 20260320213511.png|100]]

zamiast wielu połączeń typu VPC peering

peering -> bezpośrednie połączenie między dwoma sieciami które wymieniają ze sobą ruch, prywatnie bez pośredników


centralny skalowalny model komunikacji, umożliwia pośredniczenie w ruchu między setkami VPC
jak szprychy w rowerze

# ECMP

equal cost multi path routing
to routing strategy to allow forward a packet over multiple best path

![[Pasted image 20260320213449.png]]
