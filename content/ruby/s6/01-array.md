---
title: "Creare un array"
type: code
xp: 25
---

# Spiegazione
```ruby
zaino = ["spada", "pozione", "mappa"]
zaino[0]        # "spada"
zaino.last      # "mappa"
zaino.size      # 3
%w[a b c]       # scorciatoia per ["a", "b", "c"]
```

# Esempio
```ruby
n = [4, 8, 15]
puts n[1], n.size, n.first
```

# Esercizio
Crea l'array `pianeti` con `"Mercurio"`, `"Venere"`, `"Terra"` e la variabile `ultimo` con l'ultimo elemento (usa un metodo o un indice, non il nome).

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("pianeti", pianeti, ["Mercurio", "Venere", "Terra"])
eq("ultimo", ultimo, "Terra")
```

# Suggerimenti
1. Gli elementi tra `[ ]`.
2. `pianeti.last` oppure `pianeti[-1]`.

# Soluzione
```ruby
pianeti = ["Mercurio", "Venere", "Terra"]
ultimo = pianeti.last
```
