---
title: Metodi e ricevitori puntatore
type: predict
xp: 30
---

# Spiegazione
Un metodo può avere un ricevitore **valore** o **puntatore**:

```go
type Contatore struct{ n int }

func (c Contatore) Valore() int { return c.n }   // riceve una COPIA
func (c *Contatore) Incrementa() { c.n++ }      // riceve l'indirizzo: modifica l'originale
```

- con il ricevitore valore, le modifiche restano sulla copia e si perdono
- con il ricevitore puntatore, si modifica l'oggetto originale (e si evitano copie di struct grandi)
- Go converte automaticamente: `c.Incrementa()` funziona anche se `c` non è un puntatore, purché sia una variabile

Lo stesso vale per gli argomenti delle funzioni: in Go **tutto** è passato per copia, ma copiare un puntatore (o una slice, o una mappa) permette di modificare i dati condivisi.

# Esempio
```go
c := Contatore{}
c.Incrementa()
c.Incrementa()
fmt.Println(c.Valore())   // 2
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```go
package main

import "fmt"

type Eroe struct {
	Nome string
	Vita int
}

func (e Eroe) Cura() {
	e.Vita += 50
}

func (e *Eroe) Colpisci(d int) {
	e.Vita -= d
}

func Rinomina(e Eroe, nome string) {
	e.Nome = nome
}

func RinominaPtr(e *Eroe, nome string) {
	e.Nome = nome
}

func main() {
	a := Eroe{"Ada", 100}
	a.Cura()
	a.Colpisci(30)
	fmt.Println(a.Nome, a.Vita)
	Rinomina(a, "Bob")
	fmt.Println(a.Nome)
	RinominaPtr(&a, "Cid")
	fmt.Println(a.Nome)
	squadra := []Eroe{{"X", 1}, {"Y", 2}}
	for _, e := range squadra {
		e.Vita = 99
	}
	for i := range squadra {
		squadra[i].Vita += 10
	}
	fmt.Println(squadra[0].Vita, squadra[1].Vita)
}
```

# Suggerimenti
1. `Cura` ha un ricevitore valore: cura una copia, l'originale non cambia.
2. `Rinomina` riceve una copia dell'eroe; `RinominaPtr` riceve il puntatore.
3. Nel primo ciclo `e` è una copia di ogni elemento; nel secondo si modifica la slice attraverso l'indice.

# Soluzione
```
Ada 70
Ada
Cid
11 12
```
