---
title: "Errori personalizzati"
type: code
xp: 25
---

# Spiegazione
I tuoi errori si creano come classi che ereditano da `StandardError`:

```ruby
class PozioneFinita < StandardError; end

begin
  raise PozioneFinita, "borsa vuota"
rescue PozioneFinita => e
  puts "Errore: #{e.message}"
end
```

# Esempio
```ruby
class TroppoCaldo < StandardError; end
begin
  raise TroppoCaldo, "40 gradi"
rescue TroppoCaldo => e
  puts e.message
end
```

# Esercizio
Crea l'errore `ManaInsufficiente` e il metodo `lancia(mana, costo)` che restituisce il mana rimasto o lancia `ManaInsufficiente`.

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("lancio", lancia(20, 5), 15)
preso = begin
  lancia(3, 10)
  false
rescue ManaInsufficiente
  true
end
check("errore giusto", preso, "deve lanciare ManaInsufficiente")
check("è uno StandardError", ManaInsufficiente < StandardError)
```

# Suggerimenti
1. `class ManaInsufficiente < StandardError; end`
2. `raise ManaInsufficiente, "..." if costo > mana`

# Soluzione
```ruby
class ManaInsufficiente < StandardError; end

def lancia(mana, costo)
  raise ManaInsufficiente, "mana insufficiente" if costo > mana
  mana - costo
end
```
