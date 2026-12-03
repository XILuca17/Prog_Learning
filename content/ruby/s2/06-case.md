---
title: "Scegliere tra tanti: case"
type: code
xp: 25
---

# Spiegazione
`case ... when` confronta un valore con vari casi. Funziona anche con gli intervalli (`1..5`):

```ruby
nome = case giorno
       when 1 then "lunedì"
       when 6, 7 then "weekend"
       else "altro"
       end
```

# Esempio
```ruby
voto = 7
puts(case voto
     when 9..10 then "ottimo"
     when 6..8 then "buono"
     else "da rifare"
     end)
```

# Esercizio
Completa `valore(rarita)` con `case`: `"comune"` → 1, `"raro"` → 5, `"epico"` o `"leggendario"` → 20, altrimenti 0.

# Codice
```ruby
def valore(rarita)
  # scrivi qui
end
```

# Test
```ruby
eq("comune", valore("comune"), 1)
eq("raro", valore("raro"), 5)
eq("leggendario", valore("leggendario"), 20)
eq("altro", valore("boh"), 0)
```

# Suggerimenti
1. `case rarita` poi i `when`.
2. Due valori nello stesso `when` separati da virgola.

# Soluzione
```ruby
def valore(rarita)
  case rarita
  when "comune" then 1
  when "raro" then 5
  when "epico", "leggendario" then 20
  else 0
  end
end
```
