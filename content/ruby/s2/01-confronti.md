---
title: "Vero o falso"
type: code
xp: 25
---

# Spiegazione
I confronti danno `true` o `false`: `==`, `!=`, `<`, `>`, `<=`, `>=`.

```ruby
puts 5 > 3       # true
puts 2 == 3      # false
```

# Esempio
```ruby
p 5 > 3
p "a" == "a"
```

# Esercizio
Con `vite = 0`, crea `sconfitto` che vale `true` se le vite sono 0 (usa un confronto).

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("sconfitto", sconfitto, true)
```

# Suggerimenti
1. Il confronto è `==`.
2. `sconfitto = vite == 0`

# Soluzione
```ruby
vite = 0
sconfitto = vite == 0
```
