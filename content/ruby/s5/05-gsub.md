---
title: "Sostituire: sub e gsub"
type: code
xp: 25
---

# Spiegazione
- `sub(a, b)` sostituisce la **prima** occorrenza
- `gsub(a, b)` le sostituisce **tutte** (g = globale)

```ruby
"ciao ciao".gsub("ciao", "hey")   # "hey hey"
```

# Esempio
```ruby
puts "1.000.000".gsub(".", "")
```

# Esercizio
Definisci `censura(frase, parola)`: ogni occorrenza della parola diventa tanti `*` quante sono le sue lettere.

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("bug", censura("un bug e un altro bug", "bug"), "un *** e un altro ***")
eq("niente", censura("tutto ok", "bug"), "tutto ok")
```

# Suggerimenti
1. `"*" * parola.length`
2. `frase.gsub(parola, ...)`

# Soluzione
```ruby
def censura(frase, parola)
  frase.gsub(parola, "*" * parola.length)
end
```
