---
title: "Spezzare e unire"
type: code
xp: 25
---

# Spiegazione
- `testo.split` spezza sugli spazi in un **array** (`split(",")` su un altro separatore)
- `array.join("-")` unisce

```ruby
"a b c".split          # ["a", "b", "c"]
["x", "y"].join(", ")  # "x, y"
```

# Esempio
```ruby
p "il gatto nero".split
puts %w[a b c].join("-")
```

# Esercizio
Definisci `slug(titolo)`: minuscolo e parole unite da trattini (`"Il Drago Rosso"` → `"il-drago-rosso"`).

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("titolo", slug("Il Drago Rosso"), "il-drago-rosso")
eq("spazi doppi", slug("  Bit  Farm "), "bit-farm")
```

# Suggerimenti
1. `split` senza argomenti ignora gli spazi in più.
2. `titolo.downcase.split.join("-")`

# Soluzione
```ruby
def slug(titolo)
  titolo.downcase.split.join("-")
end
```
