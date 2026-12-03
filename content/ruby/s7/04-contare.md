---
title: "Contare: Hash.new(0) e tally"
type: code
xp: 25
---

# Spiegazione
`Hash.new(0)` crea un hash dove le chiavi mancanti valgono **0**: perfetto per contare.

```ruby
c = Hash.new(0)
"mamma".each_char { |l| c[l] += 1 }
```

E c'è anche la scorciatoia: `%w[a b a].tally` → `{"a"=>2, "b"=>1}`.

# Esempio
```ruby
c = Hash.new(0)
%w[x y x].each { |l| c[l] += 1 }
puts c["x"], c["z"]
```

# Esercizio
Definisci `conta_parole(frase)`: un hash parola (minuscola) → quante volte compare.

# Codice
```ruby
def conta_parole(frase)
  # scrivi qui
end
```

# Test
```ruby
eq("conteggi", conta_parole("Il gatto e il topo"), { "il" => 2, "gatto" => 1, "e" => 1, "topo" => 1 })
```

# Suggerimenti
1. `c = Hash.new(0)`
2. Oppure `frase.downcase.split.tally`.

# Soluzione
```ruby
def conta_parole(frase)
  c = Hash.new(0)
  frase.downcase.split.each { |p| c[p] += 1 }
  c
end
```
