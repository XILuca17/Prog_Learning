---
title: "Boss: l'alchimista delle formule"
type: boss
xp: 120
---

# Spiegazione
L'alchimista parla solo per metodi.

# Esempio
```ruby
# scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```ruby
# scrivi qui
```

# Fase 1
Scrivi `celsius_a_fahrenheit(c)` (F = C × 9 / 5 + 32, con la virgola).

# Test 1
```ruby
eq("0", celsius_a_fahrenheit(0), 32)
eq("37", celsius_a_fahrenheit(37), 98.6)
```

# Suggerimenti 1
1. `c * 9 / 5.0 + 32`
2. Usa un decimale per non perdere la virgola.

# Fase 2
Scrivi `descrivi(c, unita: "C")` → `"20 C"` o, con `unita: "F"`, `"68.0 F"`.

# Test 2
```ruby
eq("celsius", descrivi(20), "20 C")
eq("fahrenheit", descrivi(20, unita: "F"), "68.0 F")
```

# Suggerimenti 2
1. Parametro con nome `unita: "C"`.
2. Se `unita == "F"` converti.

# Fase 3
Scrivi `gelo?(c)`: vero se la temperatura è sotto lo zero.

# Test 3
```ruby
eq("gelo", gelo?(-3), true)
eq("no", gelo?(5), false)
eq("zero", gelo?(0), false)
```

# Suggerimenti 3
1. `c < 0`
2. Il nome finisce con `?`.

# Suggerimenti
1. `c * 9 / 5.0 + 32`
2. Usa un decimale per non perdere la virgola.

# Soluzione
```ruby
def celsius_a_fahrenheit(c)
  c * 9 / 5.0 + 32
end

def descrivi(c, unita: "C")
  return "#{celsius_a_fahrenheit(c)} F" if unita == "F"
  "#{c} C"
end

def gelo?(c)
  c < 0
end
```
