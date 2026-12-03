---
title: "Ordinare: sort e sort_by"
type: code
xp: 25
---

# Spiegazione
- `sort` ordina (crescente)
- `sort_by { |x| criterio }` ordina secondo un criterio
- `reverse` rovescia; `max_by`, `min_by` trovano il massimo/minimo secondo un criterio

```ruby
%w[kiwi banana fico].sort_by(&:length)   # ["fico", "kiwi", "banana"]
```

# Esempio
```ruby
p [5, 20, 3].sort
p [5, 20, 3].sort.reverse
```

# Esercizio
Definisci `podio(punteggi)`: i 3 punteggi più alti, dal più alto (`first(3)` prende i primi 3).

# Codice
```ruby
def podio(punteggi)
  # scrivi qui
end
```

# Test
```ruby
p = [40, 90, 10, 70, 85]
eq("podio", podio(p), [90, 85, 70])
eq("originale intatto", p, [40, 90, 10, 70, 85])
```

# Suggerimenti
1. `sort` restituisce un nuovo array.
2. `.sort.reverse.first(3)`

# Soluzione
```ruby
def podio(punteggi)
  punteggi.sort.reverse.first(3)
end
```
