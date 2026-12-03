---
title: "Trasformare: map"
type: code
xp: 25
---

# Spiegazione
`map` crea un nuovo array applicando il blocco a ogni elemento:

```ruby
[1, 2, 3].map { |n| n * 10 }    # [10, 20, 30]
%w[a b].map(&:upcase)           # ["A", "B"]  (scorciatoia)
```

# Esempio
```ruby
p [10, 20].map { |x| x * 2 }
```

# Esercizio
Definisci `lunghezze(parole)` con `map`.

# Codice
```ruby
def lunghezze(parole)
  # scrivi qui
end
```

# Test
```ruby
eq("lunghezze", lunghezze(%w[re drago elfo]), [2, 5, 4])
```

# Suggerimenti
1. `parole.map { |p| p.length }`
2. Oppure `parole.map(&:length)`.

# Soluzione
```ruby
def lunghezze(parole)
  parole.map { |p| p.length }
end
```
