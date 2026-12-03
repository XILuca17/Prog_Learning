---
title: "Saltare e scendere"
type: code
xp: 25
---

# Spiegazione
- `1.step(10, 3)` → 1, 4, 7, 10
- `10.downto(1)` → da 10 a 1
- `(0..10).step(2)` → 0, 2, 4, …

# Esempio
```ruby
10.downto(8) { |n| puts n }
```

# Esercizio
Stampa il conto alla rovescia `10 8 6 4 2`, un numero per riga.

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("10 8 6 4 2", OUTPUT.split, %w[10 8 6 4 2])
```

# Suggerimenti
1. `10.step(2, -2)` scende di 2 fino a 2.
2. Oppure `10.downto(1)` con un `if n.even?`.

# Soluzione
```ruby
10.step(2, -2) { |n| puts n }
```
