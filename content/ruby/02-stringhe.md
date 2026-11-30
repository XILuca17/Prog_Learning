---
title: Tutto è un oggetto
type: predict
xp: 20
---

# Spiegazione
In Ruby **tutto è un oggetto**, anche i numeri, e ha dei **metodi** che si chiamano con il punto:

```ruby
"ciao".upcase      # "CIAO"
"ciao".length      # 4
"ciao".reverse     # "oaic"
-7.abs             # 7
3.times { puts "bip" }
```

I metodi si possono **concatenare**: `"  ruby ".strip.capitalize` → `"Ruby"`.

Per convenzione i metodi che rispondono sì/no finiscono con `?`: `10.even?` → `true`.

# Esempio
```ruby
parola = "pixel"
puts parola.upcase
puts parola.include?("x")
puts parola * 2
```

# Esercizio
Prevedi esattamente cosa stampa questo programma.

# Codice
```ruby
nome = "ruby"
puts nome.capitalize
puts nome.reverse.upcase
puts nome.length * 2
puts 7.odd?
puts "ab" + "c" * 3
```

# Suggerimenti
1. `capitalize` rende maiuscola solo la prima lettera.
2. `reverse` rovescia, poi `upcase` rende tutto maiuscolo.
3. `*` ha la precedenza su `+`: prima `"c" * 3`, poi l'unione.

# Soluzione
```
Ruby
YBUR
8
true
abccc
```
