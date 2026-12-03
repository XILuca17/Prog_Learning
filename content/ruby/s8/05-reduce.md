---
title: "Riassumere: reduce"
type: code
xp: 25
---

# Spiegazione
`reduce` (o `inject`) combina tutti gli elementi in un valore, con un accumulatore:

```ruby
[1, 2, 3].reduce(0) { |somma, n| somma + n }   # 6
[2, 3, 4].reduce(:*)                           # 24
```

# Esempio
```ruby
puts (1..5).reduce(:*)
```

# Esercizio
Definisci `fattoriale(n)` con `reduce` (il fattoriale di 0 è 1).

# Codice
```ruby
def fattoriale(n)
  # scrivi qui
end
```

# Test
```ruby
eq("5!", fattoriale(5), 120)
eq("0!", fattoriale(0), 1)
```

# Suggerimenti
1. `(1..n).reduce(1, :*)`
2. Il valore iniziale 1 gestisce anche n = 0.

# Soluzione
```ruby
def fattoriale(n)
  (1..n).reduce(1, :*)
end
```
