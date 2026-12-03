---
title: "Boss: il negozio di pozioni"
type: boss
xp: 120
---

# Spiegazione
Il primo boss controlla i conti.

# Esempio
```ruby
# scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```ruby
# scrivi qui
```

# Fase 1
Crea `prezzo = 12` e `quantita = 5`, poi `totale` con il loro prodotto.

# Test 1
```ruby
eq("totale", totale, 60)
```

# Suggerimenti 1
1. `totale = prezzo * quantita`
2. Definisci prima le variabili.

# Fase 2
Il cliente paga `pagato = 100`. Calcola `resto`, le monete da 20 (`monete20`) e l'`avanzo`.

# Test 2
```ruby
eq("resto", resto, 40)
eq("monete da 20", monete20, 2)
eq("avanzo", avanzo, 0)
```

# Suggerimenti 2
1. `resto / 20` è già intera.
2. `resto % 20`

# Fase 3
Stampa `5 pozioni x 12 = 60, resto 40` con l'interpolazione.

# Test 3
```ruby
check("scontrino", OUTPUT.include?("5 pozioni x 12 = 60, resto 40"), "atteso: 5 pozioni x 12 = 60, resto 40")
```

# Suggerimenti 3
1. `puts "#{quantita} pozioni x #{prezzo} = #{totale}, resto #{resto}"`
2. Controlla spazi e virgola.

# Suggerimenti
1. `totale = prezzo * quantita`
2. Definisci prima le variabili.

# Soluzione
```ruby
prezzo = 12
quantita = 5
totale = prezzo * quantita
pagato = 100
resto = pagato - totale
monete20 = resto / 20
avanzo = resto % 20
puts "#{quantita} pozioni x #{prezzo} = #{totale}, resto #{resto}"
```
