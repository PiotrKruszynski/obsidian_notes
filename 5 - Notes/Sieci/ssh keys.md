---
type: concept
aliases: ["klucze ssh", "ssh-keygen", "klucz publiczny"]
domain: sieci
status: ok
title: "ssh keys"
tags: ["linux", "ssh"]
created: 2026-06-09
---

`man ssh-keygen` 
## generowanie
`ssh-keygen -t ed25519  `
`ssh-keygen -t ed25519 -f mykey -C "aws"  `

## public key z private key + wskazanie pliku
`ssh-keygen -y -f key.pem  `

## zmiana uprawnień do pliku klucza
`chmod 400 key.pem`
