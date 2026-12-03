---
title: "Somme, massimi e conteggi"
type: code
xp: 25
---

# Spiegazione
```ruby
[1, 2, 3].sum              # 6
[3, 9, 1].max              # 9
[1, 2, 3].count(&:odd?)    # 2
[1, 1, 2].uniq             # [1, 2]
[[1, 2], [3]].flatten      # [1, 2, 3]
```

# Esempio
```ruby
v = [7, 9, 6]
puts v.sum, v.max, v.count { |x| x > 6 }
```

# Esercizio
Definisci `media_senza_estremi(voti)`: la media dopo aver tolto un minimo e un massimo (almeno 3 voti).

# Codice
```ruby
def media_senza_estremi(voti)
  # scrivi qui
end
```

# Test
```ruby
eq("4 voti", media_senza_estremi([5, 8, 7, 10]), 7.5)
eq("3 voti", media_senza_estremi([1, 6, 9]), 6)
```

# Suggerimenti
1. `voti.sum - voti.min - voti.max`
2. Dividi per `(voti.size - 2).to_f`.

# Soluzione
```ruby
def media_senza_estremi(voti)
  (voti.sum - voti.min - voti.max) / (voti.size - 2).to_f
end
```
