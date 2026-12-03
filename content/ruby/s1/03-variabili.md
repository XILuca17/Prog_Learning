---
title: "Variabili"
type: code
xp: 25
---

# Spiegazione
Una variabile si crea assegnandole un valore. I nomi sono in minuscolo con il trattino basso (`punti_totali`):

```ruby
vite = 3
vite -= 1      # 2
vite += 5      # 7
```

# Esempio
```ruby
oro = 50
oro += 10
puts oro
```

# Esercizio
Crea `monete = 20`, poi **aggiungi 15** e infine **raddoppia**, aggiornando sempre la stessa variabile.

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("monete finali", monete, 70)
```

# Suggerimenti
1. `monete += 15` e poi `monete *= 2`.
2. Alla fine vale 70.

# Soluzione
```ruby
monete = 20
monete += 15
monete *= 2
```
