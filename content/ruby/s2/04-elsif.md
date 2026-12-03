---
title: "Più casi: elsif"
type: code
xp: 25
---

# Spiegazione
`elsif` aggiunge altri casi, controllati in ordine:

```ruby
if voto >= 9
  "ottimo"
elsif voto >= 6
  "sufficiente"
else
  "insufficiente"
end
```

# Esempio
```ruby
t = 18
if t > 25
  puts "caldo"
elsif t > 15
  puts "mite"
else
  puts "freddo"
end
```

# Esercizio
Completa `rango(punti)`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.

# Codice
```ruby
def rango(punti)
  # scrivi qui
end
```

# Test
```ruby
eq("95", rango(95), "oro")
eq("70", rango(70), "argento")
eq("55", rango(55), "bronzo")
eq("10", rango(10), "nessuno")
```

# Suggerimenti
1. Parti dalla soglia più alta.
2. Si scrive `elsif` (senza la e).

# Soluzione
```ruby
def rango(punti)
  if punti >= 90
    "oro"
  elsif punti >= 70
    "argento"
  elsif punti >= 50
    "bronzo"
  else
    "nessuno"
  end
end
```
