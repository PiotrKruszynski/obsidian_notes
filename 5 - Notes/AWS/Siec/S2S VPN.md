---
type: tool
aliases: ["Site-to-Site VPN", "AWS Site-to-Site VPN"]
domain: aws
status: ok
title: "S2S VPN"
tags: ["aws"]
created: 2026-06-09
---

>[!tip]
>definition

potrzebuje 

_Virtual Private Gateway VGW
- VPN concentrator on AWS side

_Customer Gateway (CGW)
- po stronie podłączanej sieci

>[! Important]
>What IP address to use?
>jak serwer podłączany do AWS publiczny to Public IP
>jak prywatny to przez NAT i jego public IP
>koniecznie pamiętaj o enable _Route Propagation_ dla Virtual Private Gateway in the _route table_ that is associated with subnets
