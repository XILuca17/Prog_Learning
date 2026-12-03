---
title: "Con l'indice: each_with_index"
type: code
xp: 25
---

# Spiegazione
`each_with_index` passa anche la posizione; `map.with_index(1)` numera partendo da 1:

```ruby
%w[a b].each_with_index { |x, i| puts "#{i}: #{x}" }
%w[a b].map.with_index(1) { |x, i| "#{i}. #{x}" }
```

# Esempio
```ruby
%w[oro argento].each_with_index { |m, i| puts "#{i + 1} #{m}" }
```

# Esercizio
Definisci `pagella(nomi, voti)`: righe come `"1. Ada: 9"` (`zip` accoppia due array).

# Codice
```ruby
def pagella(nomi, voti)
  # scrivi qui
end
```

# Test
```ruby
eq("pagella", pagella(%w[Ada Bob], [9, 7]), ["1. Ada: 9", "2. Bob: 7"])
```

# Suggerimenti
1. `nomi.zip(voti)` dà `[["Ada", 9], ["Bob", 7]]`.
2. `map.with_index(1) { |(n, v), i| ... }`

# Soluzione
```ruby
def pagella(nomi, voti)
  nomi.zip(voti).map.with_index(1) { |(n, v), i| "#{i}. #{n}: #{v}" }
end
```
