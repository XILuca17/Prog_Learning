---
title: "Divisione intera e resto"
type: code
xp: 25
---

# Spiegazione
Attenzione: tra due **interi** `/` fa la divisione **intera** (`7 / 2` → `3`). Per avere la virgola serve un decimale: `7 / 2.0` → `3.5`.

| | |
|---|---|
| `%` | resto: `17 % 5` → `2` |
| `**` | potenza: `2 ** 3` → `8` |

# Esempio
```ruby
puts 17 / 5
puts 17 % 5
puts 17 / 5.0
```

# Esercizio
`totale = 100` minuti: calcola le ore piene in `ore` e i minuti avanzati in `minuti`.

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("ore", ore, 1)
eq("minuti", minuti, 40)
```

# Suggerimenti
1. Un'ora ha 60 minuti; tra interi `/` è già intera.
2. `totale / 60` e `totale % 60`.

# Soluzione
```ruby
totale = 100
ore = totale / 60
minuti = totale % 60
```
