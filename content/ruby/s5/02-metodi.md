---
title: "Maiuscole e spazi"
type: code
xp: 25
---

# Spiegazione
```ruby
"  Ciao  ".strip      # "Ciao"
"ciao".upcase         # "CIAO"
"CIAO".downcase       # "ciao"
"ada".capitalize      # "Ada"
"ah" * 3              # "ahahah"
```

# Esempio
```ruby
puts "  drago rosso ".strip.upcase
```

# Esercizio
Definisci `pulisci(nome)`: toglie gli spazi ai lati e mette la maiuscola solo all'inizio (`"  aDA "` → `"Ada"`).

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("aDA", pulisci("  aDA "), "Ada")
eq("bob", pulisci("bob"), "Bob")
```

# Suggerimenti
1. I metodi si concatenano con il punto.
2. `nome.strip.capitalize`

# Soluzione
```ruby
def pulisci(nome)
  nome.strip.capitalize
end
```
