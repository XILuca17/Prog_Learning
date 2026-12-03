---
title: "Definire un metodo"
type: code
xp: 25
---

# Spiegazione
Un metodo si definisce con `def` e finisce con `end`. Restituisce l'**ultimo valore** calcolato (o quello di `return`):

```ruby
def doppio(n)
  n * 2
end
puts doppio(5)   # 10
```

# Esempio
```ruby
def area(b, h)
  b * h
end
puts area(3, 4)
```

# Esercizio
Definisci `media(a, b)` che restituisce la media (con la virgola: usa `/ 2.0`).

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("4 e 6", media(4, 6), 5)
eq("1 e 2", media(1, 2), 1.5)
```

# Suggerimenti
1. Dividi per `2.0`, non per `2`.
2. `(a + b) / 2.0`

# Soluzione
```ruby
def media(a, b)
  (a + b) / 2.0
end
```
