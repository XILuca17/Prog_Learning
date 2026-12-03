---
title: "Boss: il negozio di pozioni"
type: boss
xp: 120
---

# Spiegazione
Il primo boss controlla i conti della bottega. Scrivi tutto nello stesso editor, una fase dopo l'altra.

# Esempio
```python
# scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```python
# scrivi qui
```

# Fase 1
Crea le variabili `prezzo = 12` e `quantita = 5`, poi la variabile `totale` con il loro prodotto.

# Test 1
```python
eq("totale", totale, 60)
```

# Suggerimenti 1
1. `totale = prezzo * quantita`
2. Le variabili si definiscono prima di usarle.

# Fase 2
Il cliente paga con `pagato = 100`. Calcola il `resto`; poi quante monete da 20 (`monete20`, divisione intera) e quanto avanza (`avanzo`, resto).

# Test 2
```python
eq("resto", resto, 40)
eq("monete da 20", monete20, 2)
eq("avanzo", avanzo, 0)
```

# Suggerimenti 2
1. `resto = pagato - totale`
2. `monete20 = resto // 20` e `avanzo = resto % 20`

# Fase 3
Stampa lo scontrino esattamente così: `5 pozioni x 12 = 60, resto 40`, usando una f-string.

# Test 3
```python
check("scontrino", "5 pozioni x 12 = 60, resto 40" in OUTPUT, "atteso: 5 pozioni x 12 = 60, resto 40")
```

# Suggerimenti 3
1. `print(f"{quantita} pozioni x {prezzo} = {totale}, resto {resto}")`
2. Controlla spazi e virgola.

# Suggerimenti
1. `totale = prezzo * quantita`
2. Le variabili si definiscono prima di usarle.

# Soluzione
```python
prezzo = 12
quantita = 5
totale = prezzo * quantita
pagato = 100
resto = pagato - totale
monete20 = resto // 20
avanzo = resto % 20
print(f"{quantita} pozioni x {prezzo} = {totale}, resto {resto}")
```
