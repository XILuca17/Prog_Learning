---
title: "Selezionare: select e reject"
type: code
xp: 25
---

# Spiegazione
- `select` tiene gli elementi per cui il blocco è vero
- `reject` li scarta
- `find` restituisce il primo che va bene

```ruby
[1, 2, 3, 4].select(&:even?)        # [2, 4]
[3, 8, 12].find { |n| n > 5 }       # 8
```

# Esempio
```ruby
p [4, 7, 9].select { |v| v >= 6 }
```

# Esercizio
Definisci `sopra_media(numeri)`: i numeri maggiori della media (`sum` somma un array).

# Codice
```ruby
def sopra_media(numeri)
  # scrivi qui
end
```

# Test
```ruby
eq("sopra", sopra_media([1, 5, 9, 3]), [5, 9])
```

# Suggerimenti
1. La media con la virgola: `numeri.sum / numeri.size.to_f`.
2. Poi `select`.

# Soluzione
```ruby
def sopra_media(numeri)
  media = numeri.sum / numeri.size.to_f
  numeri.select { |n| n > media }
end
```
