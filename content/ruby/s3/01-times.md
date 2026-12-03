---
title: "Ripetere N volte: times"
type: code
xp: 25
---

# Spiegazione
In Ruby i numeri sanno ripetersi! `n.times` esegue il **blocco** (tra `do ... end` o tra graffe) n volte; `|i|` riceve il numero del giro, da 0:

```ruby
3.times do |i|
  puts "giro #{i}"
end
```

# Esempio
```ruby
3.times { puts "eco" }
```

# Esercizio
Stampa i numeri da 0 a 4, uno per riga, con `times`.

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("da 0 a 4", OUTPUT.split, %w[0 1 2 3 4])
```

# Suggerimenti
1. `5.times do |i| ... end`
2. Nel blocco `puts i`.

# Soluzione
```ruby
5.times do |i|
  puts i
end
```
