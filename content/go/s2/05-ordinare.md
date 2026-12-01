---
title: Ordinare con sort
type: order
xp: 30
---

# Spiegazione
Il pacchetto `sort` ordina le slice:

```go
sort.Ints(numeri)
sort.Strings(nomi)
sort.Slice(persone, func(i, j int) bool {
	return persone[i].Eta < persone[j].Eta     // "i viene prima di j?"
})
```

`sort.Slice` riceve una funzione **less** che dice se l'elemento `i` deve stare prima dell'elemento `j`. Per più criteri si confronta prima il principale e, a parità, il secondario. `sort.SliceStable` mantiene l'ordine originale degli elementi uguali.

Ricorda: le slice sono "finestre" su un array; `sort` modifica la slice che riceve.

# Esempio
```go
parole := []string{"kiwi", "fico", "banana"}
sort.Slice(parole, func(i, j int) bool { return len(parole[i]) < len(parole[j]) })
```

# Esercizio
Riordina le righe di `Classifica(punti map[string]int) []string`: restituisce i nomi dai punti più alti, a parità in ordine alfabetico.

# Codice
```go
package main

import "sort"

func Classifica(punti map[string]int) []string {
	nomi := make([]string, 0, len(punti))
	for nome := range punti {
		nomi = append(nomi, nome)
	}
	sort.Slice(nomi, func(i, j int) bool {
		if punti[nomi[i]] != punti[nomi[j]] {
			return punti[nomi[i]] > punti[nomi[j]]
		}
		return nomi[i] < nomi[j]
	})
	return nomi
}
```

# Test
```go
eq("classifica", Classifica(map[string]int{"Bob": 70, "Ada": 90, "Cid": 90}), []string{"Ada", "Cid", "Bob"})
eq("vuota", len(Classifica(map[string]int{})), 0)
```

# Suggerimenti
1. Prima si crea la slice dei nomi e la si riempie con un ciclo sulla mappa (in Go l'ordine delle mappe è casuale!).
2. Poi `sort.Slice` con la funzione di confronto: prima i punti, poi il nome.
3. Infine si restituisce la slice.

# Soluzione
```go
package main

import "sort"

func Classifica(punti map[string]int) []string {
	nomi := make([]string, 0, len(punti))
	for nome := range punti {
		nomi = append(nomi, nome)
	}
	sort.Slice(nomi, func(i, j int) bool {
		if punti[nomi[i]] != punti[nomi[j]] {
			return punti[nomi[i]] > punti[nomi[j]]
		}
		return nomi[i] < nomi[j]
	})
	return nomi
}
```
