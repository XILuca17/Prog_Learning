---
title: "Costruire mentre scorri: each_with_object"
type: code
xp: 25
---

# Spiegazione
`each_with_object(oggetto)` scorre gli elementi passando sempre lo stesso oggetto (un hash, un array…) da riempire, e alla fine lo restituisce:

```ruby
%w[a bb ccc].each_with_object({}) { |p, h| h[p] = p.length }
# {"a"=>1, "bb"=>2, "ccc"=>3}
```

# Esempio
```ruby
p %w[x y].each_with_object([]) { |l, a| a << l.upcase }
```

# Esercizio
Definisci `indice(parole)`: un hash parola → posizione (da 0), con `each_with_index` e `each_with_object`.

# Codice
```ruby
def indice(parole)
  # scrivi qui
end
```

# Test
```ruby
eq("indice", indice(%w[re elfo orco]), { "re" => 0, "elfo" => 1, "orco" => 2 })
```

# Suggerimenti
1. Le coppie arrivano come `(p, i)`.
2. `h[p] = i`

# Soluzione
```ruby
def indice(parole)
  parole.each_with_index.each_with_object({}) { |(p, i), h| h[p] = i }
end
```
