---
title: "Cercare e contare"
type: code
xp: 25
---

# Spiegazione
```ruby
"banana".include?("nan")     # true
"banana".start_with?("ba")   # true
"banana".count("a")          # 3
"banana".index("n")          # 2
```

# Esempio
```ruby
f = "banana"
puts f.include?("nan"), f.count("a")
```

# Esercizio
Definisci `vocali(testo)`: quante vocali (maiuscole o minuscole) contiene. (`count("aeiou")` conta tutte quelle lettere.)

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("Pixel", vocali("Pixel"), 2)
eq("AEIOU", vocali("AEIOU"), 5)
eq("nessuna", vocali("brr"), 0)
```

# Suggerimenti
1. Prima `downcase`.
2. `count("aeiou")` conta ognuna di quelle lettere.

# Soluzione
```ruby
def vocali(testo)
  testo.downcase.count("aeiou")
end
```
