---
title: "Testo e numeri"
type: code
xp: 25
---

# Spiegazione
I numeri si scrivono senza virgolette e si possono calcolare. Per unire testo e numeri si usa `to_s` (che trasforma in testo) oppure l'interpolazione (prossimi livelli):

```ruby
puts 7 + 3            # 10
puts "Punti: " + 42.to_s
```

# Esempio
```ruby
puts "Oro: " + (25 * 2).to_s
```

# Esercizio
Stampa `Risultato: 96` unendo il testo con il **calcolo** di `12 * 8` (usa `to_s`).

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
check("stampa Risultato: 96", OUTPUT.strip == "Risultato: 96", "atteso: Risultato: 96")
```

# Suggerimenti
1. `"Risultato: " + (12 * 8).to_s`
2. Senza `to_s` Ruby non unisce testo e numeri.

# Soluzione
```ruby
puts "Risultato: " + (12 * 8).to_s
```
