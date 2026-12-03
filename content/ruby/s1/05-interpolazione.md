---
title: "Valori nel testo: #{}"
type: code
xp: 25
---

# Spiegazione
Dentro le virgolette **doppie**, `#{...}` inserisce il valore di un'espressione:

```ruby
nome = "Ada"
livello = 7
puts "#{nome} è al livello #{livello + 1}"
```

Con le virgolette singole non succede.

# Esempio
```ruby
oro = 30
puts "Hai #{oro} monete, il doppio è #{oro * 2}"
```

# Esercizio
Con `eroe = "Luna"` e `livello = 4`, stampa `Luna è al livello 4, prossimo: 5` usando l'interpolazione.

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
check("frase giusta", OUTPUT.strip == "Luna è al livello 4, prossimo: 5", "atteso: Luna è al livello 4, prossimo: 5")
```

# Suggerimenti
1. Virgolette doppie e `#{...}`.
2. Il prossimo livello è `#{livello + 1}`.

# Soluzione
```ruby
eroe = "Luna"
livello = 4
puts "#{eroe} è al livello #{livello}, prossimo: #{livello + 1}"
```
