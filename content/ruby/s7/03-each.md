---
title: "Scorrere un hash"
type: code
xp: 25
---

# Spiegazione
`each` sugli hash dà coppie chiave e valore; funzionano anche `select`, `map`, `sort_by`…

```ruby
voti.each do |nome, voto|
  puts "#{nome}: #{voto}"
end
voti.select { |_, v| v >= 6 }.keys
```

# Esempio
```ruby
v = { ada: 9, bob: 6 }
v.each { |n, x| puts "#{n} #{x}" }
```

# Esercizio
Definisci `promossi(voti)`: i nomi (chiavi) con voto almeno 6, in ordine alfabetico.

# Codice
```ruby
def promossi(voti)
  # scrivi qui
end
```

# Test
```ruby
eq("promossi", promossi({ "Zoe" => 7, "Bob" => 5, "Ada" => 6 }), ["Ada", "Zoe"])
```

# Suggerimenti
1. `select { |_, v| v >= 6 }`
2. Poi `.keys.sort`.

# Soluzione
```ruby
def promossi(voti)
  voti.select { |_, v| v >= 6 }.keys.sort
end
```
