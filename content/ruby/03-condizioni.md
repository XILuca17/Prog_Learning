---
title: if, unless e case
type: bug
xp: 25
---

# Spiegazione
Le condizioni in Ruby si chiudono con `end`:

```ruby
if punti >= 10
  puts "Bravo"
elsif punti >= 5
  puts "Bene"
else
  puts "Riprova"
end
```

- `unless` è il contrario di `if` ("a meno che")
- `case`/`when` sceglie tra molti casi e accetta anche **intervalli** come `1..5`
- un metodo restituisce automaticamente l'**ultimo valore** calcolato

# Esempio
```ruby
def taglia(cm)
  case cm
  when 0...100 then "piccolo"
  when 100...180 then "medio"
  else "grande"
  end
end
puts taglia(150)
```

# Esercizio
Il metodo `meteo(gradi)` deve restituire:
- `"gelo"` sotto lo 0 (escluso)
- `"fresco"` da 0 a 15 compresi
- `"caldo"` da 16 in su

Ci sono dei bug: trovali.

# Codice
```ruby
def meteo(gradi)
  if gradi < 0
    "gelo"
  elsif gradi < 15
    "fresco"
  else
    "caldo"
end

puts meteo(20)
```

# Test
```ruby
eq("-5 gelo", meteo(-5), "gelo")
eq("0 fresco", meteo(0), "fresco")
eq("15 fresco", meteo(15), "fresco")
eq("16 caldo", meteo(16), "caldo")
eq("30 caldo", meteo(30), "caldo")
```

# Suggerimenti
1. Ogni `if` e ogni `def` vuole il suo `end`: contali.
2. "Da 0 a 15 compresi": 15 deve dare "fresco", quindi serve `<=`.

# Soluzione
```ruby
def meteo(gradi)
  if gradi < 0
    "gelo"
  elsif gradi <= 15
    "fresco"
  else
    "caldo"
  end
end

puts meteo(20)
```
